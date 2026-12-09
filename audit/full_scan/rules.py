"""Check the card's literal examples in situ and audit positional letter correspondences."""
from common import *
import subprocess
from index import WORD

def card_and_pdf(db):
    docs={i:(a,b) for i,a,b in db.execute('select * from records')}
    lookup=defaultdict(list)
    for i,p,b,s,t,cs in db.execute('select id,pos,target_pos,s,t,cs from words'): lookup[cs].append((i,p,b))
    items=[];summary=[]
    for ln,line in enumerate((ROOT/'DATASET_CARD.md').read_text().splitlines(),1):
        for chunk in re.findall(r'`([^`\n]+ → [^`\n]+)`',line):
            a,b=chunk.split(' → ',1)
            for x in a.split(' / '):
                rx=WORD.search(x)
                if rx is None:continue
                alts=b.split(' / ')
                tally=Counter()
                exid={}
                anchors = lookup.get(rx[0].lower(), [])
                if rx[0] != x:
                    whole_tokens = lookup.get(x.lower(), [])
                    anchors = dict.fromkeys([*anchors, *((i, p + rx.start(), q + rx.start()) for i, p, q in whole_tokens)])
                for id,p,q in anchors:
                    st,dt=docs[id]
                    start=p-rx.start()
                    if start<0 or lower(st[start:start+len(x)])!=lower(x):continue
                    end=start+len(x)
                    if end<len(st) and st[end].isalnum() and x[-1].isalnum():continue
                    if start and st[start-1].isalnum() and x[0].isalnum():continue
                    # A leading digit/punctuation in the example is retained literally in both strings.
                    target=q-rx.start()
                    def matches(z):
                        k=target+len(z)
                        return target>=0 and lower(dt[target:k])==lower(z) and (k==len(dt) or not z[-1].isalnum() or not dt[k].isalnum())
                    ok=any(matches(z) for z in alts)
                    reason='matches' if ok else 'other target'
                    tally[reason]+=1;exid.setdefault(reason,id)
                    if not ok:items.append((ln,x,b,id,start,dt[max(0,target):target+len(b)+4],clipping(st,start,len(x))))
                summary.append((ln,x,b,tally['matches'],tally['other target'],exid.get('matches',''),exid.get('other target','')))
    save('card-examples.tsv',['card_line','cyrillic','card_Latin','matches','other_targets','example_match','example_other'],summary)
    save('card-other-occurrences.tsv.gz',['card_line','example','card_Latin','id','offset','target_window','context'],items)
    pdf=next((ROOT/'docs').glob('*.pdf'))
    pages=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True).split('\f')
    printed=defaultdict(set)
    section='law / introduction'
    for page,body in enumerate(pages,1):
        for line in body.splitlines():
            if m:=re.match(r'\s*§\s*(\d+)\.',line):section='§'+m[1]
            for w in re.findall(r"[A-Za-zÄäÖöÜüŞşÇçĞğÑñİı]+(?:[’ʼ'-][A-Za-zÄäÖöÜüŞşÇçĞğÑñİı]+)*[’ʼ']?",line):
                printed[lower(w).replace('’','ʼ').replace("'",'ʼ')].add((section,page))
    pairs=fixture('tests/test_zamanalif_pdf_reference.py','PDF_GENERATED_WORD_CASES')
    actual={'белдергән':'belderğän','белдергәндә':'belderğändä','белдергәнгә':'belderğängä','эшләргә':'eşlärğä','ишетелгән':'işetelğän','карават':'karawat','килгән':'kilğän','килгәндә':'kilğändä','параграфлардагы':'paragraflardagı','кыямәт':'qiämät','әсәрләрдәге':'äsärlärdäğe'}
    out=[]
    for s,fixture_t,_ in pairs:
        t=actual.get(s,fixture_t).replace("'",'ʼ')
        hits=printed.get(t)
        if not hits:continue
        vs=Counter()
        for id,p,q in lookup.get(s,[]):
            m=WORD.match(docs[id][1],q)
            if m:vs[lower(m[0])]+=1
        for v,n in vs.items():out.append((s,v,t,fixture_t,n,'; '.join(f'{r} p.{p}' for r,p in sorted(hits)), 'matches' if t==v else 'compare'))
    save('pdf-printed-examples.tsv',['source_lookup','current','printed_Latin','fixture_Latin','occurrences','printed_locations','result'],out)

def letters(db):
    audit=[];struct=[];tot=Counter()
    for (s,t,orig),n,id in (((s,t,o),n,id) for s,t,o,n,id in db.execute('select s,t,origin,count(*),min(id) from words group by s,t,origin')):
        cs,lt=s.lower(),lower(t)
        if not re.fullmatch('[а-яёәөүһҗң]+',cs):continue
        sg=segments(cs,lt)
        tot['Tatar/Russian alphabet occurrences']+=n
        if not sg:
            tot['outside independent character alignment']+=n
            struct.append((s,t,n,id,orig));continue
        tot['exact independent character alignment']+=n
        if len(cs)<2:continue
        for i,k in enumerate(cs):
            if k=='ц' and not s.isupper():
                prev=cs[i-1:i] if i else ''; nxt=cs[i+1:i+2]
                vowels=set('аәеёиоөуүыяюэ')
                if 'цц' in cs or 'сц' in cs or 'тц' in cs:continue
                if i==0 or not nxt or prev and prev not in vowels:want='s'
                elif nxt in vowels:want='ts'
                else:continue
                if sg[i]!=want:
                    audit.append(('ц §37',s,t,i,sg[i],want,n,id,orig,'Verify stem boundary, name, abbreviation or quotation'))
            if k in 'иы' and s[i].isupper() and sg[i]!={'и':'i','ы':'ı'}[k]:
                audit.append(('Dotted I',s,t,i,sg[i],{'и':'i','ы':'ı'}[k],n,id,orig,'Check Latin literal, identifier or previously approved name'))
    save('letter-checks.tsv',['topic','source','current','position','observed','general_rule','occurrences','example','origin','review'],audit)
    save('lexical-alignments.tsv.gz',['source','current','occurrences','example','origin'],struct)
    save('letter-coverage.tsv',['measure','occurrences'],tot.items())

if __name__=='__main__':
    db=checkpoint()
    card_and_pdf(db)
    letters(db)
