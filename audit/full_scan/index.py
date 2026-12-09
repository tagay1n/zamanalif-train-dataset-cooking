"""Index the published strings. Keep the token boundaries and stored decisions for review."""
import json
import re
import hashlib
import sqlite3
from pathlib import Path
from tatar_preannotator import training_export as ex

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = HERE / 'checkpoint.sqlite'
RELEASE = ROOT / 'data/training.jsonl'
DB = ROOT / 'data/zamanalif.sqlite'
POLICY = ROOT / 'data/training.jsonl.manifest.json'
WORD = re.compile(r"[^\W\d_]+")
def lower(s):
    return s.replace('İ','i').replace('I','ı').lower()

def build():
    sql = sqlite3.connect(OUT)
    sql.executescript('''create table if not exists records(id text primary key, src text, dst text);
    create table if not exists words(id text, pos int, target_pos int, s text, t text, cs text, lt text, token int, label text, origin text, authority text);
    create table if not exists meta(k text primary key, v text);''')
    db = sqlite3.connect(f'file:{DB}?mode=ro&immutable=1', uri=True)
    inputs = [RELEASE, DB, POLICY]
    for path in inputs:
        digest=hashlib.file_digest(path.open('rb'),'sha256').hexdigest()
        prior=sql.execute('select v from meta where k=?',(path.name,)).fetchone()
        if prior and prior[0]!=digest: raise ValueError(f'Snapshot changed: {path}')
        sql.execute('insert or ignore into meta values (?,?)',(path.name,digest))
    sql.commit()
    done={v for v, in sql.execute('select id from records')}
    reviews=ex.load_reviewed_words(DB,connection=db)
    contextual=ex.read_contextual_reviews(db)
    decisions=ex.read_word_decisions(db)
    policy=json.loads(POLICY.read_text())['effective_policy']
    for number,line in enumerate(RELEASE.open()):
        r=json.loads(line)
        id,s,t=r['id'],r['cyrillic'],r['zamanalif']
        if id in done: continue
        row=db.execute('select text,tokens_json from samples join preannotation_state on sample_id=id where id=?',(id,)).fetchone()
        assert row[0]==s,(id,'source')
        view=ex.literal_source_view(s)
        a=b=0
        parts=[]
        rendering=[]
        def part(x,y,offset,tarpos,token,label,origin,authority):
            sm=list(WORD.finditer(x))
            tm=list(WORD.finditer(y))
            if len(sm)!=len(tm):
                sm,tm=[],[]
                if x or y:parts.append((id,offset,tarpos,x,y,x.lower(),lower(y),token,label,origin,authority))
            for u,v in zip(sm,tm):
                parts.append((id,offset+u.start(),tarpos+v.start(),u[0],v[0],u[0].lower(),lower(v[0]),token,label,origin,authority))
        for i,token in enumerate(json.loads(row[1])):
            left,right=ex.find_token_span(s,token['text'],a)
            gap=view[a:left]
            rendering.append(gap)
            part(s[a:left],gap,a,b,-1,'','','literal')
            b+=len(gap)
            conv=ex.resolve_training_token(id,i,token,reviews,contextual,policy,decisions,projected_text=view[left:right])
            y=conv.text
            rendering.append(y)
            part(s[left:right],y,left,b,i,token['label'],conv.origin,conv.source)
            a,b=right,b+len(y)
        rendering.append(view[a:])
        part(s[a:],view[a:],a,b,-1,'','','literal')
        raw=''.join(rendering)
        if raw!=t:
            corrected=ex._MOLAR_ENERGY_UNIT_RE.sub(r"\g<1>kJ/mol",raw)
            assert ex._TAX_ORDER_NUMBER_RE.sub("YAK-7-8/393@",corrected)==t,id
            old,new=list(WORD.finditer(raw)),list(WORD.finditer(t))
            assert len(old)==len(new),id
            changed={u.start():v for u,v in zip(old,new)}
            for j,rowpart in enumerate(parts):
                v=changed[rowpart[2]]
                parts[j]=(*rowpart[:2],v.start(),rowpart[3],v[0],rowpart[5],lower(v[0]),*rowpart[7:])
        sql.execute('insert into records values(?,?,?)',(id,s,t))
        sql.executemany('insert into words values(?,?,?,?,?,?,?,?,?,?,?)',parts)
        if number%500==0: sql.commit()
    sql.commit()
    sql.executescript('create index if not exists word_idx on words(cs,lt); create index if not exists loc_idx on words(id,pos);')
    print(sql.execute('select count(*) from records').fetchone(),sql.execute('select count(*) from words').fetchone())

if __name__=='__main__': build()
