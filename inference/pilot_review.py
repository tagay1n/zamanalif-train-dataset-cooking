"""Replay the occurrence-level pilot judgments on the five reviewed batches."""

import csv
import json
from collections import Counter, defaultdict
from contextlib import closing
from pathlib import Path

from .pilot_index import PILOT, INDEX
from .word_evidence import (
    OUT,
    WORK,
    check,
    digest,
    readonly,
    read_jsonl,
    write_jsonl,
    fold,
    WORD,
)
from .word_verify import TARGET, write_json

INPUT = Path(__file__).with_name("pilot")
VERIFY = OUT / "verification"
RELEASE = Path("data/training.jsonl")


def decisions(filename, fields):
    result = {}
    with (INPUT / filename).open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="|"):
            check(None not in row and all(row.values()), str(row))
            key = tuple(row[x] for x in fields)
            check(key not in result, str(key))
            result[key] = row
    return result


def project(row, targets, repair=False):
    """Preserve every source gap. Offsets always refer to the unmodified source."""
    src = row["source"]
    parts = []
    pos = 0
    for i, (w, t) in enumerate(zip(row["words"], targets, strict=True)):
        start, end = w["start"], w["end"]
        check(
            i == w["index"] and pos <= start and src[start:end] == w["surface"],
            row["id"],
        )
        check(
            TARGET.fullmatch(t) and t.count("-") == w["surface"].count("-"),
            str(w["surface"]),
        )
        parts.extend([src[pos:start], t])
        pos = end
    result = "".join(parts) + src[pos:]
    if repair:
        check(
            row["id"] == "short_007938"
            and src.startswith("ХҮ гасырдан ")
            and result.startswith("XV "),
            src,
        )
        src = "XV" + src[2:]
    return src, result


def release_readings(wanted, path=RELEASE):
    # A release pair is evidence only when the complete boundaries agree.
    seen = defaultdict(Counter)
    count = 0
    for r in read_jsonl(path):
        a, b = r["cyrillic"], r["zamanalif"]
        if WORD.sub("§", a) != TARGET.sub("§", b):
            continue
        count += 1
        for s, t in zip(WORD.findall(a), TARGET.findall(b), strict=True):
            if s.lower() in wanted:
                seen[s.lower()][fold("zamanalif", t)] += 1
    return seen, count


def main():
    release = RELEASE
    for line in (INPUT / "inputs.sha256").read_text().splitlines():
        hashcode, name = line.split("  ")
        if Path(name) == RELEASE and digest(RELEASE) != hashcode:
            release = OUT.parent / "phase6" / "pilot-release.jsonl"
            name = str(release)
        check(digest(Path(name)) == hashcode, "Review inputs changed: " + name)
    check(
        digest(WORK)
        == json.loads((OUT / "snapshot.json").read_text())["working_sha256"],
        "Snapshot changed",
    )
    readings = decisions("readings.psv", ("id", "surface"))
    notes = decisions("notes.psv", ("id",))
    batches = [
        (b, r)
        for b in range(1, 6)
        for r in read_jsonl(VERIFY / "batches" / f"{b:03}.jsonl")
    ]
    ids = {r["id"] for b, r in batches}
    check(len(ids) == len(batches) == 500, "Pilot size")
    wanted = {w["word"] for _, r in batches for w in r["words"]}
    relhash = digest(release)
    released, aligned = release_readings(wanted, release)
    check(relhash == digest(release), "Release changed")
    prior = {r["word"]: r["readings"] for r in read_jsonl(INDEX)}
    cohort = defaultdict(list)
    with closing(readonly(VERIFY / "verification.sqlite")) as db:
        for key, uid, model, expected in db.execute(
            "select word,id,model,expected from words order by id,idx"
        ):
            if key in wanted:
                cohort[key].append((uid, model, expected))
    results = []
    counts = Counter()
    for b, r in batches:
        uid = r["id"]
        n = str(int(uid.split("_")[1]))
        note = notes.pop((n,), {})
        action = note.get("action", "keep")
        check(action in ("hold", "keep", "repair"), uid)
        targets = []
        for w in r["words"]:
            key = w["word"]
            choice = readings.pop((n, w["surface"]), None)
            model, expected = w["model"], w["expected"]
            if (
                expected is None
                or model != expected
                or set(w["reasons"]) & {"evidence_conflict", "export_warning"}
            ):
                check(choice is not None, uid + " " + w["surface"])
            t = choice["suggestion"] if choice else expected
            targets.append(t)
            history = prior.get(key, {})
            check(w["history"] == {k: v["sentences"] for k, v in history.items()}, uid)
            latin = fold("zamanalif", t)
            conflict = bool(history and latin not in history)
            release_conflict = bool(released[key] and latin not in released[key])
            check(
                not (conflict or release_conflict) or choice,
                uid + " unexplained conflict",
            )
            w.update(
                proposed=t,
                reason=choice["reason"] if choice else None,
                previous_examples={
                    k: [e["sample_id"] for e in v["examples"]]
                    for k, v in history.items()
                },
                release_occurrences=released[key],
                history_conflict=conflict,
                release_conflict=release_conflict,
                comparable=model is not None,
                changed=model is not None and model != t,
                cohort_occurrences=len(cohort[key]),
            )
            counts["words"] += 1
            counts["specific_judgments"] += int(choice is not None)
            counts["word_changes"] += int(w["changed"])
            counts["unaligned_words"] += int(model is None)
            counts["history_conflicts"] += int(conflict)
            counts["release_conflicts"] += int(release_conflict)
            counts["rules_and_model_overruled"] += int(
                model == expected and model is not None and model != t
            )
        source, target = project(r, targets, action == "repair")
        r.update(
            batch=b,
            proposed_source=source,
            proposed_target=target,
            note=note.get("note"),
            disposition="draft" if action == "keep" else action,
            changed=target != r["prediction"],
        )
        results.append(r)
        counts[r["disposition"]] += 1
        counts["sentences"] += 1
        counts["control_sentences"] += int(not r["review"])
        counts["control_changes"] += int(not r["review"] and r["changed"])
        counts["sentence_changes"] += int(r["changed"])
        counts["draft_changes"] += int(r["changed"] and action == "keep")
        counts["model_flagged"] += int(bool(r["model_flags"]))
        counts["source_changes"] += int(source != r["source"])
    check(
        not readings and not notes,
        "Unmatched decisions " + str((list(readings), list(notes))),
    )
    check(counts["words"] == 4053, "Incomplete word review")
    variants = defaultdict(set)
    for r in results:
        for w in r["words"]:
            variants[w["word"]].add(fold("zamanalif", w["proposed"]))
    counts["distinct_forms"] = len(variants)
    differing = {k: sorted(v) for k, v in variants.items() if len(v) > 1}
    check(differing == {"я": ["ya", "yä"]}, "Review new contextual variation")
    with (PILOT / "decisions.md").open("w", encoding="utf-8") as f:
        print(
            "# Pilot decisions\n\nAll readings are proposals. Original sources remain unchanged.\n",
            file=f,
        )
        for title, group in [
            ("Source repair", [r for r in results if r["disposition"] == "repair"]),
            ("Held for review", [r for r in results if r["disposition"] == "hold"]),
            (
                "Revised drafts",
                [r for r in results if r["disposition"] == "draft" and r["changed"]],
            ),
        ]:
            print(f"## {title} ({len(group)})\n", file=f)
            for r in group:
                print(f"### {r['id']} · {r['sample_id']}\n\n{r['source']}\n", file=f)
                if r["source"] != r["proposed_source"]:
                    print(f"Proposed source · {r['proposed_source']}\n", file=f)
                print(f"Proposed reading · {r['proposed_target']}\n", file=f)
                if r["note"]:
                    print(r["note"] + "\n", file=f)
                for w in r["words"]:
                    if w["reason"]:
                        model = w["model"] or "unaligned"
                        print(
                            f"- **{w['surface']}** · `{model}` → `{w['proposed']}`  {w['reason']}",
                            file=f,
                        )
                print(file=f)
    write_jsonl(PILOT / "audit.jsonl", results)
    with (PILOT / "review.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "id",
                "batch",
                "disposition",
                "original",
                "proposed_source",
                "model_cleaned",
                "proposed_target",
                "model_flags",
                "note",
                "decisions",
            ]
        )
        for r in results:
            details = " | ".join(
                f"{w['surface']} → {w['proposed']} — {w['reason']}"
                for w in r["words"]
                if w["reason"]
            )
            writer.writerow(
                [
                    r["id"],
                    r["batch"],
                    r["disposition"],
                    r["source"],
                    r["proposed_source"],
                    r["prediction"],
                    r["proposed_target"],
                    ",".join(r["model_flags"]),
                    r["note"],
                    details,
                ]
            )
    check_keys = {
        w["word"]
        for r in results
        for w in r["words"]
        if w["reason"] or w["release_conflict"]
    }
    write_jsonl(
        PILOT / "parallels.jsonl",
        (
            dict(
                word=k,
                history=prior.get(k, {}),
                release=released[k],
                other_candidates=[
                    dict(id=i, model=m, expected=e)
                    for i, m, e in cohort[k]
                    if i not in ids
                ],
            )
            for k in sorted(check_keys)
        ),
    )
    write_json(
        PILOT / "report.json",
        dict(
            counts=counts,
            contextual_variants=differing,
            release_sha256=relhash,
            release_aligned_sentences=aligned,
            hashes={
                p.name: digest(p)
                for p in [
                    *INPUT.glob("*.psv"),
                    PILOT / "audit.jsonl",
                    PILOT / "review.csv",
                    PILOT / "parallels.jsonl",
                    PILOT / "decisions.md",
                ]
            },
        ),
    )
    print(counts)


if __name__ == "__main__":
    main()
