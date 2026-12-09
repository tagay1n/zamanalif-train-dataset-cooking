"""Audit each component of a released hyphenated expression. All corpus access is read-only."""
import csv
import gzip
import hashlib
import json
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "full_scan"))
from common import fixture, lower, segments
from lexical import SUFFIX
from tatar_preannotator.word_export import convert_for_annotation

DASH = r"[-‐‑‒–—―−]+"
PART = r"[^\W_]+(?:['’ʻ][^\W_]+)*"
parts = re.compile(PART)
joins = re.compile(PART + "(?:" + DASH + PART + ")+")
cyr = re.compile(r"[А-Яа-яЁёӘәӨөҮүҖҗҢңҺһ]")
release = ROOT / "data/training.jsonl"
card = ROOT / "DATASET_CARD.md"


def write_table(name, columns, rows):
    path = HERE / name
    tmp = path.with_suffix(".tmp")
    with (gzip.open(tmp, "wt", encoding="utf-8", newline="") if name.endswith(".gz")
          else tmp.open("w", encoding="utf-8", newline="")) as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)
    tmp.replace(path)


def packed(values):
    return json.dumps(values, ensure_ascii=False, separators=(",", ":"))


def scan():
    standalone = defaultdict(Counter)
    samples = {}
    compound = defaultdict(Counter)
    locations = []
    counts = Counter()
    release_hash = hashlib.sha256()
    for line in release.open("rb"):
        release_hash.update(line)
        obj = json.loads(line)
        sid = obj["id"]
        raw = obj["cyrillic"]
        src = raw.replace("\xad", "")
        raw_target = obj["zamanalif"]
        dst = raw_target.replace("\xad", "")
        target_offsets = [i for i, c in enumerate(raw_target) if c != "\xad"] if dst != raw_target else range(len(dst))
        offsets = [i for i, c in enumerate(raw) if c != "\xad"] if src != raw else range(len(src))
        counts["sentences"] += 1
        counts["source_soft_hyphens"] += raw.count("\xad")
        hs, ht = list(joins.finditer(src)), list(joins.finditer(dst))
        assert len(hs) == len(ht), sid
        used = set()
        for a, b in zip(hs, ht):
            assert re.findall(DASH, a[0]) == re.findall(DASH, b[0]), sid
            ms, mt = list(parts.finditer(a[0])), list(parts.finditer(b[0]))
            assert len(ms) == len(mt)
            counts["joined_expressions"] += 1
            context = raw[max(0, offsets[a.start()]-38):offsets[a.end()-1]+39].replace("\n", " ").replace("\t", " ")
            raw_word = raw[offsets[a.start()]:offsets[a.end()-1]+1]
            for j, (x, y) in enumerate(zip(ms, mt), 1):
                pos = a.start()+x.start()
                used.add(pos)
                compound[x[0].lower()][lower(y[0])] += 1
                locations.append((sid, offsets[pos], target_offsets[b.start()+y.start()], raw_word, b[0], j, x[0], y[0], context))
        ss, ts = list(parts.finditer(src)), list(parts.finditer(dst))
        # Only use a sentence for standalone evidence when the nonword gaps align.
        if len(ss) != len(ts) or parts.split(src) != parts.split(dst):
            counts["sentences_omitted_as_standalone_donors"] += 1
            continue
        for a, b in zip(ss, ts):
            if a.start() in used:
                continue
            key, t = a[0].lower(), lower(b[0])
            standalone[key][t] += 1
            samples.setdefault((key, t), (sid, offsets[a.start()]))
    counts["component_occurrences"] = len(locations)
    references = defaultdict(lambda: defaultdict(set))
    for src, dst in re.findall(r"`([^`\n]+?) → ([^`\n]+?)`", card.read_text()):
        if parts.fullmatch(src) and parts.fullmatch(dst):
            references[src.lower()]["card"].add(lower(dst))
    with (HERE.parent / "full_scan/pdf-printed-examples.tsv").open() as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["printed_locations"] and parts.fullmatch(r["printed_Latin"]):
                references[r["source_lookup"].lower()]["PDF"].add(lower(r["printed_Latin"]))
    for s,t,*_ in fixture("tests/antat_gold_reference_cases.py", "ANTAT_GOLD_WORD_CASES"):
        references[s.lower()]["Academy"].add(lower(t.replace("'", "ʼ")))
    with sqlite3.connect((ROOT/'data/zamanalif.sqlite').as_uri()+'?mode=ro', uri=True) as db:
        dictionary = dict(db.execute("select normalized_word,zamanalif_dsl from reviewed_words"))
    siblings = defaultdict(Counter)
    # Back off to a possible standalone base and to independently inflected
    # standalone siblings. Only compare the letters before the suffix boundary.
    for src, variants in standalone.items():
        for cut in range(3,len(src)):
            stem = src[:cut]
            if stem not in compound or not SUFFIX.fullmatch(src[cut:]):
                continue
            for t,n in variants.items():
                seg = segments(src,t)
                if seg:
                    siblings[stem][(''.join(seg[:cut]),src,t)] += n
    write_table("standalone.tsv.gz", ["source","target","count","sentence_id","source_offset"],
                ((w,t,n,*samples[w,t]) for w, variants in sorted(standalone.items()) for t,n in variants.items()))
    evidence = {}
    for w, variants in compound.items():
        for t in variants:
            signals = []
            def compare(name, choices):
                if choices and t not in choices:
                    signals.append(name)
            compare("standalone",standalone.get(w))
            if len(variants)>1:
                signals.append("compound variants")
            for ref, vals in references[w].items():
                compare(ref, vals)
            direct = dictionary.get(w) or ""
            if parts.fullmatch(direct):
                compare("word review",{lower(direct)})
            family = []
            if cyr.search(w):
                seg = segments(w,t)
                if seg:
                    for cut in range(len(w)-1,2,-1):
                        stem=w[:cut]
                        if stem not in standalone or not SUFFIX.fullmatch(w[cut:]):
                            continue
                        family.append((stem,''.join(seg[:cut]),dict(standalone[stem])))
                        if family[-1][1] not in standalone[stem]:
                            signals.append("base disagreement")
                        break
                sib = siblings.get(w,{})
                if sib and t not in {v for v,_,_ in sib}:
                    signals.append("inflected siblings")
                native,loan=[lower(convert_for_annotation(w,k)) for k in ("N","RL")]
                if native and native==loan and t!=native:
                    signals.append("both converter branches")
            else:
                native=loan=""
            evidence[w,t] = (', '.join(signals),packed({k:[n,*samples[w,k]] for k,n in standalone.get(w,{}).items()}),
                packed(dict(variants)),packed({k:sorted(v) for k,v in references[w].items()}),direct,packed(family),
                packed([[stem,src,sp,n,*samples[src,sp]] for (stem,src,sp),n in sorted(siblings.get(w,{}).items(),key=lambda x:-x[1])[:8]]),
                native,loan)
    fields="signals standalone compound_readings references dictionary base inflected_examples native_prediction loan_prediction".split()
    by_form=defaultdict(list)
    for r in locations:
        by_form[r[6].lower(),lower(r[7])].append(r)
    write_table("components.tsv.gz","sentence_id source_offset target_offset source_expression target_expression part source target context".split(),
                locations)
    write_table("evidence.tsv","source target occurrences example_expression example_id".split()+fields,
                ((w,t,len(rr),rr[0][3],rr[0][0],*evidence[w,t]) for (w,t),rr in sorted(by_form.items())))
    counts["distinct_source_expressions"]=len({r[3] for r in locations})
    counts["distinct_component_readings"]=len(evidence)
    counts["distinct_source_components"]=len(compound)
    metadata = dict(counts, release_sha256=release_hash.hexdigest(), card_sha256=hashlib.sha256(card.read_bytes()).hexdigest())
    (HERE/"coverage.json").write_text(json.dumps(metadata,indent=2)+"\n")
    print(metadata)

if __name__=="__main__":
    scan()
