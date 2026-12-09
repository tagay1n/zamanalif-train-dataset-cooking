"""Look for alternative targets in matching local source contexts."""
from common import *
from itertools import groupby

def run():
    db=checkpoint()
    rival={r['source'] for r in csv.DictReader((HERE/'same-form.tsv').open(),delimiter='\t')}
    groups=defaultdict(lambda:defaultdict(set))
    signrows=[]
    with gzip.open(HERE/'findings.tsv.gz','rt') as f:
        sign={(r['sentence_id'],int(r['source_offset'])):(r['status'],r['proposal']) for r in csv.DictReader(f,delimiter='\t') if r['topic']=='Separating ь hypothesis'}
    for id,group in groupby(db.execute('select id,pos,cs,lt,s,t,origin from words order by id,pos'),lambda r:r[0]):
        allrows=list(group)
        for j,(_,p,s,t,src,dst,origin) in enumerate(allrows):
            if re.search('ь[ея]',s):
                state,prop=sign.get((id,p),('inspect boundary / language',''))
                signrows.append((id,p,src,dst,origin,state,prop))
            if s not in rival:continue
            before=[w[2] for w in allrows[max(0,j-2):j]]
            after=[w[2] for w in allrows[j+1:j+3]]
            if before and after:groups[(s,before[-1],after[0])][t].add((id,p))
            if len(before)==2:groups[(s,' '.join(before),'')][t].add((id,p))
            if len(after)==2:groups[(s,'',' '.join(after))][t].add((id,p))
    rows=[]
    for (s,left,right),d in sorted(groups.items()):
        if len(d)<2:continue
        for t,obs in sorted(d.items()):
            rows.append((s,left,right,t,len(obs),' '.join(f'{i}@{p}' for i,p in sorted(obs))))
    save('matching-context.tsv',['source','words_before','words_after','current','occurrences','ID_at_offset'],rows)
    save('separating-sign-occurrences.tsv.gz',['id','offset','source','current','origin','hypothesis_screen','candidate'],signrows)
if __name__=='__main__':run()
