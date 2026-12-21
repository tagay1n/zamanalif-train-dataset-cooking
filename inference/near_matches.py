"""Flag candidate passages for review using the J08 screen adapted to short texts."""

from collections import defaultdict

from zamanalif_selector.short_text import close


def matches(release, rows):
    pairs = {r["id"]: (r["cyrillic"], r["zamanalif"]) for r in release}
    short = {r["id"] for r in rows}
    pairs.update({r["id"]: (r["source"], r["target"]) for r in rows})
    normalized = {}
    anchors = defaultdict(list)
    exact = defaultdict(list)
    mapping = str.maketrans("ЖжJj", "ҖҗCc")
    for uid, (source, target) in pairs.items():
        text = "".join(c for c in source.casefold() if c.isalnum())
        normalized[uid] = text
        length = len(text)
        # J08 used six edits for >=63 characters. Scale down for shorter
        # passages. With d edits, one of d+1 disjoint nine-grams survives.
        limit = min(6, length * 6 // 63)
        keys = [
            ("source", text),
            ("target", target),
            ("ж/җ", source.translate(mapping), target.translate(mapping)),
        ]
        if uid in short:
            seen = set()
            for key in keys:
                for other in exact[key]:
                    if other not in seen:
                        yield other, uid, key[0]
                        seen.add(other)
            for pos in range(length - 8):
                for other, offset in anchors.get(text[pos : pos + 9], ()):
                    if other in seen or abs(pos - offset) > limit:
                        continue
                    seen.add(other)
                    old = normalized[other]
                    if close(old, text, min(limit, len(old) * 6 // 63)):
                        yield other, uid, "near"
        for key in keys:
            exact[key].append(uid)
        if length >= 9:
            for i in range(limit + 1):
                offset = i * (length - 9) // max(1, limit)
                anchors[text[offset : offset + 9]].append((uid, offset))
