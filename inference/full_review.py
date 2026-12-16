"""Reproduce the 95 follow-up batches and cross-check them with the pilot."""

from collections import Counter, defaultdict
from pathlib import Path
import csv
import json
import re
from .pilot_review import VERIFY, PILOT
from .latest_evidence import LIVE, META, build
from .word_evidence import (
    OUT,
    WORK,
    check,
    digest,
    fold,
    read_jsonl,
    write_jsonl,
    _apply_source_case,
)
from .word_verify import TARGET, write_json
from .review_reports import report

HERE = Path(__file__).with_name("review")
DEST = OUT.parent / "phase6"
REPAIRS = {
    "соцгы": "Соңгы",
    "партиянец": "партиянең",
    "яца": "яңа",
    "оешмаларыныц": "оешмаларының",
    "совхозларныц": "совхозларның",
    "зиратыныц": "зиратының",
    "кытайныц": "Кытайның",
    "иц": "иң",
}


def latin(t):
    return fold("zamanalif", t) if t else None


def assignments():
    decisions = {}
    holds = defaultdict(list)
    for name in ("decisions", "holds"):
        with (HERE / (name + ".psv")).open(encoding="utf8") as file:
            for entry in csv.DictReader(file, delimiter="|"):
                check(None not in entry and all(entry.values()), str(entry))
                for n in entry["ids"].split():
                    uid = f"short_{int(n):06}"
                    if name == "holds":
                        holds[uid].append((entry["group"], entry["reason"]))
                    else:
                        k = uid, entry["word"]
                        check(k not in decisions, str(k))
                        decisions[k] = entry
    return decisions, holds


def contextual():
    with (HERE / "context.psv").open(encoding="utf8") as f:
        return {r["word"]: r for r in csv.DictReader(f, delimiter="|")}


CONTEXT = contextual()


def decide(w, manual):
    model, expected = w["model"], w["expected"]
    if manual:
        t = manual["reading"]
        if t[0].islower() and w["surface"][0].isupper():
            t = _apply_source_case(w["surface"], t)
        return t, manual["group"], manual["reason"]
    if model is None:
        check(expected is not None, w["surface"])
        return (
            expected,
            "generation",
            "Rebuild from the independent reading and original punctuation.",
        )
    h = w["history"]
    if len(h) == 1 and expected and (model != expected or latin(expected) not in h):
        t = _apply_source_case(w["surface"], next(iter(h)))
        return t, "precedent", "Matching spelling in the latest export."
    if expected is not None:
        check(expected == model or len(h) == 1, w["surface"])
        if "context" in w["reasons"]:
            return (
                expected,
                "context",
                "Same contextual reading under independent conversion.",
            )
        if "dictionary_exception" in w["reasons"]:
            return (
                expected,
                "exception",
                "Reviewed dictionary exception under release policy.",
            )
        return expected, "agreement", "Independent rule and generation agree."
    if w["basis"] == "contextual_homonym":
        entry = CONTEXT[w["word"]]
        return (
            _apply_source_case(w["surface"], entry["reading"]),
            "context",
            entry["sense"],
        )
    branch = [k for k, v in w["branches"].items() if v == model]
    if branch:
        return (
            model,
            "branch",
            "Candidate follows the "
            + ",".join(branch)
            + " spelling branch. No dictionary approval.",
        )
    return (
        model,
        "mixed",
        "Review stem and ending separately. Neither complete branch matches.",
    )


def assemble(row):
    pos = 0
    sources = []
    targets = []
    for i, w in enumerate(row["words"]):
        a, b = w["start"], w["end"]
        check(
            i == w["index"] and pos <= a < b and row["source"][a:b] == w["surface"],
            row["id"],
        )
        t = w["proposed"]
        check(TARGET.fullmatch(t) or t == w["surface"] in ("ь", "ъ"), (row["id"], t))
        check(
            re.findall("[-‐‑]", t) == re.findall("[-‐‑]", w["surface"]), (row["id"], t)
        )
        gap = row["source"][pos:a]
        sources.extend((gap, w.get("repair", w["surface"])))
        targets.extend((gap, t))
        pos = b
    tail = row["source"][pos:]
    return "".join(sources) + tail, "".join(targets) + tail


def verify_inputs():
    for line in (HERE / "inputs.sha256").read_text().splitlines():
        checksum, path = line.split("  ")
        check(digest(Path(path)) == checksum, "Different inputs: " + path)
    check(
        digest(WORK)
        == json.loads((OUT / "snapshot.json").read_text())["working_sha256"],
        "Frozen snapshot changed",
    )


def main():
    verify_inputs()
    decisions, holds = assignments()
    used = set()
    pilot = list(read_jsonl(PILOT / "audit.jsonl"))
    batches = []
    for b in range(6, 101):
        batch = list(read_jsonl(VERIFY / "batches" / f"{b:03}.jsonl"))
        check(len(batch) == 100, str(b))
        batches.append(batch)
    rows = [r for batch in batches for r in batch]
    keys = {w["word"] for r in pilot + rows for w in r["words"]}
    history, metadata = build(keys)
    allrows = pilot + rows
    check(
        len({r["id"] for r in allrows})
        == len({r["sample_id"] for r in allrows})
        == len(allrows)
        == 10000,
        "Coverage",
    )
    check(sum(len(r["words"]) for r in allrows) == 80455, "Token count")
    for r in allrows:
        for w in r["words"]:
            prior = history.get(w["word"], {})
            w["phase4_history"] = w["history"]
            w["history"] = {x: v["sentences"] for x, v in prior.items()}
            w["previous_examples"] = {
                x: [e["sample_id"] for e in v["examples"]] for x, v in prior.items()
            }
            w["release_occurrences"] = {x: v["occurrences"] for x, v in prior.items()}
    for r in pilot:
        for w in r["words"]:
            conflict = bool(w["history"] and latin(w["proposed"]) not in w["history"])
            check(
                not conflict or w["reason"],
                ("Revisit pilot decision", r["id"], w["surface"]),
            )
            w.update(history_conflict=conflict, release_conflict=conflict)
    variants = defaultdict(lambda: defaultdict(list))
    for b, batch in enumerate(batches, 6):
        for r in batch:
            uid = r["id"]
            review = holds.pop(uid, [])
            r.update(batch=b, review_notes=review)
            for w in r["words"]:
                k = w["word"]
                decision = decisions.get((uid, k))
                if decision:
                    used.add((uid, k))
                t, group, reason = decide(w, decision)
                prior = history.get(k, {})
                if decision and k in REPAIRS:
                    w["repair"] = REPAIRS[k]
                w.update(
                    specific=bool(decision),
                    proposed=t,
                    group=group,
                    reason=reason,
                    history_conflict=bool(prior and latin(t) not in prior),
                    release_conflict=bool(prior and latin(t) not in prior),
                    changed=w["model"] is not None and w["model"] != t,
                )
                if group == "mixed":
                    review.append(
                        (
                            "mixed",
                            w["surface"]
                            + " needs an independent stem and suffix decision.",
                        )
                    )
                if "export_warning" in w["reasons"]:
                    review.append(
                        (
                            "export",
                            w["surface"] + " triggered a training exporter warning.",
                        )
                    )
                if not decision and (w["history_conflict"]):
                    review.append(
                        ("precedent", w["surface"] + " conflicts with prior usage.")
                    )
            s, t = assemble(r)
            r.update(
                proposed_source=s,
                proposed_target=t,
                changed=t != r["prediction"],
                disposition="repair"
                if s != r["source"]
                else "hold"
                if review
                else "draft",
            )
    check(
        not holds and not decisions.keys() - used, str((holds, decisions.keys() - used))
    )
    for r in allrows:
        for w in r["words"]:
            variants[w["word"]][latin(w["proposed"])].append(r["id"])
    multi = {k: dict(v) for k, v in sorted(variants.items()) if len(v) > 1}
    DEST.mkdir(mode=0o700, exist_ok=True)
    check(
        all(digest(p) == metadata["sha256"][p.name] for p in (LIVE, META)),
        "Export changed before reporting",
    )
    for b, batch in enumerate(
        [pilot[i : i + 100] for i in range(0, 500, 100)] + batches, 1
    ):
        write_jsonl(DEST / "batches" / f"{b:03}.jsonl", batch)
    write_json(DEST / "variants.json", multi)
    write_jsonl(DEST / "audit.jsonl", allrows)
    report(DEST, allrows, multi, metadata)
    print(Counter(r["disposition"] for r in rows), len(multi), metadata["counts"])
    print(Counter(w["group"] for r in rows for w in r["words"]))


if __name__ == "__main__":
    main()
