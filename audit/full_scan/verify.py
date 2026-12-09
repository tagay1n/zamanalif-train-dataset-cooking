"""Verify every reported occurrence, input identity, and the targeted coverage controls."""
import hashlib
import json
from common import *
from index import RELEASE, DB, POLICY

def read(name):
    opener=gzip.open if name.endswith('.gz') else open
    with opener(HERE/name,'rt',encoding='utf-8',newline='') as f:
        yield from csv.DictReader(f,delimiter='\t')

def main():
    db=checkpoint()
    docs={i:(s,t) for i,s,t in db.execute('select * from records')}
    with RELEASE.open() as stream:
        published = {}
        for line in stream:
            row = json.loads(line)
            assert row['id'] not in published
            published[row['id']] = (row['cyrillic'], row['zamanalif'])
    assert docs == published
    expected=dict(db.execute('select * from meta'))
    for p in (RELEASE,DB,POLICY):
        with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==expected[p.name]
    wf = {}
    ends = {}
    positions = {}
    for i,p,q,s,t in db.execute('select id,pos,target_pos,s,t from words order by id,pos'):
        source, target = published[i]
        a,b = ends.get(i,(0,0))
        assert a<=p and b<=q and (i,p) not in wf
        assert not any(c.isalpha() for c in source[a:p]+target[b:q]),(i,p,q)
        assert source[p:p+len(s)]==s and target[q:q+len(t)]==t,(i,p,q)
        ends[i] = p+len(s),q+len(t)
        wf[i,p] = s,t
        positions[i,p] = q
    for i,(source,target) in published.items():
        a,b = ends.get(i,(0,0))
        assert not any(c.isalpha() for c in source[a:]+target[b:]),i
    findings=list(read('findings.tsv.gz'))
    locs=defaultdict(set); tallies=Counter(); agree=set()
    for r in findings:
        loc=(r['sentence_id'],int(r['source_offset']))
        assert wf[loc]==(r['source'],r['current']),r
        locs[r['topic']].add(loc);tallies[r['topic'],r['status']]+=1
        if r['status']=='agreed change':
            assert r['proposal'] and r['proposal']!=r['current'],r
            agree.add(loc)
    for r in read('totals.tsv'):
        assert tallies.pop((r['topic'],r['status']))==int(r['occurrences'])
    assert not tallies
    for topic,filter_ in [('January',lambda s:'гыйнвар' in s),('Printed ё',lambda s:'ё' in s)]:
        expected_locs={k for k,(s,t) in wf.items() if filter_(s.lower())}
        assert locs[topic]==expected_locs,topic
    assert locs['льо/ньо']|locs['льо/ньо boundary']=={k for k,(s,t) in wf.items() if re.search('[лн]ьо',s,re.I)}
    sign_locs={(r['id'],int(r['offset'])) for r in read('separating-sign-occurrences.tsv.gz')}
    assert sign_locs=={k for k,(s,t) in wf.items() if re.search('ь[ея]',s,re.I)}
    checked=Counter()
    for r in read('comparison-occurrences.tsv.gz'):
        assert wf[r['id'],int(r['offset'])]==(r['source'],r['current'])
        checked['comparison_occurrences']+=1
    for r in read('abbreviation-occurrences.tsv.gz'):
        i,p,s,t=r['id'],int(r['offset']),r['source'],r['current']
        assert docs[i][0][p:p+len(s)]==s,(i,p,s)
        q = positions.get((i,p))
        if q is None:
            # Joined abbreviations can start inside a longer indexed word.
            matches = [(a,b,w,lat) for a,b,w,lat in db.execute('select pos,target_pos,s,t from words where id=? and pos<? order by pos desc limit 1',(i,p)) if a+len(w)>p]
            assert len(matches)==1 and matches[0][3].endswith(t),(i,p,t)
            a,b,w,lat = matches[0]
            q = b+len(lat)-len(t)
        assert docs[i][1][q:q+len(t)]==t,(i,p,t)
        checked['abbreviation_occurrences']+=1
    for s,now,next_ in [('Голльның','Ğollnıñ','Gollʼnıñ'),('ДАНИЯР','DANİYAR','DANİAR'),('тяжелые','tyajyolıye','tyajolıye'),('самые','samıyı','samıye'),('ЕГИСТа','EGISTa','YEGİSTa')]:
        assert any((r['source'],r['current'],r['proposal'])==(s,now,next_) for r in findings),s
    for name in ['ЕГИС','ФДКУ','ЮНЕСКО','КДУ','Ц20','ю.к.к.','ц/б','а/ю','ЯКТИК','кВ','мкТл','мкЗв','Гкал']:
        assert any(r['Cyrillic_base']==name for r in read('abbreviation-bases.tsv')),name
    for source,proposal in [('факттагы','fakttağı'),('бронетранспортер','bronetransportyor'),('демонтажлаганнан','demontajlağannan')]:
        assert any(r['source']==source and r['proposal']==proposal for r in findings),source
    assert not any('Ильшат'.lower() in s.lower() for s,t in wf.values())
    counts={'released_pairs':len(docs),'indexed_occurrences':len(wf),'agreed_occurrences':len(agree),'agreed_sentences':len({i for i,p in agree}),'separating_sign_occurrences':len(sign_locs),**checked}
    print(json.dumps(counts,indent=2))
    (HERE/'verification.json').write_text(json.dumps({'inputs_sha256':expected,'verified':counts},ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':main()
