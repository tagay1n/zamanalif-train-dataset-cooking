"""Orchestration for the independent short-sentence workflow."""

from collections import Counter
from contextlib import closing
import csv
import hashlib
from itertools import islice
import json
import os
import random
import re
import sqlite3
from tempfile import TemporaryDirectory
import shutil
import sys
from pathlib import Path
import yaml

from .io import read_jsonl, write_jsonl, write_json
from .short_text import BUCKETS, STYLES, Duplicates, words, key, bucket
from .short_evidence import Evidence, features
from .short_progress import ShortProgress
from .short_rank import FILTER_INTERVAL, prepare, select, quotas, filter_state
from . import complement
from . import short_checkpoint as checkpoint


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1048576), b""):
            h.update(chunk)
    return h.hexdigest()


def documents(directory, pinned=None):
    if directory:
        import pyarrow.parquet as pq

        files = sorted(directory.glob("tatar_structured_content_*.parquet"))
        if not files:
            raise SystemExit("No Monocorpus Parquet shards found")

        def stream():
            for path in files:
                for batch in pq.ParquetFile(path).iter_batches(batch_size=32):
                    yield from batch.to_pylist()

        return (
            stream(),
            {p.name: digest(p) for p in files},
            sum(pq.read_metadata(p).num_rows for p in files),
        )
    from huggingface_hub import HfApi, get_token
    from datasets import load_dataset

    name = "yasalma/tt-structured-content"
    if not get_token():
        raise SystemExit(
            "Monocorpus requires authenticated Hugging Face access. Sign in or use --parquet-dir."
        )
    revision = pinned[name] if pinned else HfApi().dataset_info(name, token=True).sha
    dataset = load_dataset(
        name, split="train", revision=revision, streaming=True, token=True
    )
    split = (dataset.info.splits or {}).get("train")
    return dataset, {name: revision}, (split.num_examples or None) if split else None


def report(out, selected, reserve, random_features, ev, stats, config):
    rng = random.Random(config["seed"])
    buckets = config.get("buckets", BUCKETS)
    counts = Counter(
        (bucket(r["word_count"], buckets), r["category"]) for r in selected
    )
    allocation = {}
    shortages = {}
    for (i, c), n in quotas(config).items():
        label = "%d-%d" % buckets[i] + " " + c
        allocation[label] = counts[i, c]
        if counts[i, c] < n:
            shortages[label] = n - counts[i, c]
    if "focus" in config:
        reserves = Counter((r["bucket"], r["category"]) for r in reserve)
        for (i, c), n in complement.demands(config, quotas(config), True).items():
            label = "%d-%d" % buckets[i]
            missing = n - reserves[label, c]
            if missing > 0:
                shortages[f"reserve {label} {c}"] = missing
    for b in buckets:
        rows = [r for r in selected if r["bucket"] == "%d-%d" % b]
        for r in rng.sample(rows, min(40, len(rows))):
            r["flags"].append("sample")
        for r in sorted(rows, key=lambda x: -x["score"])[: max(1, len(rows) // 100)]:
            r["flags"].append("high_score")
    review = [r for r in selected if r["flags"]]
    vocab = Counter()
    gains = set()
    for r in selected:
        vocab.update(set(words(r["sentence"])))
        gains.update(
            features(
                [t for t in r["target_words"] if len(t["reasons"]) > 1 or t["patterns"]]
            )
        )
    write_jsonl(out / "selected.jsonl", selected)
    write_jsonl(out / "reserve.jsonl", reserve)
    write_jsonl(out / "review.jsonl", review)
    with (out / "coverage.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["feature", "baseline_sentences", "potential_additions"])
        for w, n in sorted(vocab.items()):
            writer.writerow([w, ev.count[w], n])
        pc = Counter(
            p
            for r in selected
            for p in {p for t in r["target_words"] for p in t["patterns"]}
        )
        for p, n in sorted(pc.items()):
            writer.writerow(["pattern:" + p, ev.pattern_count[p], n])
        if "focus" in config:
            topics = Counter(r["primary"] for r in selected)
            signals = Counter(t for r in selected for t in r["signals"])
            for topic in config["focus"]:
                writer.writerow(["signal:" + topic, "", signals[topic]])
    summary = dict(
        selected=len(selected),
        reserve=len(reserve),
        review=len(review),
        allocation=allocation,
        styles={
            label: Counter(
                r["style"]
                for r in selected
                if r["bucket"] + " " + r["category"] == label
            )
            for label in allocation
        },
        plain_unpunctuated=sum(
            bool(re.fullmatch(r"[а-яёәөүҗңһ ]+", r["sentence"], re.I)) for r in selected
        ),
        everyday_removed_periods=sum(
            r["terminal_period_removed"] and r["category"] == "everyday"
            for r in selected
        ),
        rare_reviewed_forms=sum(
            0 < ev.count[w] <= 5 for w in vocab.keys() & ev.reviewed
        ),
        shortages=shortages,
        preparation=stats,
        estimated_new_dictionary_forms=len(
            {
                t["word"]
                for r in selected
                for t in r["target_words"]
                if not t["reviewed"] and "branches" in t["reasons"]
            }
        ),
        contextual_sentences=sum("contextual" in r["flags"] for r in selected),
        vocabulary=len(vocab),
        rare_forms=sum(ev.count[w] <= 5 for w in vocab),
        reviewed_forms=len(vocab.keys() & ev.reviewed),
        contextual_forms=len(vocab.keys() & ev.contextual),
        unseen_forms=sum(not ev.count[w] for w in vocab),
        families=len({ev.family[w] for w in vocab if w in ev.family}),
        projected_difficult_features=len(gains),
        random_difficult_features=len(random_features),
        word_lengths=Counter(r["word_count"] for r in selected),
        character_lengths=Counter(len(r["sentence"]) for r in selected),
        genres=Counter(str(r["genre"]) for r in selected),
        documents=len({r["source_id"] for r in selected}),
        removed_periods=sum(r["terminal_period_removed"] for r in selected),
    )
    if "focus" in config:
        costs = Counter()
        for row in selected:
            costs.update(row["annotation_counts"])
        summary.update(
            primary=topics,
            signal_coverage=signals,
            annotation_counts=costs,
            unresolved_forms=len({w for row in selected for w in row["unresolved"]}),
            reserve_allocation={f"{b} {c}": n for (b, c), n in reserves.items()},
        )
    write_json(out / "report.json", summary)
    lines = [
        "# Short Monocorpus selection",
        "",
        "Spelling evidence uses live SQLite decisions for IDs in the release. Coverage estimates require annotation. The random sample uses the same requested length quotas.",
        "",
        "| Measure | Result |",
        "|---|---:|",
    ]
    for k, v in {**summary, **allocation}.items():
        if isinstance(v, int):
            lines.append(f"| {k.replace('_', ' ')} | {v} |")
    if "focus" in config:
        lines[0] = "# Monocorpus complement selection"
        lines.extend(
            [
                "",
                "## Linguistic coverage",
                "",
                "| Topic | Goal | Primary | Any signal |",
                "|---|---:|---:|---:|",
            ]
        )
        for topic, goal in config["focus"].items():
            lines.append(f"| {topic} | {goal} | {topics[topic]} | {signals[topic]} |")
        for heading, values in [
            ("Estimated word occurrences", costs),
            ("Reserve allocation", summary["reserve_allocation"]),
            ("Filtering and selection", stats),
        ]:
            lines.extend(["", "## " + heading, ""])
            lines.extend(f"- {k} — {n}" for k, n in sorted(values.items()))
    if shortages:
        lines.extend(
            ["", "## Unfilled slots", *(f"- {k} — {n}" for k, n in shortages.items())]
        )
    (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf8")
    return shortages


def stage(src, selection, dest, progress=None, buckets=BUCKETS):
    progress = progress or ShortProgress(quiet=True)
    if (
        not dest
        or os.path.lexists(dest)
        or any(os.path.lexists(str(dest) + s) for s in ("-wal", "-shm", "-journal"))
    ):
        raise SystemExit("Specify a fresh --working-db path")
    dest.parent.mkdir(parents=True, exist_ok=True)
    before = digest(src)
    with TemporaryDirectory(dir=dest.parent) as tmp:
        path = Path(tmp) / "working.sqlite"
        with (
            closing(
                sqlite3.connect(src.resolve().as_uri() + "?mode=ro", uri=True)
            ) as source,
            closing(sqlite3.connect(path)) as db,
        ):
            progress.log("Copying baseline database")
            source.backup(db)
            db.execute("pragma foreign_keys=on")
            db.execute("pragma journal_mode=delete")
            existing = set()
            last = 0
            for sid, s in db.execute("select id,text from samples"):
                existing.add(key(s))
                if re.fullmatch("sent_[0-9]+", sid):
                    last = max(last, int(sid[5:]))
            first = last
            with db:
                with selection.open("rb") as f:
                    total = sum(1 for line in f if line.strip())
                for row in progress.track(
                    read_jsonl(selection), "Stage pending rows", total
                ):
                    s = row["sentence"]
                    if key(s) in existing or bucket(len(words(s)), buckets) is None:
                        raise ValueError("Duplicate or invalid staged sentence")
                    existing.add(key(s))
                    last += 1
                    sid = f"sent_{last:06d}"
                    db.execute(
                        "insert into samples(id,source_id,text) values(?,?,?)",
                        (sid, row["source_id"], s),
                    )
                    db.execute(
                        """insert into preannotation_state(sample_id,status,attempts,updated_at)
                                values(?,'pending',0,strftime('%Y-%m-%dT%H:%M:%SZ','now'))""",
                        (sid,),
                    )
                if first == last:
                    raise ValueError("Empty selection")
                if db.execute(
                    "select 1 from sqlite_master where type='table' and name='audit_state'"
                ).fetchone():
                    db.execute("update audit_state set revision=revision+1")
            progress.log("Checking working copy integrity")
            if db.execute("pragma integrity_check").fetchone()[0] != "ok":
                raise ValueError("Working database integrity check failed")
        if digest(src) != before:
            raise ValueError("Baseline changed during staging")
        path.chmod(0o600)
        os.link(path, dest)
    print(f"Staged {last - first} pending rows in {dest}")


def run(args):
    progress = ShortProgress(args.quiet)
    src = args.baseline_db
    protected = {
        src.resolve(),
        *(Path(str(src.resolve()) + suffix) for suffix in ("-wal", "-shm", "-journal")),
    }
    target = args.working_db if args.stage_from else args.output_dir
    if target and any(
        p == target.resolve() or p in target.resolve().parents for p in protected
    ):
        raise SystemExit("Protected baseline path")
    if args.stage_from:
        if args.resume:
            raise SystemExit("--resume is for selection only")
        buckets = yaml.safe_load(args.config.read_text()).get("buckets", BUCKETS)
        stage(src, args.stage_from, args.working_db, progress, buckets)
        progress.log("Staging complete")
        return 0
    if args.working_db:
        raise SystemExit("--working-db requires --stage-from")
    config = yaml.safe_load(args.config.read_text())
    # Invalidate both derived caches while retaining the prepared corpus.
    config["ranking_version"] = 2
    buckets = config.get("buckets", BUCKETS)
    if "focus" in config:
        complement.validate(config)
        config["ranking_version"] = 3
        progress.log(
            f"Complement selection · {sum(config['quotas']):,} sentences · "
            f"{sum(config['targeted']):,} targeted · {len(buckets)} length groups"
        )
    styles = config.setdefault("styles", dict(zip(STYLES, (50, 15, 5, 15, 5, 10))))
    if (
        not isinstance(styles, dict)
        or set(styles) != set(STYLES)
        or any(type(n) is not int or n < 0 for n in styles.values())
        or sum(styles.values()) != 100
        or len(config["quotas"]) != len(buckets)
        or any(type(n) is not int or n < 0 for n in config["quotas"])
        or not 0 <= config["drop_period_ratio"] <= 0.15
        or ("focus" not in config and not 0 <= config["difficult_ratio"] <= 1)
    ):
        raise SystemExit("Invalid short sentence quotas or ratios")
    out = args.output_dir
    out.mkdir(parents=True, mode=0o700, exist_ok=True)
    with checkpoint.locked(out):
        return _run_locked(args, config, progress, out, protected)


CACHE = (
    "checkpoint.json",
    "evidence.sqlite",
    "candidates.sqlite",
    "scores.json",
    "selection.json",
)
RESULTS = (
    "selected.jsonl",
    "reserve.jsonl",
    "review.jsonl",
    "coverage.csv",
    "report.json",
    "report.md",
    "manifest.json",
)


def _run_locked(args, config, progress, out, protected):
    # The directory name is stable so a killed process needs no cleanup or extra flags.
    work = out / "run-checkpoint"
    if work.is_symlink() or any(
        work.resolve() in p.parents
        for p in (*protected, args.baseline_export.resolve())
    ):
        raise SystemExit("Invalid checkpoint directory")
    if work.exists() and not (work / ".short-run").is_file():
        raise SystemExit(f"Unrecognized checkpoint directory: {work}")
    for name in CACHE + RESULTS:
        dest = out / name
        if (
            dest.resolve() in protected
            or dest.resolve() == args.baseline_export.resolve()
        ):
            raise SystemExit(f"Protected input path: {dest}")
        if (work / name).is_symlink() or dest.is_symlink():
            raise SystemExit("Invalid checkpoint file")
    if not work.exists() and args.resume:
        if not all((out / name).is_file() for name in CACHE[:3]):
            raise SystemExit(
                "No compatible checkpoint found. Start once without --resume."
            )
        with TemporaryDirectory(dir=out) as tmp:
            copy = Path(tmp) / "checkpoint"
            copy.mkdir()
            (copy / ".short-run").touch()
            for name in CACHE:
                if (out / name).is_file():
                    os.link(out / name, copy / name)
            copy.rename(work)
    if not work.exists():
        work.mkdir(mode=0o700)
        (work / ".short-run").touch()
    progress.log(f"Run directory {work}")
    try:
        selected, reserve, shortages = _generate(args, config, progress, work)
        # Keep every checkpoint available until the entire publication succeeds.
        with TemporaryDirectory(dir=out) as tmp:
            for name in CACHE + RESULTS:
                if (work / name).is_file():
                    link = Path(tmp) / name
                    os.link(work / name, link)
                    link.replace(out / name)
    except BaseException:
        print(
            f"Run interrupted. Rerun the same command to resume from {work}",
            file=sys.stderr,
        )
        raise
    # Retire the active directory atomically. Never recursively remove user files.
    with TemporaryDirectory(dir=out) as tmp:
        finished = Path(tmp) / "finished"
        known = set(CACHE + RESULTS + (".short-run",))
        if all(f.name in known and f.is_file() for f in work.iterdir()):
            work.rename(finished)
        else:
            retained = out / ("retained-" + Path(tmp).name)
            work.rename(retained)
            progress.log(f"Retained extra files at {retained}")
    if shortages:
        progress.log(
            f"Shortfall · {sum(shortages.values()):,} open slots across {len(shortages)} groups"
        )
    progress.log(f"Reports ready · {out / 'report.md'}")
    print(f"Selected {len(selected)} rows in {out}. Unfilled slots {shortages}")
    return 2 if shortages else 0


def duplicate_index(config):
    if "focus" in config:
        return complement.ComplementDuplicates(config)
    return Duplicates(config["similarity"])


def _index(args, config, progress, out, source):
    with TemporaryDirectory(dir=out) as tmp:
        progress.log("Taking read-only baseline snapshot")
        src = Path(tmp) / "baseline.sqlite"
        export = Path(tmp) / "training.jsonl"
        before = digest(args.baseline_db)
        with (
            closing(
                sqlite3.connect(
                    args.baseline_db.resolve().as_uri() + "?mode=ro", uri=True
                )
            ) as live,
            closing(sqlite3.connect(src)) as snapshot,
        ):
            live.backup(snapshot)
        shutil.copyfile(args.baseline_export, export)
        metadata = json.loads(
            args.baseline_export.with_name(
                args.baseline_export.name + ".manifest.json"
            ).read_text()
        )
        policy = metadata["effective_policy"]
        manifest = dict(
            version=1,
            source=source,
            policy=policy,
            baseline_sha256=before,
            snapshot_sha256=digest(src),
            export_sha256=digest(export),
            baseline_path=str(args.baseline_db.resolve()),
            export_path=str(args.baseline_export.resolve()),
            parquet_dir=str(args.parquet_dir.resolve()) if args.parquet_dir else None,
        )
        if "focus" in config:
            manifest["complement"] = checkpoint.signature(config)
            manifest["policy_sha256"] = digest(
                args.baseline_export.with_suffix(".jsonl.manifest.json")
            )
        ev = Evidence(config)
        duplicate = duplicate_index(config)
        ids = set()
        rows = []
        for r in progress.track(
            read_jsonl(export),
            "Read release",
            metadata.get("counts", {}).get("exported_sentences"),
        ):
            ids.add(r["id"])
            rows.append((r["cyrillic"],))
            duplicate.add(r["cyrillic"], baseline=True)
        with closing(
            sqlite3.connect(src.resolve().as_uri() + "?mode=ro", uri=True)
        ) as db:
            extra = []
            for sid, text in db.execute("select id,text from samples"):
                extra.append((key(text),))
                if "focus" in config and sid not in ids:
                    rows.append((text,))
                    duplicate.add(text, baseline=True)
            duplicate.exact.update(k for (k,) in extra)
            ev.load(db, src, ids, policy, progress)
        progress.log(f"Saving evidence for {len(ev.count):,} word forms")
        path = Path(tmp) / "evidence.sqlite"
        with closing(sqlite3.connect(path)) as db, db:
            ev.save(db)
            db.execute("create table baseline(sentence)")
            db.executemany("insert into baseline values(?)", rows)
            db.execute("create table excluded(k)")
            db.executemany("insert into excluded values(?)", extra)
        path.replace(out / "evidence.sqlite")
        checkpoint.save(out / "checkpoint.json", manifest)
        return manifest, ev, duplicate


def _generate(args, config, progress, out):
    info = out / "checkpoint.json"
    docs = None
    if not info.exists() and (out / "candidates.sqlite").exists():
        raise SystemExit("Missing checkpoint metadata. Use a new --output-dir.")
    if info.exists():
        manifest = checkpoint.load(info)
        if (
            manifest["version"] != 1
            or manifest["baseline_path"] != str(args.baseline_db.resolve())
            or manifest["export_path"] != str(args.baseline_export.resolve())
        ):
            raise SystemExit(
                "Incompatible checkpoint. Use the original baseline paths or a different --output-dir."
            )
        if "complement" in manifest or "focus" in config:
            if (
                manifest.get("complement") != checkpoint.signature(config)
                or digest(args.baseline_db) != manifest["baseline_sha256"]
                or digest(args.baseline_export) != manifest["export_sha256"]
                or digest(args.baseline_export.with_suffix(".jsonl.manifest.json"))
                != manifest["policy_sha256"]
                or (
                    args.parquet_dir
                    and str(args.parquet_dir.resolve()) != manifest["parquet_dir"]
                )
            ):
                raise SystemExit("Complement inputs changed. Use a fresh --output-dir.")
        progress.log("Resuming with saved baseline evidence")
        ev = Evidence(config)
        duplicate = duplicate_index(config)
        with closing(
            sqlite3.connect(
                (out / "evidence.sqlite").resolve().as_uri() + "?mode=ro", uri=True
            )
        ) as db:
            progress.log("Restoring vocabulary and contextual evidence")
            ev.restore(db)
            total = db.execute("select count(*) from baseline").fetchone()[0]
            for (s,) in progress.track(
                db.execute("select sentence from baseline"), "Restore duplicates", total
            ):
                duplicate.add(s, baseline=True)
            duplicate.exact.update(k for (k,) in db.execute("select k from excluded"))
    else:
        progress.log("Opening Monocorpus and fingerprinting inputs")
        docs, revision, doc_count = documents(args.parquet_dir)
        if args.parquet_dir:
            progress.log(f"Fingerprinted {len(revision):,} local Parquet shards")
        else:
            progress.log(f"Monocorpus pinned to {next(iter(revision.values()))}")
        manifest, ev, duplicate = _index(args, config, progress, out, revision)
    manifest["config"] = config
    before = manifest["baseline_sha256"]
    result_path = out / "selection.json"
    with closing(sqlite3.connect(out / "candidates.sqlite")) as db:
        stats, complete = filter_state(db)
        if not complete:
            if docs is None:
                directory = args.parquet_dir or (
                    Path(manifest["parquet_dir"]) if manifest["parquet_dir"] else None
                )
                if bool(directory) != bool(manifest["parquet_dir"]):
                    raise SystemExit("Cannot change source during filtering")
                docs, revision, doc_count = documents(directory, manifest["source"])
                if revision != manifest["source"]:
                    raise SystemExit(
                        "Monocorpus files changed. Restore the original shards or choose a new --output-dir."
                    )
            offset = stats["documents"]
            if offset:
                progress.log(f"Skipping {offset:,} committed documents")
                docs = (
                    docs.skip(offset)
                    if hasattr(docs, "skip")
                    else islice(docs, offset, None)
                )
            progress.log(
                f"Filtering source text · checkpoint every {FILTER_INTERVAL} documents"
            )
            tracked = progress.track(
                docs,
                "Filter documents",
                None if doc_count is None else doc_count - offset,
                lambda: f"{stats['eligible']:,} eligible",
            )
            prepare(db, tracked, ev, duplicate, stats)
        else:
            progress.log(
                f"Reusing {stats['eligible']:,} candidates from {stats['documents']:,} documents"
            )
        saved = checkpoint.load(result_path) if result_path.exists() else None
        if saved and saved["config"] == checkpoint.signature(config):
            progress.log("Restoring selected sentences and reserves")
            selected, reserve = saved["selected"], saved["reserve"]
            stats = Counter(saved["stats"])
            random_features = saved["random"]
        else:
            progress.log("Ranking eligible sentences and checking for duplicates")
            selected, reserve, random_features = select(
                db, ev, config, duplicate, stats, progress, out / "scores.json"
            )
            checkpoint.save(
                result_path,
                dict(
                    config=checkpoint.signature(config),
                    selected=selected,
                    reserve=reserve,
                    stats=stats,
                    random=sorted(random_features),
                ),
            )
    progress.log("Saving selection and reserves before reporting")
    write_jsonl(out / "selected.jsonl", selected)
    write_jsonl(out / "reserve.jsonl", reserve)
    progress.log("Building coverage, reuse and shortage reports")
    shortages = report(out, selected, reserve, random_features, ev, stats, config)
    try:
        changed = (
            digest(args.baseline_db) != before
            or digest(args.baseline_export) != manifest["export_sha256"]
            or (
                "focus" in config
                and digest(args.baseline_export.with_suffix(".jsonl.manifest.json"))
                != manifest["policy_sha256"]
            )
        )
    except OSError:
        changed = None
    manifest["baseline_changed_during_run"] = changed
    if changed is not False:
        print(
            "Warning: live baseline changed or unavailable. Results use the starting snapshot.",
            file=sys.stderr,
        )
    write_json(out / "manifest.json", manifest)
    progress.log(
        f"Complete with {len(selected):,} selections and {len(reserve):,} reserves"
    )
    return selected, reserve, shortages
