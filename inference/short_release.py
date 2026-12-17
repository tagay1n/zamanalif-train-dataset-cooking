"""Build the isolated combined snapshot, then compare every production export row."""

from collections import Counter, defaultdict
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

from .adjudicate import (
    DB,
    OUT,
    INPUTS,
    LIVE,
    META,
    resolve,
    check,
    export,
    read_jsonl,
)
from .near_matches import matches
from .decision_report import summarize
from .word_evidence import digest, readonly, write_jsonl
from zamanalif_selector.io import write_json

# Distinct grammar or lexical variants, retained together outside evaluation.
NEAR = {
    (1255, 4194): "document case",
    (504, 12091): "definite object",
    (28, 6382): "voice",
    (499, 6899): "possessive ending",
    (6585, 7110): "different subject pronoun",
    (1181, 7183): "different verbs",
    (192, 8135): "tense",
    (4695, 8162): "reflexive form",
    (7924, 8853): "chapter or part",
    (5188, 8853): "before or at the start",
    (796, 8924): "object case",
    (7396, 9051): "tense",
    (1037, 9368): "case or postposition",
    (4255, 9589): "adjective or adverb",
    (202, 9955): "aspect",
}


def partition(rows, existing):
    groups = defaultdict(list)
    goals = Counter()
    for r in rows:
        groups[r["source_id"]].append(r)
        goals[r["bucket"], r["category"]] += 1
    for k in goals:
        goals[k] //= 5
    avoid = {f"short_{i:06}" for pair in NEAR for i in pair}
    allowed = [
        doc
        for doc, rs in groups.items()
        if doc not in existing and not any(r["id"] in avoid for r in rs)
    ]

    def priority(doc):
        return (len(groups[doc]) == 1, sha256(("holdout-v1/" + doc).encode()).digest())

    chosen = set()
    for doc in sorted(allowed, key=priority):
        counts = Counter((r["bucket"], r["category"]) for r in groups[doc])
        if counts <= goals:
            goals.subtract(counts)
            chosen.add(doc)
    check(not +goals, dict(goals))
    for r in rows:
        r["split"] = "evaluation" if r["source_id"] in chosen else "train"


def validate(rows):
    check(
        len(rows)
        == len({r["sample_id"] for r in rows})
        == len({r["id"] for r in rows})
        == 10000,
        "coverage",
    )
    check(len({r["source"] for r in rows}) == 10000, "duplicate sources")
    check(max(Counter(r["source_id"] for r in rows).values()) <= 20, "document cap")
    for label, n in zip(
        ("1-3", "4-6", "7-10", "11-15", "16-20"),
        (2000, 2500, 2500, 2000, 1000),
        strict=True,
    ):
        group = [r for r in rows if r["bucket"] == label]
        check(
            Counter(r["category"] for r in group)
            == dict(difficult=n * 7 // 10, everyday=n * 3 // 10),
            label,
        )
        check(sum(r["removed_period"] for r in group) <= n * 0.15, label)
    pairs = list(matches(read_jsonl(LIVE), rows))
    check(all(a.startswith("short_") and k == "near" for a, b, k in pairs), pairs)
    check({(int(a[6:]), int(b[6:])) for a, b, k in pairs} == NEAR.keys(), pairs)


def stage(snapshot):
    with closing(readonly(DB)) as live, closing(sqlite3.connect(snapshot)) as db:
        live.backup(db)
        docs = {x[0] for x in db.execute("select distinct source_id from samples")}
        rows = resolve(snapshot, db)
        validate(rows)
        partition(rows, docs)
        for r in rows:
            sid = r["sample_id"]
            db.execute(
                "insert into samples(id,source_id,text) values (?,?,?)",
                (sid, r["source_id"], r["source"]),
            )
            db.execute(
                """insert into preannotation_state(sample_id,status,tatar,tokens_json,updated_at)
      values (?, 'annotated',1,?,CURRENT_TIMESTAMP)""",
                (sid, json.dumps(r["tokens"], ensure_ascii=False)),
            )
            for d in r["decisions"]:
                db.execute(
                    """insert into contextual_reviews(sample_id,token_index,normalized_word,zamanalif_dsl,origin,updated_at)
                 values(?,?,?,?,?,CURRENT_TIMESTAMP)""",
                    (sid, d["index"], d["normalized_word"], d["reading"], d["origin"]),
                )
        db.commit()
        check(db.execute("pragma integrity_check").fetchone() == ("ok",), "integrity")
    return rows


def compare(folder, rows):
    output = folder / "combined.jsonl"
    with output.open("rb") as combined, LIVE.open("rb") as live:
        for line in live:
            check(combined.readline() == line, "main release changed")
        pairs = []
        for r in rows:
            item = json.loads(combined.readline())
            check(
                item
                == dict(id=r["sample_id"], cyrillic=r["source"], zamanalif=r["target"]),
                r["id"],
            )
            pairs.append(item)
        check(not combined.read(), "extra rows")
    manifest = json.loads(META.read_text())
    for k in ("annotated_sentences", "tatar_sentences", "exported_sentences"):
        manifest["counts"][k] += len(rows)
    check(
        json.loads((folder / "combined.jsonl.manifest.json").read_text()) == manifest,
        "policy or skips changed",
    )
    for split in ("train", "evaluation"):
        write_jsonl(
            folder / (split + ".jsonl"),
            (p for p, r in zip(pairs, rows, strict=True) if r["split"] == split),
        )
    write_jsonl(folder / "short.jsonl", pairs)
    write_jsonl(folder / "decisions.jsonl", rows)
    write_jsonl(
        folder / "replacements.jsonl", (r for r in rows if r["id"] != r["original_id"])
    )
    summarize(folder, rows)
    stats = dict(
        count=len(rows),
        words=sum(r["word_count"] for r in rows),
        contextual=sum(len(r["decisions"]) for r in rows),
        replacements=sum(r["id"] != r["original_id"] for r in rows),
        corrections=sum(r["source"] != r["original_source"] for r in rows),
        splits=Counter(r["split"] for r in rows),
        resolution=Counter(r["resolution"] for r in rows),
        inputs={str(p): h for p, h in INPUTS.items()},
        sha256={
            p.name: digest(p)
            for p in folder.iterdir()
            if p.is_file() and p.name != "report.json"
        },
    )
    check(stats["splits"] == dict(train=8000, evaluation=2000), stats["splits"])
    write_json(folder / "report.json", stats)
    print(json.dumps(stats, indent=2))


def verify():
    for p, h in INPUTS.items():
        check(digest(p) == h, f"Changed input {p}. Recheck decisions.")


def main():
    verify()
    OUT.mkdir(mode=0o700, exist_ok=True)
    with TemporaryDirectory(dir=OUT) as tmp:
        folder = Path(tmp)
        snapshot = folder / "reviewed.sqlite"
        rows = stage(snapshot)
        print("Verified short decisions. Exporting combined snapshot.", flush=True)
        export.export_training_dataset(snapshot, folder / "combined.jsonl")
        verify()
        compare(folder, rows)
        for p in sorted(folder.iterdir(), key=lambda p: p.name == "report.json"):
            p.replace(OUT / p.name)


if __name__ == "__main__":
    main()
