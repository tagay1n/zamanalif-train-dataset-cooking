"""Rebuild the reviewed short batch against the frozen input IDs. No database writes."""

from collections import Counter
from contextlib import closing
import json
from pathlib import Path
import sqlite3

from inference import digest, inspect_prediction, read, save, ROOT
from zamanalif_selector.io import write_jsonl
from zamanalif_selector.short_text import Duplicates, key, words, bucket, BUCKETS, PLAIN

REASONS = {
    "foreign": "Predominantly Russian or unsuitable mixed-language text",
    "template": "Administrative boilerplate, form text or heading",
    "fragment": "Incomplete phrase, list or damaged sentence",
    "reference": "Citation, numbering, metadata or layout artifact",
    "byline": "Isolated name, attribution or name list",
    "ocr": "Suspected transcription, spelling or spacing error",
    "redundant": "Redundant wording",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_run(folder, script, sources, first):
    manifest = json.loads((folder / "manifest.json").read_text())
    progress = json.loads((folder / "progress.json").read_text())
    size = len(sources)
    require(
        progress["finished"]
        and size
        == progress["completed"]
        == progress["total"]
        == progress["predictions"],
        "Incomplete run",
    )
    require(digest(script) == manifest["script_sha256"], "Script changed")
    for name in ("input", "predictions", "anomalies"):
        expected = (manifest if name == "input" else progress)[name + "_sha256"]
        require(
            digest(folder / f"{name}.jsonl") == expected, f"Checksum mismatch: {name}"
        )
    rows = {}
    predictions = read(folder / "predictions.jsonl")
    for i, (src, inp, pred) in enumerate(
        zip(sources, read(folder / "input.jsonl"), predictions, strict=True), first
    ):
        uid = f"short_{i:06}"
        subset = "selected" if i <= 10000 else "reserve" if i <= 12000 else "supplement"
        require(
            inp
            == dict(
                id=uid,
                subset=subset,
                cyrillic=src["sentence"],
                category=src["category"],
                bucket=src["bucket"],
            ),
            uid,
        )
        require(
            pred == inspect_prediction(inp, pred["raw_prediction"], pred["has_eos"]),
            uid,
        )
        rows[uid] = dict(src, id=uid, source_subset=subset), pred
    flagged = [r for r in predictions if r["flags"]]
    require(
        flagged == read(folder / "anomalies.jsonl")
        and len(flagged) == progress["anomalies"],
        "Inconsistent anomaly file",
    )
    return rows, manifest


def build(base):
    out = base / "phase3"
    sub = out / "supplement"
    original = read(base / "selected.jsonl")
    reserve = read(base / "reserve.jsonl")
    require(len(original) == 10000 and len(reserve) == 2000, "Incorrect selector files")
    rows, meta = load_run(
        base / "inference", ROOT / "inference.py", original + reserve, 1
    )
    more, other = load_run(
        sub, sub / "inference.py", read(sub / "sources.jsonl"), 12001
    )
    for k in ("files", "generation", "dtype", "batch_size", "torch", "transformers"):
        require(meta[k] == other[k], "Different inference setting: " + k)
    rows.update(more)
    flags = {}
    for r in read(base.with_name(base.name + "-audit") / "review-ranking-v2.jsonl"):
        uid = f"short_{r['line']:06}"
        require(
            all(
                r[k] == rows[uid][0][k]
                for k in ("sentence", "source_id", "start", "bucket", "category")
            ),
            uid,
        )
        flags[uid] = r["flags"]
    swaps = {}
    used = set()
    for change in read(out / "replacements.jsonl"):
        old, new = change["original_id"], change["replacement_id"]
        left, right = rows[old][0], rows[new][0]
        require(
            old not in swaps
            and new not in used
            and left["source_subset"] == "selected"
            and right["source_subset"] != "selected",
            "Invalid replacement " + old,
        )
        require(
            all(left[k] == right[k] for k in ("bucket", "category")),
            "Quota mismatch " + old,
        )
        require(change["reason"] in REASONS, old)
        swaps[old] = change
        used.add(new)
    require(set(more) <= used, "Unused supplemental rows")
    batch = []
    predictions = []
    audit = []
    for i in range(1, 10001):
        uid = f"short_{i:06}"
        old, pred = rows[uid]
        change = swaps.get(uid, {})
        new = change.get("replacement_id", uid)
        src, result = rows[new]
        batch.append(dict(src, slot=i))
        predictions.append(result)
        priority = bool(flags.get(uid) or pred["flags"])
        if priority or change:
            audit.append(
                dict(
                    slot=i,
                    original_id=uid,
                    original_sentence=old["sentence"],
                    priority=priority,
                    source_flags=flags.get(uid, []),
                    model_flags=pred["flags"],
                    action="replace" if change else "keep",
                    reason=REASONS[change["reason"]]
                    if change
                    else "Retain source for word-level audit",
                    final_id=new,
                    final_sentence=src["sentence"],
                    origin=src["source_subset"],
                )
            )
    report = validate(base, batch)
    report.update(
        priority_reviewed=sum(r["priority"] for r in audit),
        priority_replaced=sum(
            r["priority"] and r["action"] == "replace" for r in audit
        ),
        replacements=len(swaps),
        reason_counts=Counter(c["reason"] for c in swaps.values()),
        origins=Counter(r["source_subset"] for r in batch),
        prediction_flags=Counter(f for r in predictions for f in r["flags"]),
        flagged_predictions=sum(bool(r["flags"]) for r in predictions),
        model_sha256=meta["files"]["model.safetensors"],
    )
    for name, records in [
        ("selected", batch),
        ("predictions", predictions),
        ("decisions", audit),
        ("anomalies", [r for r in predictions if r["flags"]]),
        (
            "unused-reserve",
            [
                rows[uid][0]
                for uid in rows
                if uid not in used and rows[uid][0]["source_subset"] == "reserve"
            ],
        ),
    ]:
        write_jsonl(out / f"{name}.jsonl", records)
    report["sha256"] = {p.name: digest(p) for p in sorted(out.glob("*.jsonl"))}
    save(out / "report.json", json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2))


def validate(base, batch):
    dup = Duplicates(0.85)
    seq = set()
    with closing(
        sqlite3.connect(
            (base.parent / "zamanalif.sqlite").resolve().as_uri() + "?mode=ro", uri=True
        )
    ) as live:
        total = 0
        for (s,) in live.execute("select text from samples"):
            dup.add(s, baseline=True)
            total += 1
    with closing(
        sqlite3.connect(
            (base / "candidates.sqlite").resolve().as_uri() + "?mode=ro", uri=True
        )
    ) as pool:
        for r in batch:
            s = r["sentence"]
            ws = words(s)
            uid = r["id"]
            original = s + ("." if r["terminal_period_removed"] else "")
            require(
                r["original"] == original
                and r["word_count"] == len(ws)
                and "%d-%d" % BUCKETS[bucket(len(ws))] == r["bucket"],
                uid,
            )
            require(dup.add(s) and tuple(ws) not in seq, "Duplicate " + uid)
            seq.add(tuple(ws))
            match = pool.execute(
                "select source,start,end,sentence from candidates where k=?",
                (key(original),),
            ).fetchone()
            require(
                match == (r["source_id"], r["start"], r["end"], original),
                "Source mismatch " + uid,
            )
    allocation = {}
    for b, n in zip(BUCKETS, [2000, 2500, 2500, 2000, 1000], strict=True):
        label = "%d-%d" % b
        group = [r for r in batch if r["bucket"] == label]
        counts = Counter(r["category"] for r in group)
        removed = sum(r["terminal_period_removed"] for r in group)
        require(
            counts == {"everyday": n * 3 // 10, "difficult": n * 7 // 10}
            and removed <= n * 0.15,
            label,
        )
        allocation[label] = dict(
            counts,
            removed_periods=removed,
            plain_unpunctuated=sum(bool(PLAIN.fullmatch(r["sentence"])) for r in group),
        )
    docs = Counter(r["source_id"] for r in batch)
    require(
        max(docs.values()) <= 20 and len(set(r["id"] for r in batch)) == 10000,
        "Diversity constraint",
    )
    return dict(
        allocation=allocation,
        baseline_samples=total,
        documents=len(docs),
        max_per_document=max(docs.values()),
        styles=Counter(r["style"] for r in batch),
        selected=len(batch),
    )


if __name__ == "__main__":
    build(Path("data/short-v1"))
