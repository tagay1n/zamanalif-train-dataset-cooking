"""Audit duplicate and split-leakage candidates across the complete release."""

from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path

from tatar_preannotator.corpus_index import fold
from zamanalif_selector.short_text import words
from .near_matches import matches
from .word_evidence import check, digest, read_jsonl


def similar_sources(rows):
    """Match the selector's 0.85 Jaccard cutoff on sets of word trigrams."""
    postings = defaultdict(list)
    prior = {}
    for r in rows:
        ws = words(r["cyrillic"])
        if len(ws) < 7:
            continue
        grams = set(zip(ws, ws[1:], ws[2:]))
        # A match must share at least ceil(.85 * n) of these n grams, so
        # at most floor(.15 * n) can be absent, even for nested texts.
        prefix = sorted(grams, key=lambda g: len(postings.get(g, ())))[
            : len(grams) * 15 // 100 + 1
        ]
        for other in {uid for g in prefix for uid in postings.get(g, ())}:
            old = prior[other]
            if 100 * len(grams & old) >= 85 * len(grams | old):
                yield other, r["id"]
        for g in grams:
            postings[g].append(r["id"])
        prior[r["id"]] = grams


def audit(file, folder):
    rows = list(read_jsonl(file))
    check(len(rows) == 45000, "size")
    for field in ("id", "cyrillic", "zamanalif"):
        check(len({r[field] for r in rows}) == len(rows), f"Duplicate {field}")
    pairs = defaultdict(set)
    for field in ("cyrillic", "zamanalif"):
        forms = defaultdict(list)
        for row in rows:
            text = fold(field, row[field])
            forms["".join(c for c in text if c.isalnum())].append(row["id"])
        for group in forms.values():
            for pair in combinations(group, 2):
                pairs[pair].add("normalized_" + field)
    for pair in similar_sources(rows):
        pairs[pair].add("word_trigrams")
    for a, b, kind in matches(
        [],
        [dict(id=r["id"], source=r["cyrillic"], target=r["zamanalif"]) for r in rows],
    ):
        if kind != "source":
            pairs[a, b].add(kind)
    new = {r["id"] for r in rows[38841:]}
    stats = dict(
        sha256=digest(file),
        rows=len(rows),
        exact_duplicates=0,
        related_pairs=len(pairs),
        involving_complement=sum(bool(set(pair) & new) for pair in pairs),
        reasons=Counter(k for reasons in pairs.values() for k in reasons),
    )
    folder.mkdir(exist_ok=True, parents=True)
    with (folder / "overlap.tsv").open("w") as f:
        print("first", "second", "checks", sep="\t", file=f)
        for (a, b), reasons in sorted(pairs.items()):
            print(a, b, ",".join(sorted(reasons)), sep="\t", file=f)
    (folder / "overlap.json").write_text(
        json.dumps(stats, indent=2, ensure_ascii=False) + "\n"
    )
    print(stats)
    return stats


if __name__ == "__main__":
    audit(Path("data/training.jsonl"), Path("data/complement-45k/final"))
