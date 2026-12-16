"""Join independent word evidence to model predictions without approving labels."""

from collections import Counter, defaultdict
from contextlib import closing
import csv
import hashlib
import json
import re
import sqlite3
from tempfile import TemporaryDirectory
from pathlib import Path
from functools import lru_cache

from tatar_preannotator.corpus_index import CorpusResolver, fold
from tatar_preannotator.schema import Sample
from tatar_preannotator.training_export import (
    _SentenceRecord,
    _convert_sentence,
    _NotReady,
    TrainingExportError,
)
from tatar_preannotator.validate import validate_response
from zamanalif_selector.io import read_jsonl, write_jsonl, write_json
from zamanalif_selector.short import digest
from .word_evidence import OUT, WORK, CURATED, SELECTED, check, readonly
from .inference import inspect_prediction

# Keep apostrophes inside the model word. Digits, dashes between words, quote
# marks, punctuation and whitespace must align exactly outside lexical spans.
TARGET = re.compile(r"[A-Za-zÀ-ÖØ-öø-ɏʼ’'̀-ͯ]+(?:[-‐‑][A-Za-zÀ-ÖØ-öø-ɏʼ’'̀-ͯ]+)*")


def align(source, tokens, pred):
    if not pred["has_eos"] or set(pred["flags"]) & {
        "multiline",
        "invalid_output",
        "empty",
        "length",
        "word_count",
    }:
        return None
    target = pred["prediction"]
    spans = list(TARGET.finditer(target))
    if len(tokens) != len(spans):
        return None
    left = right = 0
    for t, m in zip(tokens, spans):
        if source[left : t["start"]] != target[right : m.start()] or not any(
            c.isalpha() and c != "ʼ" for c in m[0]
        ):
            return None
        left, right = t["end"], m.end()
    return spans if source[left:] == target[right:] else None


def assess(t, model, readings):
    expected = t["expected"]
    reasons = []
    if model is None:
        reasons.append("unaligned")
    if t["quote_boundary"]:
        reasons.append("attached_suffix")
    if t["resolution"] == "contextual_homonym" or len(readings) > 1:
        reasons.append("context")
    if expected is None:
        if t["basis"] != "contextual_homonym":
            reasons.append(
                "needs_dictionary" if t["basis"] == "unreviewed_word" else t["basis"]
            )
    else:
        if t["basis"] == "dictionary":
            origin = t["reviewed_origin"]
            variants = (
                [t["branches"][origin]]
                if origin in ("N", "RL")
                else t["branches"].values()
            )
            if expected not in variants:
                reasons.append("dictionary_exception")
        if readings and fold("zamanalif", expected) not in readings:
            reasons.append("evidence_conflict")
        if model is not None and model != expected:
            reasons.append(
                "case_mismatch"
                if fold("zamanalif", model) == fold("zamanalif", expected)
                else "spelling_mismatch"
            )
        if not readings and t["basis"] == "automatic":
            reasons.append("unseen_rule")
    return reasons


def batch_ids(rows):
    # Alternate rounding so the two 2,500-row buckets balance in each batch.
    groups = defaultdict(list)
    for r in rows:
        groups[r["bucket"], r["category"]].append(r["id"])
    schedule = defaultdict(list)
    for (length, cat), ids in sorted(groups.items()):
        ids.sort(key=lambda uid: hashlib.sha256(("phase4:" + uid).encode()).digest())
        offset = 50 if (length == "4-6") != (cat == "everyday") else 0
        for n in range(100):
            lo = (len(ids) * n + offset) // 100
            hi = (len(ids) * (n + 1) + offset) // 100
            schedule[n + 1].extend(ids[lo:hi])
    check(all(len(v) == 100 for v in schedule.values()), "Unexpected batch size")
    return {uid: b for b, ids in schedule.items() for uid in ids}


def isolated_check(resolver, surface, origin, homonym):
    """Probe the exporter even when another unresolved word blocks the sentence."""
    token = dict(text=surface, label=origin, homonym=homonym)
    try:
        result = _convert_sentence(
            _SentenceRecord("isolated", surface, True, [token]),
            resolver.words,
            {},
            resolver.policy,
            resolver.resolutions,
        )
    except TrainingExportError as error:
        return [str(error)]
    if isinstance(result, _NotReady):
        return [result.reason]
    return [v for k, v in vars(result).items() if k.endswith("_error") and v]


def draft(row, resolver):
    tokens = []
    for t in row["tokens"]:
        item = dict(text=t["surface"], label=t["origin"])
        if t["resolution"] == "contextual_homonym":
            item["homonym"] = True
        tokens.append(item)
    sid = row["sample_id"]
    item = dict(id=sid, tatar=True, tokens=tokens)
    result = validate_response(json.dumps([item]), [Sample(sid, row["source"])])
    check(result.ok and not result.warnings, result.errors or result.warnings)
    try:
        converted = _convert_sentence(
            _SentenceRecord(sid, row["source"], True, tokens),
            resolver.words,
            resolver.context,
            resolver.policy,
            resolver.resolutions,
        )
    except TrainingExportError as exc:
        return item, None, [str(exc)]
    if isinstance(converted, _NotReady):
        return item, None, [converted.reason]
    issues = [v for k, v in vars(converted).items() if k.endswith("_error") and v]
    return item, converted.text, issues


def jsonstr(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def build(out):
    manifest = json.loads((OUT / "evidence_manifest.json").read_text())
    for name, value in manifest["sha256"].items():
        check(digest(OUT / name) == value, name)
    info = json.loads((OUT / "snapshot.json").read_text())
    check(
        digest(WORK) == info["working_sha256"]
        and digest(SELECTED) == info["selected_sha256"],
        "Snapshot changed",
    )
    selection = list(read_jsonl(SELECTED))
    batches = batch_ids(selection)
    evidence = {r["word"]: r["readings"] for r in read_jsonl(OUT / "evidence.jsonl")}
    sources = list(read_jsonl(OUT / "independent.jsonl"))
    with closing(readonly(WORK)) as src:
        resolver = CorpusResolver(WORK, src, info["policy"])
        prepared = [draft(r, resolver) for r in sources]
        probe = lru_cache(None)(lambda s, o, h: isolated_check(resolver, s, o, h))
        for row in sources:
            for t in row["tokens"]:
                if t["expected"] is not None and t["basis"] != "literal":
                    issues = probe(
                        t["surface"],
                        t["origin"],
                        t["resolution"] == "contextual_homonym",
                    )
                    if issues:
                        t["token_export_warnings"] = issues
    print("Validated draft token spans and checked export rules", flush=True)
    file = CURATED / "predictions.jsonl"
    pred_sha = digest(file)
    check(
        pred_sha
        == json.loads((CURATED / "report.json").read_text())["sha256"][file.name],
        "Predictions changed",
    )
    report = Counter()
    reasons = Counter()
    status = Counter()
    queue = defaultdict(list)
    ids = set()
    with closing(sqlite3.connect(out / "verification.sqlite")) as db:
        db.executescript("""
        pragma foreign_keys=on;
        create table evidence(word text primary key, readings text not null);
        create table sentences(id text primary key, sample_id text unique, batch integer,
          source text, prediction text, raw_prediction text, model_flags text,
          expected text, export_issues text, draft text, review integer);
        create table words(id text references sentences, idx integer, word text references evidence,
          surface text,start integer,end integer,model text,model_start integer,model_end integer,
          native text,loan text,expected text,basis text,origin text,reasons text,status text,primary key(id,idx));
        create index forms on words(word);
        create index review on words(status);
        create index batches on sentences(batch);
        """)
        db.executemany(
            "insert into evidence values (?,?)",
            ((w, jsonstr(e)) for w, e in evidence.items()),
        )
        for row, sel, pred, (item, expected, issues) in zip(
            sources, selection, read_jsonl(file), prepared, strict=True
        ):
            uid = row["id"]
            check(
                uid == sel["id"] == pred["id"]
                and uid not in ids
                and sel["sentence"] == row["source"] == pred["cyrillic"],
                uid,
            )
            ids.add(uid)
            recomputed = inspect_prediction(
                {"cyrillic": row["source"]}, pred["raw_prediction"], pred["has_eos"]
            )
            check(all(pred[k] == v for k, v in recomputed.items()), uid)
            spans = align(row["source"], row["tokens"], pred)
            review = bool(
                issues
                or pred["flags"]
                or spans is None
                or expected != pred["prediction"]
            )
            details = []
            for t in row["tokens"]:
                idx = t["index"]
                span = spans[idx] if spans else None
                model = span[0] if span else None
                readings = evidence[t["word"]]
                why = assess(t, model, readings)
                if t.get("token_export_warnings"):
                    why.append("export_warning")
                reasons.update(why)
                kind = "review" if why else "match"
                status[kind] += 1
                if why:
                    review = True
                report["words"] += 1
                if t["expected"] is not None:
                    report["resolved"] += 1
                    if model is not None:
                        report["comparable"] += 1
                    if model == t["expected"]:
                        report["exact_word_agreement"] += 1
                details.append(
                    dict(
                        t,
                        model=model,
                        model_start=span.start() if span else None,
                        model_end=span.end() if span else None,
                        status=kind,
                        reasons=why,
                        history={w: v["sentences"] for w, v in readings.items()},
                    )
                )
            db.execute(
                "insert into sentences values (?,?,?,?,?,?,?,?,?,?,?)",
                (
                    uid,
                    row["sample_id"],
                    batches[uid],
                    row["source"],
                    pred["prediction"],
                    pred["raw_prediction"],
                    jsonstr(pred["flags"]),
                    expected,
                    jsonstr(issues),
                    jsonstr(item),
                    review,
                ),
            )
            db.executemany(
                "insert into words values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (
                    (
                        uid,
                        t["index"],
                        t["word"],
                        t["surface"],
                        t["start"],
                        t["end"],
                        t["model"],
                        t["model_start"],
                        t["model_end"],
                        t["branches"]["N"],
                        t["branches"]["RL"],
                        t["expected"],
                        t["basis"],
                        t["origin"],
                        jsonstr(t["reasons"]),
                        t["status"],
                    )
                    for t in details
                ),
            )
            queue[batches[uid]].append(
                dict(
                    id=uid,
                    sample_id=row["sample_id"],
                    source=row["source"],
                    prediction=pred["prediction"],
                    expected=expected,
                    model_flags=pred["flags"],
                    export_issues=issues,
                    review=review,
                    words=details,
                )
            )
            report["sentences"] += 1
            report["sentence_review"] += int(review)
            report["unaligned_sentences"] += int(spans is None)
            report["complete_rule_output"] += int(expected is not None)
            report["export_check_pass"] += int(expected is not None and not issues)
            report["exact_sentence_agreement"] += int(pred["prediction"] == expected)
        check(
            len(ids) == 10000
            and report["words"] == sum(s["word_count"] for s in selection),
            "Coverage mismatch",
        )
        db.commit()
        check(
            db.execute("pragma integrity_check").fetchone() == ("ok",)
            and not db.execute("pragma foreign_key_check").fetchall(),
            "SQLite check failed",
        )
        report["dictionary_forms"] = db.execute(
            "select count(distinct word) from words where basis='unreviewed_word'"
        ).fetchone()[0]
        report["context_required"] = db.execute(
            "select count(*) from words where basis='contextual_homonym'"
        ).fetchone()[0]
        report["distinct_review_forms"] = db.execute(
            "select count(distinct word) from words where status='review'"
        ).fetchone()[0]
        with (out / "review.csv").open("w", encoding="utf8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(
                [
                    "batch",
                    "id",
                    "sample_id",
                    "index",
                    "source",
                    "model",
                    "expected",
                    "native",
                    "loan",
                    "basis",
                    "reasons",
                    "sentence",
                ]
            )
            writer.writerows(
                db.execute("""select batch,id,sample_id,idx,surface,model,w.expected,native,loan,basis,reasons,source
                from words w join sentences using(id) where status='review' order by batch,id,idx""")
            )
    for b, rows in queue.items():
        write_jsonl(out / "batches" / f"{b:03}.jsonl", rows)
    summary = dict(
        counts=report,
        word_status=status,
        review_reasons=reasons,
        policy=info["policy"],
        predictions_sha256=pred_sha,
        working_sha256=info["working_sha256"],
        pilot_review=sum(r["review"] for b in range(1, 6) for r in queue[b]),
    )
    write_json(out / "report.json", summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    with TemporaryDirectory(dir=OUT) as tmp:
        stage = Path(tmp) / "verification"
        stage.mkdir()
        build(stage)
        target = OUT / "verification"
        if target.exists():
            # Never overwrite prior review artifacts.
            target = OUT / (
                "verification-" + digest(stage / "verification.sqlite")[:12]
            )
        if target.exists():
            check(
                digest(target / "verification.sqlite")
                == digest(stage / "verification.sqlite"),
                "Existing verification differs",
            )
        else:
            stage.rename(target)
        print("Verification directory", target)
