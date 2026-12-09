"""Look for paired readings of each е and я, even when inflection analysis is unavailable."""
from common import *
def scan():
    db=checkpoint()
    vocab=list(db.execute("select cs,lt,count(*),min(id) from words where instr(cs,'е') or instr(cs,'я') group by cs,lt"))
    groups=defaultdict(lambda:defaultdict(set)); contrast=[]
    seeds=defaultdict(set)
    for s,t,n,i in vocab:
        seg=segments(s,t)
        if not seg:continue
        for j,c in enumerate(s):
            if c not in 'ея' or seg[j] not in ('ye','yı','ya','yä'):continue
            key=(j,s[:max(j+2,4)])
            groups[key][seg[j]].add((s,t,n,i))
            if not j and len(s)>2 and seg[0] in ('yə','yı','ye','ya','yä'):
                if (seg[0] in ('yä','ye') and re.match(r'^[ея][бвгджзйклмнпрстфхцчшщңҗһьъ]*[аоуы]',s)) or (seg[0] in ('ya','yı') and re.match(r'^[ея][бвгджзйклмнпрстфхцчшщңҗһьъ]*[әөүе]',s)):
                    seeds[s[:4],seg[0]].add((s,t,n,i))
    for (j,p),readings in sorted(groups.items()):
        if len(readings)>1:
            for v,forms in sorted(readings.items()):
                for s,t,n,i in sorted(forms):
                    contrast.append((p,j,v,s,t,n,i))
    save('glide-comparisons.tsv',['shared_prefix','letter_index','reading','source','current','count','example'],contrast)
    save('glide-lexical-leads.tsv',['prefix','reading','source','current','count','example'],((p,v,*row) for (p,v),forms in sorted(seeds.items()) for row in sorted(forms)))
if __name__=='__main__':scan()
