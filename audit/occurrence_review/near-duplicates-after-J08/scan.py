"""Compare both snapshots using the same exhaustive cutoff as after batch 30."""
import csv
import json
import re
from collections import defaultdict, Counter
from itertools import combinations
from difflib import SequenceMatcher
from snapshot import OUT, PREV, inputs, inventory, tsv, write


def norm(s):
    return "".join(ch for ch in s.casefold() if ch.isalnum())


def distance(a, b, cutoff=6):
    """Furthest x-coordinate at each edit count and diagonal x-y."""
    m, n = len(a), len(b)
    if abs(m-n) > cutoff:
        return cutoff+1
    prev = {1: 0}
    for d in range(cutoff+1):
        curr = {}
        for k in range(-d, d+1):
            if abs(m-n-k) > cutoff-d:
                continue
            x = max(prev.get(k-1, -3)+1, prev.get(k, -3)+1, prev.get(k+1, -3))
            if x < 0:
                continue
            y = x-k
            while x < m and y < n and a[x] == b[y]:
                x += 1
                y += 1
            if x >= m and y >= n:
                return d
            curr[k] = x
        prev = curr
    return cutoff+1


def anchors(strings):
    index = defaultdict(list)
    checked = 0
    close = {}
    for i, s in enumerate(strings):
        length = len(s)
        assert length >= 63
        possible = set()
        for j in range(length-8):
            for size, pos, ix in index.get(s[j:j+9], ()):
                if abs(size-length) <= 6 and abs(pos-j) <= 6:
                    possible.add(ix)
        checked += len(possible)
        for ix in possible:
            d = distance(strings[ix], s)
            if d <= 6:
                close[ix, i] = d
        for anchor in range(7):
            j = anchor*(length-9)//6
            index[s[j:j+9]].append((length, j, i))
    print("Filtered", len(strings), checked, len(close), flush=True)
    return checked, close


def test_distance():
    import random
    rnd = random.Random(2608)
    def ref(a, b):
        line = list(range(len(b)+1))
        for i, x in enumerate(a, 1):
            prev, line = line, [i]
            for j, y in enumerate(b, 1):
                line.append(min(line[-1]+1, prev[j]+1, prev[j-1]+(x!=y)))
        return line[-1]
    for i in range(4000):
        a = "".join(rnd.choices("абвөҗ", k=rnd.randrange(41)))
        b = a if i%2 else "".join(rnd.choices("абвөҗ", k=rnd.randrange(41)))
        for _ in range(rnd.randrange(11)):
            j = rnd.randrange(len(b)+1)
            b = b[:j]+rnd.choice(["","ү","җ","л"])+b[j+rnd.randrange(2):]
        assert distance(a, b) == min(7, ref(a, b)), (a,b)


def narrow(pairs):
    groups = defaultdict(list)
    def matched(key):
        groups.clear()
        for sid, (s,z) in pairs.items():
            groups[key(s,z)].append(sid)
        return {p for ids in groups.values() for p in combinations(ids,2)}
    remove = lambda s: "".join(s.split())
    cj = str.maketrans("ЖжJj", "ҖҗCc")
    return {
        "exact source": matched(lambda s,z: s),
        "Latin": matched(lambda s,z: z),
        "spacing": matched(lambda s,z: (remove(s), remove(z))),
        "ж/җ": matched(lambda s,z: (s.translate(cj),z.translate(cj))),
        "normalized source": matched(lambda s,z: norm(s)),
        "normalized both": matched(lambda s,z: (norm(s),norm(z))),
    }


def scan(pairs):
    keys = list(pairs)
    normalized = [norm(s) for s,z in pairs.values()]
    checked, close = anchors(normalized)
    labels = narrow(pairs)
    byid = {(keys[i],keys[j]):d for (i,j),d in close.items()}
    for key in set.union(*labels.values()) - byid.keys():
        byid[key] = ">6"
    return checked, {p:(d,", ".join(k for k in labels if p in labels[k]) or "similar")
                     for p,d in sorted(byid.items())}


def difference(a, b):
    return " | ".join(f"{a[i:j]!r}→{b[k:l]!r}" for op,i,j,k,l
                      in SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!="equal")


def digits(s):
    return re.findall(r"\d+", s)


def run():
    test_distance()
    start = inputs()
    row, base, current, edits = inventory()
    with (PREV / "candidates.tsv").open() as f:
        old = {(r["id_a"],r["id_b"]):(int(r["source_distance"]),r["matches"]) for r in csv.DictReader(f, delimiter="\t")}
    n1, check = scan(base)
    assert old == check, (list(old.items()-check.items())[:5],list(check.items()-old.items())[:5])
    n2, fresh = scan(current)
    projected = {}
    repeats = {}
    first = {}
    for sid, pair in current.items():
        if pair in first:
            repeats[sid] = first[pair]
        else:
            first[pair] = sid
            projected[sid] = len(projected)+1
    assert repeats == {"sent_016893":"sent_007074"}
    print("Reproduced prior screen", n1, "new", n2, "added", fresh.keys()-old.keys(),
          "lost",old.keys()-fresh.keys(), "changed", [p for p in old if p in fresh and old[p]!=fresh[p]],flush=True)
    rows, touched = [], []
    for p in sorted(old.keys() | fresh.keys()):
        a,b = p
        d, match = fresh.get(p, ("",""))
        s,z = current[a]
        t,y = current[b]
        od, om = old.get(p, ("",""))
        stage = "same" if old.get(p)==fresh.get(p) else "new" if p not in old else "lost" if p not in fresh else "changed"
        eligible = p in fresh and a in projected and b in projected
        delta = [row[a],a,row[b],b,stage,od,om,d,match,int(eligible)]
        if stage != "same" or a in edits or b in edits:
            touched.append(delta+[difference(base[a][0],base[b][0]),difference(s,t),
                                  difference(base[a][1],base[b][1]),difference(z,y)])
        if p in fresh:
            rows.append([row[a],a,row[b],b,stage,d,match,difference(s,t),difference(z,y),
                         int(digits(s)!=digits(t)),projected.get(a,""),projected.get(b,""),int(eligible)])
    assert inputs()==start
    tsv("candidates.tsv", "row_a id_a row_b id_b baseline_comparison source_distance matches source_differences target_differences digit_runs_differ projected_row_a projected_row_b after_exact_dedup",rows)
    tsv("changes.tsv", "row_a id_a row_b id_b comparison old_distance old_matches new_distance new_matches after_exact_dedup old_source_diff source_diff old_target_diff target_diff",touched)
    write("scan.json",dict(reproduced=len(check),filtered_before=n1,filtered_after=n2,random_reference_tests=4000,
                           overlap_with_edits=len(touched),changes=dict(Counter(r[4] for r in touched))))
    print("Saved", len(rows), len(touched), flush=True)


if __name__ == "__main__":
    run()
