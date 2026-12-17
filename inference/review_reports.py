"""Discussion files for all 100 batches. No writes to either annotation database."""

import csv
from collections import Counter, defaultdict
from pathlib import Path
from .word_evidence import check, digest
from zamanalif_selector.io import write_json

GROUPS = {
    "01-source": "Source wording and OCR",
    "02-context": "Meaning, boundaries and language",
    "03-names": "Names and places",
    "04-symbols": "Symbols, letters and abbreviations",
    "05-endings": "Loan stems and suffixes",
    "06-spelling": "Vowels, consonants and apostrophes",
    "07-export": "Exporter checks",
    "08-generation": "Generation and alignment",
}
TAGS = {
    "source": "01-source",
    "names": "03-names",
    "context": "02-context",
    "symbols": "04-symbols",
    "mixed": "06-spelling",
    "export": "07-export",
    "precedent": "06-spelling",
}
PILOT_GROUPS = {
    9976: "names",
    6656: "names",
    1587: "mixed",
    2679: "context",
    3467: "names",
    8226: "names",
    9800: "symbols",
    7938: "source",
    7982: "source",
    4528: "source",
    9593: "source",
    7554: "source",
    8207: "export",
    4778: "export",
}


def categorise(row, multi):
    notes = row.get("review_notes", [])
    if row["disposition"] == "repair" or "original_source" in row:
        return "01-source"
    if row["disposition"] == "hold":
        if row["batch"] <= 5:
            return TAGS[PILOT_GROUPS[int(row["id"][6:])]]
        for k in (
            "source",
            "symbols",
            "names",
            "context",
            "mixed",
            "export",
            "precedent",
        ):
            if any(g == k for g, _ in notes):
                return TAGS[k]
        raise ValueError(row["id"])
    if row["model_flags"]:
        return "08-generation"
    if not row["changed"]:
        return ""
    changes = [w for w in row["words"] if w["changed"]]
    if any(w.get("group") == "symbols" for w in changes):
        return "04-symbols"
    if any(
        w["word"] in multi
        or w["word"]
        in (
            "диван",
            "диванга",
            "вожатые",
            "мастерское",
            "наган",
            "акты",
            "согын",
            "наклонение",
            "вкладка",
            "маркерлау",
        )
        for w in changes
    ):
        return "02-context"
    if any(
        w["word"].endswith(
            ("ка", "га", "нан", "тан", "та", "ның", "лары", "лык", "дан")
        )
        for w in changes
    ):
        return "05-endings"
    if any(
        w.get("group") == "names" or (w["surface"][0].isupper() and w["index"] > 0)
        for w in changes
    ):
        return "03-names"
    return "06-spelling"


def summary(rows):
    words = [w for r in rows for w in r["words"]]
    return dict(
        sentences=len(rows),
        words=len(words),
        **{
            s: sum(r["disposition"] == s for r in rows)
            for s in ("draft", "hold", "repair")
        },
        changed_sentences=sum(r["changed"] for r in rows),
        changed_drafts=sum(r["changed"] and r["disposition"] == "draft" for r in rows),
        changed_aligned_words=sum(w["changed"] for w in words),
        changes_despite_agreement=sum(
            w["changed"] and w["model"] == w["expected"] for w in words
        ),
        unaligned_words=sum(w["model"] is None for w in words),
        model_flags=sum(bool(r["model_flags"]) for r in rows),
        controls=sum(not r["review"] for r in rows),
        control_changes=sum(not r["review"] and r["changed"] for r in rows),
    )


def notes(r):
    return " ".join(
        [r.get("note") or ""] + [t for _, t in r.get("review_notes", [])]
    ).strip()


def describe(w):
    prior = (
        ", ".join(f"{k} ({v})" for k, v in w["history"].items())
        or "no exact prior example"
    )
    samples = ", ".join(s for v in w["previous_examples"].values() for s in v[:1])
    return f"{w['surface']} · {w['model'] or '[unaligned]'} → {w['proposed']} · {w['reason'] or w['basis']} Prior readings by sentence count · {prior} {samples}".strip()


def relevant(r):
    return [
        w
        for w in r["words"]
        if w["changed"]
        or w["model"] is None
        or "export_warning" in w["reasons"]
        or w["history_conflict"]
        or (
            r["disposition"] != "draft"
            and (w["status"] == "review" or w.get("specific"))
        )
    ]


def report(out, rows, multi, aligned):
    groups = defaultdict(list)
    dest = out / "groups"
    dest.mkdir(exist_ok=True)
    with (
        Path(__file__)
        .with_name("review")
        .joinpath("variants.psv")
        .open(encoding="utf8") as f
    ):
        why = {r["word"]: r["distinction"] for r in csv.DictReader(f, delimiter="|")}
    check(set(multi) == set(why), "Unreviewed variant group")
    rows = sorted(rows, key=lambda r: (r["batch"], r["id"]))
    missing = [(r, w) for r in rows for w in r["words"] if not w["history"]]
    with (out / "no-exact-precedent.csv").open(
        "w", encoding="utf-8-sig", newline=""
    ) as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "id",
                "batch",
                "state",
                "index",
                "surface",
                "reading",
                "source",
                "decision",
                "evidence",
            ]
        )
        for r, w in sorted(missing, key=lambda pair: (pair[1]["word"], pair[0]["id"])):
            writer.writerow(
                [
                    r["id"],
                    r["batch"],
                    r["disposition"],
                    w["index"],
                    w["surface"],
                    w["proposed"],
                    r["source"],
                    w.get("group", "pilot"),
                    w["reason"] or w["basis"],
                ]
            )
    with (out / "review.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "batch",
                "id",
                "sample_id",
                "group",
                "state",
                "phase4_flag",
                "changed",
                "source",
                "original_source",
                "proposed_source",
                "model_cleaned",
                "proposed_target",
                "issues",
                "notes",
                "evidence",
            ]
        )
        for r in rows:
            g = categorise(r, multi)
            if g:
                groups[g].append(r)
            writer.writerow(
                [
                    r["batch"],
                    r["id"],
                    r["sample_id"],
                    g,
                    r["disposition"],
                    r["review"],
                    r["changed"],
                    r["source"],
                    r.get("original_source", r["source"]),
                    r["proposed_source"],
                    r["prediction"],
                    r["proposed_target"],
                    ", ".join(r["model_flags"]),
                    notes(r),
                    " | ".join(map(describe, relevant(r))),
                ]
            )
    with (out / "discussion.md").open("w", encoding="utf8") as f:
        print("# Review of all 10,000 candidates\n", file=f)
        print(
            "Eight source corrections applied. Start with held rows. Each sentence listed here has one primary group. [All 10,000 rows](review.csv) include unchanged controls. No training pairs have been approved.\n",
            file=f,
        )
        print(
            f"Evidence comes from {aligned['counts']['sentences']:,} exported pairs in `data/training.jsonl` (SHA-256 prefix `{aligned['sha256']['training.jsonl'][:12]}`). [The list of words without an exact precedent](no-exact-precedent.csv) covers {len(missing):,} occurrences. A matching example can still have a different meaning.\n",
            file=f,
        )
        print(
            "| Group | Proposed source edits | Held | Other drafts for discussion |\n|---|---:|---:|---:|",
            file=f,
        )
        for g, title in GROUPS.items():
            items = sorted(
                groups[g],
                key=lambda r: (
                    ["repair", "hold", "draft"].index(r["disposition"]),
                    r["batch"],
                    r["id"],
                ),
            )
            c = Counter(r["disposition"] for r in items)
            print(
                f"| [{title}](groups/{g}.md) | {c['repair']} | {c['hold']} | {c['draft']} |",
                file=f,
            )
            with (dest / (g + ".md")).open("w", encoding="utf8") as page:
                print(f"# {title}\n\n[All groups](../discussion.md)\n", file=page)
                for r in items:
                    print(
                        f"## {r['id']} · batch {r['batch']:03} · {r['disposition']}\n\n{r['source']}\n",
                        file=page,
                    )
                    if r["proposed_source"] != r["source"]:
                        print(
                            "**Proposed source**  " + r["proposed_source"] + "\n",
                            file=page,
                        )
                    print(
                        "**Proposed reading**  " + r["proposed_target"] + "\n",
                        file=page,
                    )
                    if notes(r):
                        print(notes(r) + "\n", file=page)
                    if r["model_flags"]:
                        print(
                            "Generation flags · " + ", ".join(r["model_flags"]) + "\n",
                            file=page,
                        )
                    for w in relevant(r):
                        print("- " + describe(w), file=page)
                    print(file=page)
        print(
            "\n## Same spelling in different contexts\n\nThese are proposed distinctions. The held cases still need a decision. See `variants.json` for all matching IDs.\n",
            file=f,
        )
        for k, v in multi.items():
            print(f"### {k}\n\n{why[k]}\n", file=f)
            for spelling, ids in v.items():
                sample = next(r for r in rows if r["id"] == ids[0])
                print(
                    f"- **{spelling}** · {len(ids)} {'occurrence' if len(ids) == 1 else 'occurrences'} · {sample['id']} · {sample['source']}",
                    file=f,
                )
            print(file=f)
    results = dict(
        pilot=summary(rows[:500]),
        phase6=summary(rows[500:]),
        combined=summary(rows),
        release=aligned,
        without_exact_precedent=dict(
            occurrences=len(missing), forms=len({w["word"] for r, w in missing})
        ),
        groups={g: summary(rs) for g, rs in groups.items()},
        methods=Counter(w["group"] for r in rows[500:] for w in r["words"]),
        batches={str(i): summary(rows[(i - 1) * 100 : i * 100]) for i in range(1, 101)},
        digests={
            str(p.relative_to(out)): digest(p)
            for p in [
                out / "audit.jsonl",
                out / "discussion.md",
                out / "review.csv",
                out / "no-exact-precedent.csv",
                out / "latest.json",
                out / "latest-evidence.jsonl",
                out / "variants.json",
                *sorted(dest.glob("*.md")),
                *sorted((out / "batches").glob("*.jsonl")),
            ]
        },
    )
    write_json(out / "report.json", results)
    print(results["combined"])
