"""Index the actual current export without projecting a stale dictionary onto it."""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from .word_evidence import OUT, WORD, digest, check, read_jsonl, write_jsonl, fold
from .word_verify import TARGET, write_json

LIVE = Path("data/training.jsonl")
META = LIVE.with_suffix(".jsonl.manifest.json")
DEST = OUT.parent / "phase6"


def aligned_words(source, target):
    # Bound a failure to one whitespace token. A Latin literal in another
    # token cannot shift all later evidence. Reject any changed whitespace.
    xs = re.split(r"(\s+)", source)
    ys = re.split(r"(\s+)", target)
    if xs[1::2] != ys[1::2]:
        return
    offset = 0
    for a, b in zip(xs, ys, strict=True):
        if a == b and a in ("ь", "ъ"):
            yield offset, a, b
        elif WORD.search(a) and WORD.sub("§", a) == TARGET.sub("§", b):
            for m, t in zip(WORD.finditer(a), TARGET.findall(b), strict=True):
                if (
                    t.strip("ʼ’'")
                    and not t.startswith(("'", "’"))
                    and not t.endswith(("'", "’"))
                ):
                    yield offset + m.start(), m[0], t
        offset += len(a)


def build(keys):
    checksums = {p.name: digest(p) for p in (LIVE, META)}
    info = json.loads(META.read_text())
    check(
        info["effective_policy"]
        == json.loads((OUT / "snapshot.json").read_text())["policy"],
        "Changed policy",
    )
    counts = Counter()
    byword = defaultdict(dict)
    for r in read_jsonl(LIVE):
        seen = set()
        counts["sentences"] += 1
        src = r["cyrillic"]
        counts["source_words"] += len(WORD.findall(src))
        for pos, s, t in aligned_words(src, r["zamanalif"]):
            counts["aligned_words"] += 1
            k = s.lower()
            if k not in keys:
                continue
            val = fold("zamanalif", t)
            v = byword[k].setdefault(val, dict(occurrences=0, sentences=0, examples=[]))
            v["occurrences"] += 1
            if (k, val) not in seen:
                v["sentences"] += 1
                seen.add((k, val))
                if len(v["examples"]) < 3:
                    v["examples"].append(
                        dict(
                            sample_id=r["id"],
                            surface=s,
                            target=t,
                            excerpt=src[max(0, pos - 48) : pos + len(s) + 48],
                        )
                    )
        if seen:
            counts["contributing_sentences"] += 1
    check(
        counts["sentences"] == info["counts"]["exported_sentences"],
        "Release manifest count mismatch",
    )
    check(
        all(digest(p) == checksums[p.name] for p in (LIVE, META)),
        "Export changed during indexing",
    )
    write_jsonl(
        DEST / "latest-evidence.jsonl",
        (dict(word=k, readings=v) for k, v in sorted(byword.items())),
    )
    summary = dict(sha256=checksums, counts=counts, policy=info["effective_policy"])
    write_json(DEST / "latest.json", summary)
    return byword, summary
