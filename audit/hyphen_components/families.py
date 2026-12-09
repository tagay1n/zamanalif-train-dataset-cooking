"""Look for inflected relatives and for a complete word interrupted by a printed hyphen."""
from collections import defaultdict, Counter
from os.path import commonprefix
import csv
import gzip
import json
import re
import sqlite3

from scan import HERE, DASH, SUFFIX, cyr, lower, segments, write_table


def read(name):
    with (gzip.open(HERE/name, "rt") if name.endswith(".gz") else (HERE/name).open()) as f:
        yield from csv.DictReader(f, delimiter="\t")


def main():
    standalone = defaultdict(dict)
    for r in read("standalone.tsv.gz"):
        standalone[r["source"]][r["target"]]=(int(r["count"]),r["sentence_id"],r["source_offset"])
    # The earlier scan cached Apertium analyses of the same Cyrillic source.
    cache = HERE.parent/"full_scan/checkpoint.sqlite"
    with sqlite3.connect(cache.as_uri()+"?mode=ro",uri=True) as db:
        lemmas = defaultdict(set)
        for word, analyses in db.execute("select s, analyses from morph"):
            for analysis in analyses.split("|"):
                stem, marker, _ = analysis.partition("<")
                if marker:
                    lemmas[word.lower()].add(stem.lower())
    by_stem = defaultdict(set)
    by_prefix = defaultdict(set)
    for w in standalone:
        if cyr.search(w):
            for stem in lemmas[w]:
                by_stem[stem].add(w)
            if len(w)>=6:
                by_prefix[w[:6]].add(w)
    contrasts = []
    for r in read("evidence.tsv"):
        w,t=r["source"],r["target"]
        if not cyr.search(w) or not w.isalpha():
            continue
        chunk=segments(w,t)
        if not chunk:
            continue
        related=set().union(*(by_stem[l] for l in lemmas[w]))
        similar=related | by_prefix[w[:6]]
        # Align the longest common Cyrillic prefix. Stem-final alternations
        # and suffix differences are outside the compared interval.
        levels=defaultdict(list)
        for other in similar-{w}:
            n=len(commonprefix([w,other]))
            if n<3 or (other not in related and n<6):
                continue
            for alt,(count,sid,offset) in standalone[other].items():
                seg=segments(other,alt)
                if seg:
                    levels[n,other in related].append((''.join(seg[:n]),other,alt,count,sid,offset))
        for (n,morph),controls in sorted(levels.items(), key=lambda p:(-p[0][1],-p[0][0])):
            if not morph and len({c[1] for c in controls})<2:
                continue
            current=''.join(chunk[:n])
            alternatives={c[0] for c in controls}
            if current in alternatives or len(alternatives)!=1:
                continue
            best=max(controls,key=lambda c:c[3])
            contrasts.append((w,t,r["example_expression"],r["occurrences"],"morphological lemma" if morph else "shared prefix",
                              w[:n],current,best[0],best[1],best[2],sum(c[3] for c in controls),best[4],best[5]))
            break
    write_table("family-contrasts.tsv","source target expression occurrences method prefix current_prefix other_prefix comparison comparison_target comparison_count sentence_id offset".split(),contrasts)
    joined=[]
    cross=[]
    known_short_prefix=defaultdict(set)
    for w in standalone:
        if len(w)>=4 and cyr.search(w):known_short_prefix[w[:4]].add(w)
    for r in read("components.tsv.gz"):
        if r["part"]!="1":
            continue
        source=r["source_expression"].replace("\xad","")
        a=re.split(DASH,source)
        b=re.split(DASH,r["target_expression"])
        for i in range(len(a)-1):
            for j in range(i+2,len(a)+1):
                w=''.join(a[i:j]).lower()
                # A line break may split a stem whose *exact* inflection is absent.
                if (w not in standalone and len(w)>=5 and w.isalpha() and cyr.search(w)):
                    actual=lower(''.join(b[i:j]))
                    seg=segments(w,actual)
                    if seg:
                        options=defaultdict(list)
                        for other in known_short_prefix.get(w[:4],()):
                            n=len(commonprefix([w,other]))
                            if n<=len(a[i]) or n<4:
                                continue
                            if not all(not tail or SUFFIX.fullmatch(tail) for tail in (other[n:],w[n:])):
                                continue
                            for alt,(count,sid,offset) in standalone[other].items():
                                donor=segments(other,alt)
                                if donor:options[n].append((''.join(donor[:n]),other,alt,count,sid,offset))
                        if options:
                            n=max(options)
                            controls=options[n]
                            cmp={x[0] for x in controls}
                            current=''.join(seg[:n])
                            if current not in cmp and len(cmp)==1:
                                best=max(controls,key=lambda c:c[3])
                                cross.append((r["sentence_id"],r["source_offset"],source,r["target_expression"],i+1,j,
                                              w[:n],current,*best))
                if not cyr.search(w) or w not in standalone:
                    continue
                actual=lower(''.join(b[i:j]))
                joined.append((r["sentence_id"],r["source_offset"],source,r["target_expression"],i+1,j,w,actual,
                               json.dumps(standalone[w],ensure_ascii=False),"match" if actual in standalone[w] else "different"))
    write_table("joined-word-checks.tsv.gz","sentence_id expression_offset source_expression target_expression first_part last_part joined_source joined_target standalone status".split(),joined)
    write_table("joined-family-contrasts.tsv","sentence_id expression_offset source_expression target_expression first_part last_part shared_source current_prefix other_prefix comparison comparison_target count comparison_id comparison_offset".split(),cross)
    print(len(contrasts),"family contrasts;",len(joined),"joined comparisons;",Counter(r[-1] for r in joined))


if __name__=="__main__":
    main()
