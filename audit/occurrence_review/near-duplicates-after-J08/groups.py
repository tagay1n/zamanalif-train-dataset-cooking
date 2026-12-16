"""Assign one review group to each remaining pair. Include the exact match in a separate group."""
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from difflib import SequenceMatcher
from snapshot import OUT, inventory, inputs, write, tsv
from scan import norm, digits

GROUPS = {
    "D0": "Exact pair",
    "D1": "Same Latin text",
    "D2": "Whitespace only",
    "D3": "Punctuation, layout or case",
    "D4": "ж / җ and j / c",
    "D5": "One source edit",
    "D6": "Two to six source edits",
    "D7": "Different digit runs",
}


def category(r):
    m = r["matches"]
    if r["after_exact_dedup"] == "0":
        return "D0"
    if int(r["digit_runs_differ"]):
        return "D7"
    if "Latin" in m:
        return "D1"
    if "spacing" in m:
        return "D2"
    if "normalized both" in m:
        return "D3"
    if "ж/җ" in m:
        return "D4"
    return "D5" if r["source_distance"] == "1" else "D6"


def dp(a, b):
    # Independent banded DP check for all reported distances.
    prev = {j:j for j in range(7)}
    for i, x in enumerate(a, 1):
        curr = {0:i}
        for j in range(max(1, i-6),min(len(b), i+6)+1):
            curr[j] = min(prev.get(j,7)+1,curr.get(j-1,7)+1,prev.get(j-1,7)+(x!=b[j-1]))
        prev = curr
    return prev[len(b)]


def tokenize(s):
    return re.findall(r"[^\W_]+",s.replace("\xad",""))


def spans(a,b):
    return [(i,j,k,l) for op,i,j,k,l in SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if op!="equal"]


def excerpts(a,b):
    def show(s, i, j):
        fragment = s[i:j].replace(" ","·").replace("\n","↵").replace("\xad","[SHY]")
        return s[max(0,i-18):i]+"⟦"+(fragment or "∅")+"⟧"+s[j:j+18]
    changes=spans(a,b)
    return (" … ".join(show(a,i,j) for i,j,_,_ in changes),
            " … ".join(show(b,k,l) for _,_,k,l in changes))


def components(pairs):
    links = defaultdict(set)
    for a,b in pairs:
        links[a].add(b)
        links[b].add(a)
    out = {}
    seen = set()
    for a in sorted(links):
        if a in seen:
            continue
        queue = [a]
        nodes = set()
        while queue:
            b = queue.pop()
            if b not in nodes:
                nodes.add(b)
                queue.extend(links[b]-nodes)
        seen.update(nodes)
        out[a] = sorted(nodes)
    return out


def run():
    verify = json.loads((OUT/"verification.json").read_text())
    assert verify["sha256"] == inputs()
    row, base, current, edits = inventory()
    with (OUT/"candidates.tsv").open() as f:
        candidates = list(csv.DictReader(f, delimiter="\t"))
    groups, matches, distances = Counter(), Counter(), Counter()
    pairs, normalized, review, displayed = [], [], [], []
    conflicts, aligned, digit_equal_after_fold = [], 0, []
    for r in sorted(candidates,key=category):
        a,b = r["id_a"],r["id_b"]
        s,z = current[a]
        t,y = current[b]
        group = category(r)
        groups[group] += 1
        assert dp(norm(s),norm(t)) == int(r["source_distance"])
        assert (norm(s)==norm(t)) == ("normalized source" in r["matches"])
        assert (z==y) == ("Latin" in r["matches"])
        assert (digits(s)!=digits(t)) == bool(int(r["digit_runs_differ"]))
        if group=="D0":
            assert (s,z)==(t,y)
            continue
        pairs.append((a,b))
        distances[r["source_distance"]] += 1
        matches.update(r["matches"].split(", "))
        if norm(s)==norm(t):
            assert norm(z)==norm(y)
            normalized.append((a,b))
            if digits(s)!=digits(t):
                digit_equal_after_fold.append([row[a],row[b]])
        u,v,w,x=map(tokenize,(s,z,t,y))
        assert len(u)==len(v) and len(w)==len(x)
        for i,j,size in SequenceMatcher(None,u,w,autojunk=False).get_matching_blocks():
            for offset in range(size):
                ii,jj=i+offset,j+offset
                if not any(ch.isalpha() for ch in u[ii]):
                    continue
                aligned+=1
                if v[ii]!=x[jj]:
                    conflicts.append([a,b,ii+1,jj+1,u[ii],v[ii],x[jj]])
        review.append([group,row[a],a,row[b],b,r["source_distance"],r["matches"],
                       *excerpts(s,t),*excerpts(z,y),r["source_differences"],r["target_differences"]])
        displayed.append([group,row[a],a,row[b],b,r["source_distance"],s,t,z,y,spans(s,t),spans(z,y)])
    connected = components(pairs)
    normalized_groups = components(normalized)
    group_of = {sid: root for root, ids in connected.items() for sid in ids}
    totals = Counter(group_of[a] for a,b in pairs)
    tsv("components.tsv","first_id size candidate_pairs all_connected earlier_export_rows ids",
        ([root,len(ids),totals[root],int(totals[root]==len(ids)*(len(ids)-1)//2),
          " ".join(str(row[i]) for i in ids)," ".join(ids)] for root,ids in connected.items()))
    tsv("review.tsv","group row_a id_a row_b id_b distance matches source_a source_b target_a target_b source_edits target_edits",review)
    tsv("aligned-conflicts.tsv","id_a id_b segment_a segment_b source target_a target_b",conflicts)
    scan = json.loads((OUT/"scan.json").read_text())
    write("summary.json",dict(utc=datetime.now(timezone.utc).isoformat(),before_exact_dedup=len(candidates),
          projected_pairs=len(pairs),sqlite_eligible=verify["counts"]["eligible_before_exact_deduplication"],
          projected_training_rows=verify["unique_pairs"],all_ids=len(group_of),groups=groups,
          matches=matches,distances=dict(sorted(distances.items())),components=len(connected),
          size_distribution=dict(sorted(Counter(map(len,connected.values())).items())),
          normalized_groups=len(normalized_groups),normalized_ids=sum(map(len,normalized_groups.values())),
          normalized_digit_exception=digit_equal_after_fold,aligned_letter_segments=aligned,
          conflicting_segments=len(conflicts),scan=scan))
    return displayed


if __name__=="__main__":
    run()
