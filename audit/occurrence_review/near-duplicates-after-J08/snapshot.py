from collections import Counter, defaultdict
from dataclasses import astuple
from datetime import datetime, timezone
from pathlib import Path
import csv
import hashlib
import json
import sqlite3

from tatar_preannotator import training_export as t

OUT = Path(__file__).resolve().parent
AUDIT = OUT.parent
PREV = AUDIT / "near-duplicates-after-30"
DB = Path("data/zamanalif.sqlite")
EXPORT = Path("data/training.jsonl")
MANIFEST = Path("data/training.jsonl.manifest.json")
CP = json.loads((AUDIT / "checkpoint.json").read_text())
LOGS = [AUDIT / f for f in CP["applied_since_baseline"]]
ARCHIVED = {}
release_path = AUDIT / "review-26-30/C01-J08-release.json"
if release_path.exists():
    release = json.loads(release_path.read_text())
    backup = Path(release["baseline_backup"])
    LOGS = [
        AUDIT / name for name in release["approval_log_sha256"]
        if name.startswith("review-26-30/") and name.endswith("-applied.json")
    ]
    ARCHIVED = {str(p): backup / p.name for p in (EXPORT, MANIFEST, Path("DATASET_CARD.md"))}
    EXPORT, MANIFEST = ARCHIVED[str(EXPORT)], ARCHIVED[str(MANIFEST)]


def sha(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def write(name, data):
    dest = OUT / name
    tmp = dest.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(dest)


def tsv(name, fields, records):
    dest = OUT / name
    tmp = dest.with_suffix(".tmp")
    with tmp.open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_ALL, lineterminator="\n")
        writer.writerow(fields.split())
        writer.writerows(records)
    tmp.replace(dest)


def inputs():
    expected = json.loads((AUDIT / "batch-30/inputs.json").read_text())["sha256"]
    expected[str(DB)] = CP["review_decisions_26_30"]["sqlite_sha256"]
    for path, digest in expected.items():
        assert sha(ARCHIVED.get(path, path)) == digest, path
    assert not any(Path(str(DB) + ext).exists() for ext in ("-wal", "-journal"))
    return {**expected, **{str(p): sha(p) for p in [*LOGS, PREV / "candidates.tsv", PREV / "summary.json"]}}


def inventory():
    baseline = {}
    row = {}
    with EXPORT.open() as f:
        for i, obj in enumerate(map(json.loads, f), 1):
            sid = obj["id"]
            assert sid not in row
            row[sid] = i
            baseline[sid] = (obj["cyrillic"], obj["zamanalif"])
    assert len(row) == 29514 and list(row) == sorted(row)
    projected = baseline.copy()
    changes = defaultdict(list)
    for path in LOGS:
        for edit in json.loads(path.read_text())["approved_changes"]:
            assert row[edit["sample_id"]] == edit["export_row"]
            changes[edit["sample_id"]].append(edit)
    assert len(changes) == 155 and sum(map(len, changes.values())) == 160
    for sid, edits in changes.items():
        fields = list(baseline[sid])
        for i, field in enumerate(("source", "target")):
            limit = len(fields[i])
            for edit in sorted(edits, key=lambda x: -x[field + "_offset"]):
                if edit["field"] not in (field, "both"):
                    continue
                pos = edit[field + "_offset"]
                if edit["field"] == "both":
                    old, new = edit[field], edit[field + "_after"]
                else:
                    old, new = edit["before"], edit["after"]
                assert fields[i].startswith(old, pos) and pos + len(old) <= limit
                fields[i] = fields[i][:pos] + new + fields[i][pos+len(old):]
                limit = pos
        projected[sid] = tuple(fields)
        assert projected[sid] != baseline[sid]
    return row, baseline, projected, changes


def verify():
    hashes = inputs()
    row, baseline, projected, changes = inventory()
    policy = json.loads(MANIFEST.read_text())["effective_policy"]
    conn = sqlite3.connect(DB.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    words = t.load_reviewed_words(DB, connection=conn)
    reviews = t.read_contextual_reviews(conn)
    resolutions = t.read_word_decisions(conn)
    t._validate_reviewed_dictionary(words)
    first, duplicates, excluded, counts, seen = {}, [], [], Counter(), set()
    for rec in t._read_annotated_records(conn):
        sid = rec.sample_id
        counts["annotated"] += 1
        if not rec.tatar:
            counts["non_tatar"] += 1
            continue
        if t._excluded_source_layout(rec):
            excluded.append(sid)
            continue
        out = t._convert_sentence(rec, words, reviews, policy, resolutions)
        assert isinstance(out, t._ConvertedSentence) and not any(astuple(out)[1:]), (sid, out)
        t._validate_resolved_sentence(sid, out.text)
        pair = (rec.text, out.text)
        counts["eligible_before_exact_deduplication"] += 1
        if sid in projected:
            assert projected[sid] == pair, sid
            seen.add(sid)
        if pair in first:
            keep = first[pair]
            duplicates.append((keep, row[keep], sid, row.get(sid, ""), "new" if sid in row else "previous"))
        else:
            assert sid in projected, sid
            first[pair] = sid
        if counts["annotated"] % 5000 == 0:
            print("Checked", counts["annotated"], flush=True)
    conn.close()
    assert seen == row.keys()
    assert len({s for s, z in first}) == len(first)
    assert len(first) == 29513 and len(duplicates) == 40
    assert [x[:4] for x in duplicates if x[4] == "new"] == [("sent_007074", 6752, "sent_016893", 16477)]
    assert inputs() == hashes
    tsv("exact-duplicates.tsv", "kept_id kept_row repeated_id repeated_row status", duplicates)
    write("verification.json", dict(utc=datetime.now(timezone.utc).isoformat(), sha256=hashes,
          counts=counts, excluded=excluded, checked_baseline_ids=len(seen), changed=len(changes),
          exact_repeats=len(duplicates), unique_pairs=len(first), conflicting_sources=0))
    print(counts, len(duplicates), len(first))


if __name__ == "__main__":
    verify()
