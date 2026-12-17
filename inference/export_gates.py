"""Dry-run the production exporter against Phase 6. Never grant approvals."""

from collections import Counter, defaultdict
from contextlib import closing
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

from tatar_preannotator import training_export as export
from tatar_preannotator.corpus_index import CorpusResolver
from tatar_preannotator.literal_projection import literal_source_view
from tatar_preannotator.schema import Sample
from tatar_preannotator.validate import validate_response
from .near_matches import matches
from .latest_evidence import DEST, LIVE, META
from .word_evidence import check, digest, readonly, read_jsonl, write_jsonl
from .word_verify import write_json

AUDIT = DEST / "audit.jsonl"


def inspect(row, resolver):
    sid = row["sample_id"]
    source, target = row["proposed_source"], row["proposed_target"]
    issues = defaultdict(list)
    if row["disposition"] != "draft":
        issues["pending_review"].append(row["disposition"])
    if source != row["source"]:
        issues["source_change"].append(source)
    tokens = []
    # Phase 6 repairs preserve character offsets, including ХҮ -> XV.
    view = literal_source_view(source)
    check(len(source) == len(row["source"]), sid)
    for i, word in enumerate(row["words"]):
        start, end = word["start"], word["end"]
        check(row["source"][start:end] == word["surface"] and i == word["index"], sid)
        text = source[start:end]
        if text == "XV" and word.get("original_surface", word["surface"]) == "ХҮ":
            continue  # literal outside the Cyrillic annotation
        token = dict(text=text, label=word["origin"])
        if word["resolution"] == "contextual_homonym":
            token["homonym"] = True
        tokens.append(token)
        try:
            result = export.resolve_training_token(
                sid,
                len(tokens) - 1,
                token,
                resolver.words,
                resolver.context,
                resolver.policy,
                resolver.resolutions,
                projected_text=view[start:end],
            )
            if result.text is None:
                issues[result.source].append([i, text, word["proposed"]])
            elif result.text != word["proposed"]:
                issues["word_difference"].append(
                    [i, text, result.text, word["proposed"]]
                )
        except export.TrainingExportError as error:
            issues["conversion"].append(str(error))
    response = validate_response(
        json.dumps([dict(id=sid, tatar=True, tokens=tokens)]), [Sample(sid, source)]
    )
    if not response.ok or response.warnings:
        issues["annotation"].extend(map(str, response.errors + response.warnings))
    record = export._SentenceRecord(sid, source, True, tokens)
    if export._excluded_source_layout(record):
        issues["excluded_layout"].append(sid)
    try:
        export._validate_resolved_sentence(sid, target)
        converted = export._convert_sentence(
            record,
            resolver.words,
            resolver.context,
            resolver.policy,
            resolver.resolutions,
        )
        if isinstance(converted, export._NotReady):
            issues["not_ready"].append(converted.reason)
        else:
            for field, value in vars(converted).items():
                if field.endswith("_error") and value:
                    issues[field].append(value)
            export._validate_resolved_sentence(sid, converted.text)
            if converted.text != target:
                issues["target_difference"].append(converted.text)
    except export.TrainingExportError as error:
        issues["conversion"].append(str(error))
    return tokens, dict(issues)


def check_duplicates(rows, release):
    by_source = defaultdict(list)
    for pair in release:
        by_source[pair["cyrillic"]].append((pair["id"], pair["zamanalif"]))
    for row in rows:
        by_source[row["source"]].append((row["id"], row["target"]))
    for row in rows:
        for uid, target in by_source[row["source"]]:
            if uid != row["id"]:
                key = (
                    "duplicate" if target == row["target"] else "conflicting_duplicate"
                )
                row["issues"].setdefault(key, []).append(uid)


def run(snapshot, output, policy):
    rows = []
    annotations = {}
    with (
        closing(readonly(Path("data/zamanalif.sqlite"))) as src,
        closing(sqlite3.connect(snapshot)) as db,
    ):
        src.backup(db)
        resolver = CorpusResolver(snapshot, db, policy)
        existing = {r[0] for r in db.execute("select id from samples")}
        for row in read_jsonl(AUDIT):
            sid = row["sample_id"]
            check(sid not in existing and sid not in annotations, sid)
            tokens, issues = inspect(row, resolver)
            annotations[sid] = json.dumps(tokens, ensure_ascii=False)
            rows.append(
                dict(
                    id=row["id"],
                    sample_id=sid,
                    source=row["proposed_source"],
                    target=row["proposed_target"],
                    issues=issues,
                )
            )
        check(len(rows) == len({r["id"] for r in rows}) == 10000, "Incomplete batch")
        check_duplicates(rows, read_jsonl(LIVE))
        candidates = sorted(
            (r for r in rows if not r["issues"]), key=lambda r: r["sample_id"]
        )
        for r in candidates:
            sid = r["sample_id"]
            db.execute("insert into samples(id,text) values (?,?)", (sid, r["source"]))
            db.execute(
                """insert into preannotation_state(sample_id,status,tatar,tokens_json,updated_at)
                          values (?, 'annotated', 1, ?, CURRENT_TIMESTAMP)""",
                (sid, annotations[sid]),
            )
        db.commit()

    export.export_training_dataset(snapshot, output)
    with output.open("rb") as combined, LIVE.open("rb") as baseline:
        for line in baseline:
            check(combined.readline() == line, "Main release changed")
        for r in candidates:
            expected = dict(
                id=r["sample_id"], cyrillic=r["source"], zamanalif=r["target"]
            )
            check(json.loads(combined.readline()) == expected, r["id"])
        check(not combined.read(), "Unexpected export rows")
    manifest = json.loads(META.read_text())
    for name in ("annotated_sentences", "tatar_sentences", "exported_sentences"):
        manifest["counts"][name] += len(candidates)
    check(
        json.loads(Path(str(output) + ".manifest.json").read_text()) == manifest,
        "Unexpected changes in export counts, policy or skips",
    )
    return rows


def main():
    report = json.loads((DEST / "report.json").read_text())
    expected = {AUDIT: report["digests"][AUDIT.name]}
    for path in (LIVE, META):
        expected[path] = report["release"]["sha256"][path.name]

    def verify_inputs():
        for path, sha in expected.items():
            check(digest(path) == sha, f"{path} changed. Refresh Phase 6 first.")

    verify_inputs()
    check(
        report["release"]["policy"] == export.parse_policy_overrides([])[0],
        "Policy drift",
    )
    with TemporaryDirectory() as tmp:
        rows = run(
            Path(tmp) / "trial.sqlite",
            Path(tmp) / "trial.jsonl",
            report["release"]["policy"],
        )
    verify_inputs()
    return report_results(rows, expected)


def report_results(rows, expected):
    pairs = sorted(matches(read_jsonl(LIVE), rows))
    flagged = {uid for a, b, _ in pairs for uid in (a, b)}
    for row in rows:
        row["duplicate_review"] = row["id"] in flagged
    blocked = sum(bool(r["issues"]) for r in rows)
    pending = sum(bool(r["issues"]) or r["duplicate_review"] for r in rows)
    write_jsonl(
        DEST / "near-matches.jsonl",
        (dict(first=a, second=b, reason=k) for a, b, k in pairs),
    )
    stats = dict(
        inputs={p.name: v for p, v in expected.items()},
        total=len(rows),
        matched=len(rows) - blocked,
        blocked=blocked,
        near_pairs=len(pairs),
        pending_including_duplicate_review=pending,
        issues=Counter(k for r in rows for k in r["issues"]),
    )
    write_jsonl(DEST / "export-gates.jsonl", rows)
    write_json(DEST / "export-gates.json", stats)
    print(json.dumps(stats, indent=2))
    return int(bool(pending))


if __name__ == "__main__":
    raise SystemExit(main())
