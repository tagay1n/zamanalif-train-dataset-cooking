"""Cross-check exact released forms, lexical references and inflectional families."""
from common import *

def compare():
    db=checkpoint()
    vocab=defaultdict(Counter)
    ids={}
    for s,t,n,i in db.execute('select cs,lt,count(*),min(id) from words group by cs,lt'):
        vocab[s][t]=n
        ids[s,t]=i
    def variants(group):
        return '; '.join(f'{t} ({n})' for t,n in group.most_common())
    save('same-form.tsv',['source','current_readings','first_ID_for_each_reading'],
         ((s,variants(v),'; '.join(ids[s,t] for t,n in v.most_common())) for s,v in sorted(vocab.items()) if len(v)>1))
    refs=defaultdict(set)
    pdf=fixture('tests/test_zamanalif_pdf_reference.py','PDF_GENERATED_WORD_CASES')
    for s,t,_ in pdf: refs['PDF reverse-index',s].add(t.replace("'",'ʼ'))
    for s,t,key,entry in fixture('tests/antat_gold_reference_cases.py','ANTAT_GOLD_WORD_CASES'):
        refs['ANTAT '+str(entry),s].add(t.replace("'",'ʼ'))
    card=(ROOT/'DATASET_CARD.md').read_text()
    for chunk in re.findall(r'`([^`\n]+ → [^`\n]+)`',card):
        a,b=chunk.split(' → ',1)
        if re.fullmatch(r'[^\W\d_]+',b):
            for x in a.split(' / '):
                if re.fullmatch(r'[^\W\d_]+',x):refs['card',x.lower()].add(lower(b))
    result=[]
    for (ref,s),exps in sorted(refs.items()):
        for cur,n in vocab.get(s,{}).items():
            result.append((ref,s,cur,' / '.join(sorted(exps)),n,ids[s,cur],'match' if cur in exps else 'compare'))
    save('references.tsv',['reference','source','current','reference_spelling','occurrences','example','result'],result)
    morph=dict(db.execute('select s,analyses from morph'))
    fam=defaultdict(lambda:defaultdict(set))
    db2=sqlite3.connect(f'file:{ROOT}/data/zamanalif.sqlite?mode=ro&immutable=1',uri=True)
    derived=dict(db2.execute('select normalized_word,lemma from reviewed_word_derivations'))
    for s,variants_ in vocab.items():
        bases={a.split('<')[0].lower() for a in morph.get(s,'').split('|') if '<' in a}
        # Only aligned source characters, with an explicit analyser or reviewed lemma.
        if len(bases)==1:
            lem=bases.pop()
        else:
            lem=derived.get(s)
        if not lem or len(lem)<2:continue
        prefix=lem.rstrip('ьъ')
        if not prefix or not s.startswith(prefix):continue
        for t in variants_:
            seg=segments(s,t)
            if seg:
                frm=''.join(seg[:len(prefix)])
                fam[lem][frm].add((s,t))
    detail=[]
    for lemma,readings in sorted(fam.items()):
        if len(readings)<2:continue
        for latin,forms in sorted(readings.items()):
            for s,t in sorted(forms):
                detail.append((lemma,latin,s,t,vocab[s][t],ids[s,t]))
    save('stem-variants.tsv',['lemma','current_stem','source','target','count','example'],detail)
    print(len(result),'reference comparisons;',len(detail),'family comparison rows')
if __name__=='__main__':compare()
