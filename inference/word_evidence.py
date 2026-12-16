"""Freeze the annotation snapshot and build independent spelling evidence."""

from collections import Counter, defaultdict
from contextlib import closing
from functools import lru_cache
import json
from pathlib import Path
import re
import sqlite3

from tatar_preannotator.corpus_index import CorpusResolver, fold, records
from tatar_preannotator.conversion import resolve_dsl
from tatar_preannotator.literal_projection import literal_source_view
from tatar_preannotator.training_export import (
    _apply_source_case,
    parse_policy_overrides,
)
from tatar_preannotator.word_export import conversion_branches, normalize_word
from zamanalif_selector.io import read_jsonl, write_jsonl
from zamanalif_selector.short import digest, stage
from zamanalif_selector.short_text import WORD

BASE = Path("data/short-v1")
CURATED = BASE / "phase3"
OUT = BASE / "phase4"
WORK = OUT / "working.sqlite"
SELECTED = CURATED / "selected.jsonl"
MANIFEST = Path("data/training.jsonl.manifest.json")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def readonly(path):
    return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)


def freeze():
    OUT.mkdir(exist_ok=True, mode=0o700)
    inputs = json.loads((CURATED / "report.json").read_text())
    check(digest(SELECTED) == inputs["sha256"]["selected.jsonl"], "Selection changed")
    metadata = OUT / "snapshot.json"
    if metadata.exists():
        info = json.loads(metadata.read_text())
        check(
            info["working_sha256"] == digest(WORK)
            and info["selected_sha256"] == digest(SELECTED),
            "Working copy or selection changed",
        )
        return info
    baseline = Path("data/zamanalif.sqlite")
    policy = json.loads(MANIFEST.read_text())["effective_policy"]
    effective, _ = parse_policy_overrides([f"{k}={v}" for k, v in policy.items()])
    check(effective == policy, "Release policy differs from registered policy")
    before = digest(baseline)
    stage(baseline, SELECTED, WORK)
    check(before == digest(baseline), "Baseline changed during staging")
    with closing(readonly(WORK)) as db:
        total = db.execute("select count(*) from samples").fetchone()[0]
        last = int(
            db.execute(
                "select max(id) from samples where id glob 'sent_[0-9]*'"
            ).fetchone()[0][5:]
        )
    info = dict(
        baseline_sha256=before,
        working_sha256=digest(WORK),
        baseline_count=total - 10000,
        selected_sha256=digest(SELECTED),
        policy=effective,
        first=last - 9999,
    )
    metadata.write_text(json.dumps(info, indent=2))
    return info


def historical(db, resolver, wanted):
    # Only use complete Cyrillic words. Attached punctuation and numeric labels
    # must not create spurious readings such as '1häm' for 'һәм'.
    evidence = defaultdict(dict)
    counts = Counter()
    for sid, text, raw in records(db):
        counts["sentences"] += 1
        tokens = json.loads(raw)
        seen = set()
        for index, (start, end, result) in enumerate(
            resolver.sentence(sid, text, tokens)
        ):
            word = result.normalized_word
            if wanted is not None and word not in wanted:
                continue
            token = tokens[index]
            m = WORD.search(token["text"])
            if not m or normalize_word(m[0]) != word or not result.text:
                counts["ignored"] += 1
                continue
            left = token["text"][: m.start()]
            right = token["text"][m.end() :]
            target = result.text
            if (
                any(c.isalnum() for c in left + right)
                or not target.startswith(left)
                or not target.endswith(right)
            ):
                counts["ignored"] += 1
                continue
            target = target[len(left) : len(target) - len(right)]
            if not target or not all(c.isalpha() or c in "'ʼ’‐‑-" for c in target):
                counts["ignored"] += 1
                continue
            latin = fold("zamanalif", target)
            entries = evidence[word]
            if latin not in entries:
                entries[latin] = dict(
                    occurrences=0,
                    sentences=0,
                    origins=Counter(),
                    sources=Counter(),
                    examples=[],
                )
            row = entries[latin]
            row["occurrences"] += 1
            row["origins"][result.origin] += 1
            row["sources"][result.source] += 1
            if (word, latin) not in seen:
                row["sentences"] += 1
                seen.add((word, latin))
                if len(row["examples"]) < 3:
                    row["examples"].append(
                        dict(
                            sample_id=sid,
                            index=index,
                            source=token["text"],
                            target=result.text,
                            excerpt=text[max(start - 65, 0) : end + 65],
                        )
                    )
        if counts["sentences"] % 5000 == 0:
            print("Evidence", dict(counts), flush=True)
    return evidence, counts


def expected(resolver, surface, projected):
    word = normalize_word(surface)
    b = conversion_branches(word)
    branches = {}
    for label in ("N", "RL"):
        dsl = b.suggestion(label)
        branches[label] = (
            _apply_source_case(surface, resolve_dsl(dsl, resolver.policy))
            if dsl
            else None
        )
    reviewed = resolver.words.get(word)
    resolution = resolver.resolutions.get(word)
    result = resolver.ordinary(surface, "U", False, projected)
    return dict(
        word=word,
        branches=branches,
        rule_state=b.state,
        reviewed_dsl=reviewed.zamanalif_dsl if reviewed else None,
        reviewed_origin=reviewed.origin if reviewed else None,
        resolution=resolution,
        expected=result.text,
        origin=result.origin,
        basis=result.source,
    )


def main():
    info = freeze()
    rows = list(read_jsonl(SELECTED))
    check(len(rows) == len({r["id"] for r in rows}) == 10000, "Selection IDs")
    wanted = {normalize_word(w) for r in rows for w in WORD.findall(r["sentence"])}
    with closing(readonly(WORK)) as db:
        resolver = CorpusResolver(WORK, db, info["policy"])
        evidence, counts = historical(db, resolver, wanted)
        write_jsonl(
            OUT / "evidence.jsonl",
            (dict(word=w, readings=evidence[w]) for w in sorted(wanted)),
        )
        rules = lru_cache(None)(lambda s, t: expected(resolver, s, t))

        def sources():
            for n, row in enumerate(rows, info["first"]):
                sid = f"sent_{n:06}"
                src = row["sentence"]
                found = db.execute(
                    "select text,source_id,status from samples join preannotation_state on sample_id=id where id=?",
                    (sid,),
                ).fetchone()
                check(found == (src, row["source_id"], "pending"), sid)
                view = literal_source_view(src)
                tokens = []
                for idx, m in enumerate(WORD.finditer(src)):
                    start, end = m.span()
                    token = rules(m[0], view[start:end])
                    linked = bool(
                        re.search(r"\w»$", src[:start]) or re.match(r"»\w", src[end:])
                    )
                    tokens.append(
                        dict(
                            token,
                            index=idx,
                            start=start,
                            end=end,
                            surface=m[0],
                            quote_boundary=linked,
                        )
                    )
                check(len(tokens) == row["word_count"], sid)
                yield dict(id=row["id"], sample_id=sid, source=src, tokens=tokens)

        write_jsonl(OUT / "independent.jsonl", sources())
    print(dict(counts), len(wanted))
    (OUT / "evidence_manifest.json").write_text(
        json.dumps(
            dict(
                counts=counts,
                forms=len(wanted),
                sha256={
                    name: digest(OUT / name)
                    for name in ("snapshot.json", "evidence.jsonl", "independent.jsonl")
                },
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
