"""Compare attested bare words with longer inflections, including unanalysed forms."""
from common import *
from lexical import SUFFIX

def main():
    db=checkpoint()
    vocab=defaultdict(Counter)
    ids={}
    for s,t,n,id in db.execute('select cs,lt,count(*),min(id) from words group by cs,lt'):
        vocab[s][t]=n;ids[s,t]=id
    departures=[]; suffixes=[]; seen=Counter()
    for s,variants in vocab.items():
        if not s.isalpha():continue
        for split in range(len(s)-1,max(2,len(s)-12),-1):
            stem,tail=s[:split],s[split:]
            if stem not in vocab or not SUFFIX.fullmatch(tail):continue
            compatible={w for w in vocab[stem] if segments(stem,w)}
            if not compatible:continue
            for t,n in variants.items():
                parts=segments(s,t)
                if parts is None:continue
                seen['base + potential suffix connections']+=1
                current=''.join(parts[:split])
                if current not in compatible:
                    departures.append((stem,' / '.join(sorted(compatible)),s,t,current,tail,n,ids[s,t]))
                if tail in {'га','гә','ка','кә'}:
                    suffix=''.join(parts[split:]);want={'га':'ğa','гә':'gä','ка':'qa','кә':'kä'}[tail]
                    if suffix!=want:
                        suffixes.append((stem,s,t,tail,suffix,want,n,ids[s,t]))
            break
    save('attested-stem-comparisons.tsv',['bare_source','bare_readings','longer_source','current','current_initial_segment','possible_suffix','count','example'],sorted(departures))
    save('suffix-comparisons.tsv',['possible_base','source','current','ending','observed','Tatar_dative','count','example'],sorted(suffixes))
    save('family-coverage.tsv',['measure','count'],seen.items())
    clusters = re.compile(r'[бвгджзйклмнпрстфхцчшщ]([бвгджзйклмнпрстфхцчшщ])\1')
    boundaries = []
    for source, readings in vocab.items():
        patterns = []
        if source.endswith(('кка', 'гка')):
            patterns.append('§58 possible dative')
        if clusters.search(source):
            patterns.append('§65 possible repeated boundary consonant')
        for pattern in patterns:
            for target, count in readings.items():
                boundaries.append((pattern, source, target, count, ids[source, target]))
    save('boundary-candidates.tsv', ['pattern','source','current','occurrences','example'], sorted(boundaries))
    print(seen, len(departures),len(suffixes))
if __name__=='__main__':main()
