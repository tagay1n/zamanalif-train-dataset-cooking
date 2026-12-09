import ast
import csv
import gzip
import re
import sqlite3
from collections import defaultdict, Counter
from functools import lru_cache
from index import HERE, ROOT, OUT, lower

def checkpoint():
    db=sqlite3.connect(OUT)
    expected=sum(1 for _ in (ROOT/'data/training.jsonl').open())
    assert db.execute('select count(*) from records').fetchone()[0]==expected
    return db

def fixture(path, name):
    for stmt in ast.parse((ROOT/path).read_text()).body:
        if isinstance(stmt,ast.Assign) and getattr(stmt.targets[0],'id',None)==name:
            return ast.literal_eval(stmt.value)
    raise ValueError(name)

def save(file,header,rows):
    p=HERE/file
    tmp=p.with_suffix(p.suffix+'.tmp')
    opener=gzip.open if file.endswith('.gz') else open
    with opener(tmp,'wt',encoding='utf-8',newline='') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)
    tmp.replace(p)

def case(original, word):
    up=lambda s:s.replace('i','İ').replace('ı','I').upper()
    if original.isupper() and len(original)>1:return up(word)
    if original[:1].isupper():return up(word[:1])+word[1:]
    return word

OPTIONS=dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюяәөүҗңһ',[
'a ä','b','w v','ğ g','d','e ye yı yo o ı i','yo o','j','z','i','y','q k','l','m','n ñ','o','p','r','s','t','u w','f','x','s ts _','ç','ş','şç','_ ʼ','ı i','_ ʼ y','e ʼ _','yu yü u ü','ya yä ä a ia','ä','ö','ü w','c','ñ','h'],strict=True))

@lru_cache(maxsize=180000)
def segments(s,t):
    # Exact concatenation only. Ambiguous signs have a zero-width option.
    @lru_cache(None)
    def step(i,j):
        if i==len(s):return () if j==len(t) else None
        for opt in OPTIONS.get(s[i],s[i]).split():
            v='' if opt=='_' else opt
            if t.startswith(v,j):
                tail=step(i+1,j+len(v))
                if tail is not None:return (v,)+tail
        return None
    return step(0,0)

def clipping(sentence,p,length):
    return sentence[max(0,p-38):min(len(sentence),p+length+38)].replace('\n',' ').replace('\t',' ')

def morphology(db):
    import subprocess
    forms=[s for s, in db.execute('select distinct s from words order by s') if s and s.isalpha()]
    fh=ROOT/'.tools/apertium-tat/tat.automorf.hfst'
    raw=subprocess.run(['hfst-optimized-lookup',str(fh)],input='\n'.join(forms)+'\n',text=True,capture_output=True,check=True)
    parsed=defaultdict(set)
    for line in raw.stdout.splitlines():
        bits=line.split('\t')
        if len(bits)<2 or '<' not in bits[1]:continue
        parsed[bits[0]].add(bits[1].split('+')[0])
    db.executescript('drop table if exists morph;create table morph(s text primary key, analyses text)')
    db.executemany('insert into morph values(?,?)',((s,'|'.join(sorted(a))) for s,a in parsed.items()))
    db.commit()

if __name__=='__main__':morphology(checkpoint())
