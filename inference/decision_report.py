"""Summarize the adjudicated extension without changing the historical review."""

from collections import Counter, defaultdict
import csv
from pathlib import Path
from .adjudicate import AUDIT
from .word_evidence import check
from .latest_evidence import aligned_words
from tatar_preannotator.corpus_index import fold
from tatar_preannotator.short_reviewed_spellings import SHORT_SPELLINGS


def summarize(folder, rows):
    with (AUDIT.parent / "review.csv").open(encoding="utf-8-sig") as file:
        old = {r["id"]: r for r in csv.DictReader(file)}
    check(len(old) == len(rows) == 10000, "Phase 6 review coverage")
    groups = defaultdict(Counter)
    variants = defaultdict(lambda: defaultdict(list))
    scoped = defaultdict(list)
    for (sid, j, s), targets in SHORT_SPELLINGS.items():
        scoped[sid].append((j, s, next(iter(targets))))
    with (folder / "review.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            "sample_id original_id final_id split group decision original_source original_model source target context_decisions spelling_decisions".split()
        )
        for r in rows:
            prior = old[r["original_id"]]
            g = prior["group"] or "Other sentences"
            group = groups[g]
            group["total"] += 1
            changed = r["id"] != r["original_id"]
            group["replaced"] += int(changed)
            group["corrected"] += int(r["source"] != r["original_source"])
            for _, s, t in aligned_words(r["source"], r["target"]):
                variants[s.lower()][fold("zamanalif", t)].append(r["id"])
            rules = scoped.get(r["sample_id"], [])
            for j, s, t in rules:
                check(r["tokens"][j]["text"] == s and t in r["target"], r["id"])
            writer.writerow(
                [
                    r["sample_id"],
                    r["original_id"],
                    r["id"],
                    r["split"],
                    g,
                    r["resolution"],
                    prior["original_source"],
                    prior["model_cleaned"],
                    r["source"],
                    r["target"],
                    " | ".join(
                        d["surface"] + " → " + d["reading"] for d in r["decisions"]
                    ),
                    " | ".join(s + " → " + t for _, s, t in rules),
                ]
            )
    with (
        Path(__file__)
        .with_name("review")
        .joinpath("variants.psv")
        .open(encoding="utf-8") as file
    ):
        why = {r["word"]: r["distinction"] for r in csv.DictReader(file, delimiter="|")}
    why.update(
        казак="Cossack officer or the people in Казак халкын.",
        кудашев="Prince Kudaşev and İlyas Qudaşev are different people.",
    )
    with (folder / "summary.md").open("w", encoding="utf-8") as page:
        print("# Short extension\n", file=page)
        print(
            "Use [train.jsonl](train.jsonl) for 8,000 additions and reserve [evaluation.jsonl](evaluation.jsonl) for 2,000 held-out examples. Each selection bucket contributes 20% to evaluation. Evaluation documents have no IDs in common with the original database or the new training split. Model suggestions were available during review, which limits its use as a blind benchmark.\n",
            file=page,
        )
        print(
            "The [review table](review.csv) connects the original model input and prediction with each final pair. Original model predictions for replaced or edited sources refer to the earlier text. The [decision log](decisions.jsonl) includes document offsets and token decisions. Offsets refer to the original Monocorpus text.\n",
            file=page,
        )
        print(
            "| Phase 6 group | Total | Replaced | Source corrected and kept |\n|---|---:|---:|---:|",
            file=page,
        )
        for g, c in sorted(groups.items()):
            print(
                f"| {g} | {c['total']} | {c['replaced']} | {c['corrected']} |",
                file=page,
            )
        print("\n## Context-dependent readings\n", file=page)
        for word, readings in sorted(variants.items()):
            if len(readings) > 1:
                examples = ", ".join(
                    f"{k} ({v[0]})" for k, v in sorted(readings.items())
                )
                print(f"- **{word}** · {examples} · {why[word]}", file=page)
