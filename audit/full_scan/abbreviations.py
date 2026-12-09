"""Enumerate abbreviation-shaped strings and retain occurrences even when a base is uncertain."""
from common import *
KNOWN='''ЕГИССО ЕГРИП ЕГИС ЕГРЮЛ ЕГРН ЕГРП ЕПГУ ФДКУ ЕлАЗ КДУ ҮЯВ ЮНЕСКО ЮХИДИ КАИ ККК КФҮ КХР СЮКБО ТАКШ ТРЯИФ ТЯГ ЭЯСС ЮВЛ ЮЙК ЯАҖ ЯККШӘ ЯҮМР ГТХК ЯКТИК КҖП КУУГ МФЦ ТЭЦ ЦК ЦКС ЦВР ВЦИК ТатЦИК ЦОД ВЦСПС ЦСУ КЦСР ЦСКА НТЦ КамгэсЗЯБ ТР ЭСС РФ КПСС ВКП МТС РККА ТАССР РСФСР СССР ААҖ ААЖ ЖЧЖ ҖЧҖ КФУ ТРЗ ГАЖ БГ ГКБК КИМ ЦНИИгеолнеруд КамАЗ ЕлАЗстрой ЕлАЗнефтепродукт Гц Сбц РЦ КПРФ МБГББУ ГТХМ ШУУГ РУУГ ТБУУГ МКУ МБУ ТКХ ОГРН ИНН ОАО ҖАҖ ФЗ БМО ГОСТ КОСГУ ЮНЕСКО УУГ ДТИ БДИ АГРС АГНКС АЖ АИС АСОП АТК БГТО БККШӘ БСЭ ВДГО ВКГП ВРП ГАУЗ ГИС ГКУ ГНД ГОЧС ГРП ГРПШ ГРЭС ГХАТ ДАСУ ДБУ ДЗОТ ДНД ДНТ ДПО ДРСУ ДОТ ЕДВ ЕДДС ЕМСД ИВЛ ИККИ ИМБТ ИТК КВЖД КГМИ КДН КДПИ КИУ КИЭП КНИАТ КНД КНС КСХИ КУТВ КФХ КФЭИ КХДР КоАП ЛЭП ЛКСМ ЛПУ МАУ МББУ МБМБУ МКД МПВО МСП НГДУ НКО НПО НПП ОВОС ОГИЗ ОГЭ ОКБ ОКПО ОКУД ОМСУ ООО ООПТ ПВХ ПЖКХ ПНД ПСЧ ПЭК РАПП РВП РГНФ РНКА РПГУ РСДРП СБЕР СНТ СНиП СОУТ СПИД ТАИФ ТСЖ ТСН ФАП ФГУП ФКУ ШУУГ ЮНЕСКО ISBN COVID FIFA FISU SMS GSM СМС ФДКУ ВНИИДАД ГОЭЛРО ГОЗНАК ДОСАРМ ДАУЗ ДАУ ДАССО ДАССУ ИЮПАК ЗОУИТ РКП РКСМ РЛКСМ РСЧС РУЭС СНК СИЗ СВО РКИ СХТЗ ТАНЕКО ТКО ТСЧС УССР УФК ФГКУ ФЗО ФЗУ ФКЗ ФМС ЦАГИ ШОС ЭКОСОС ҮК ҮКК ИВФ ГИСОГД ГИХЛ ГРКЦ ГТИ ТЭС ГТС ИКТ ГАЖ БТК АТИ БИҮ ГКК ГКС АХК ГАҖ МХО МАУ ЯАЖ ЧС ММЧ ТИҮ РФПП СЗЗ СКБ ФАДН ФДБУ ФДУП КПСС ОГПУ СТФА ГРЭС КФУ ГТО ИТАР ТАСС КВН кДж'''.split()
LOW='''вуз вузов ссуз совхоз колхоз нарком наркомат партком райком обком горком военком военкомат завхоз парторг профсоюз комсомол комбриг исполком сельсовет сельпо главк главком агитпроп ликбез загс дот дзот лавсан нэп км мм см кг га мг гц мвт квт кдж кмоль млн млрд трлн мед мең елл тел факс бит бб б с ц м г нче шт экз тат рус ингл обл пос табл проф акад доц ред рис им пр тех тт ф ст һб җчҗ сгв сагв'''.split()
DIRECT={'ЕГИССО':'YEGİSSO','ЕГРИП':'YEGRİP','ЕГИС':'YEGİS','ЕГРЮЛ':'YEGRYUL','ЕГРН':'YEGRN','ЕГРП':'YEGRP','ЕПГУ':'YEPGU','ЮНЕСКО':'YuNESKO','ЮХИДИ':'YuXİDİ','КДУ':'QDU','ЕлАЗ':'YelAZ','ЕлАЗстрой':'YelAZstroy','ЕлАЗнефтепродукт':'YelAZnefteprodukt'}
LETTER=r'[^\W\d_]'
DOTTED=re.compile(r'(?<!\w)(?:'+LETTER+r'{1,3}\.[ \t]*)+'+LETTER+r'{1,3}(?:\.|(?!\w))')
SLASH=re.compile(r'(?<!\w)'+LETTER+r'{1,4}/'+LETTER+r'{1,4}(?!\w)')
SUF=re.compile(r'(?:(?:лар|ләр|нар|нәр|нан|нән|дагы|дәге|тагы|тәге|н[ыие]ң|[нкгдт][аәү]|[дтн][аә]н|н[ыеи]|с[ыеи]|[ыиеү]н?|е?[нң]|[тд][аә]|[нл][аә]|[кг][аә]|лы|ле|лык|лек|еннән|ыннан|гача|гәчә|та|тә|[aә]))+$')
def main():
    db=checkpoint()
    morph=dict(db.execute('select s,analyses from morph'))
    docs=dict(db.execute('select id,src from records'))
    targets=dict(db.execute('select id,dst from records'))
    from itertools import groupby
    evidence=defaultdict(list)
    ablex={v.split(':')[0] for v in (ROOT/'.tools/apertium-tat/apertium-tat.tat.lexc').read_text().splitlines() if re.search(r' ABBR\s*;',v) and ':' in v}
    units={'кВ', 'кВт', 'мкЗв', 'мкТл', 'Гкал'}
    known=set(KNOWN)|ablex|units
    projected={
        'ЕГИСТа':('ЕГИС','EGIS'), 'ЕГРЮЛГА':('ЕГРЮЛ','EGRUL'),'ЕГРИПКА':('ЕГРИП','EGRIP'),
        'ФДКУГА':('ФДКУ','FDKU')}
    manualbase=sorted(set(KNOWN)|units|{'ЦНИИгеолнеруд'},key=len,reverse=True)
    def base(s,t):
        if s in projected:return (*projected[s],'documented boundary')
        if s in known:return s,t,'identified base'
        for b in manualbase:
            if b in {'ЕГИС','РККА'} and s not in known:continue
            if s.startswith(b) and SUF.fullmatch(s[len(b):].lower()):
                a=s[len(b):]; parts=segments(a.lower(),lower(t[-len(a):]))
                if parts:return b,t[:-len(a)],'base plus suffix'
        matches={a.split('<')[0] for a in morph.get(s,'').split('|') if '<abbr>' in a}
        if s not in known and len(matches)==1:
            b=matches.pop()
            if s.startswith(b) and len(b)<len(s):
                suf=s[len(b):]
                if segments(suf.lower(),lower(t[-len(suf):])):return b,t[:-len(suf)],'analyser boundary'
            if b.lower()==s.lower():return s,t,'analyser base'
        # Locate the case transition. A mixed-case lexical base such as КамАЗ includes its lowercase run.
        caps=[j for j,c in enumerate(s) if c.isupper()]
        if len(caps)>=2:
            cut=caps[-1]+1
            if cut<len(s) and SUF.fullmatch(s[cut:]) and len(t)>len(s)-cut and segments(s[cut:],lower(t[cut-len(s):])):
                return s[:cut],t[:cut-len(s)],'case boundary'
            if s.isupper() and len(s)>3:
                for cut in range(2,len(s)-1):
                    if s[:cut] in known and SUF.fullmatch(s[cut:].lower()) and segments(s[cut:].lower(),lower(t[cut-len(s):])):
                        return s[:cut],t[:cut-len(s)],'uppercase boundary candidate'
            return s,t,'unresolved capital form'
        return s,t,'context needed'
    def add(id,p,s,t,b,bt,why):
        evidence[b,bt,why].append((id,p,s,t))
    for id,rows in groupby(db.execute('select id,pos,target_pos,s,t from words order by id,pos'),lambda r:r[0]):
        source,dst=docs[id],targets[id]
        entries=list(rows)
        starts={p:b for _,p,b,s,t in entries}
        ends={p+len(s):b+len(t) for _,p,b,s,t in entries}
        for _,p,b,s,t in entries:
            if not s:continue
            if s in {'С','Ц','М','Т','АК','Ту','Ил','Ан'} and (num:=re.match(r'-?\d+',source[p+len(s):])):
                label=s+num[0];lat=t+num[0]
                add(id,p,label,lat,label,lat,'model or identifier')
            caps=sum(c.isupper() for c in s)
            unit_form = any(s.startswith(unit) and SUF.fullmatch(s[len(unit):].lower()) for unit in units)
            if s in known or unit_form or caps>=2 or '<abbr>' in morph.get(s,'') or s.lower() in LOW:
                if s.lower() in {'м','г','с','б','ц','тел','бит','нче','мең','ф','ст'} and not (source[p+len(s):].startswith('.') or re.search(r'\d\s*$',source[:p])):continue
                if s.lower()=='нче':continue
                key,bt,why=base(s,t)
                if re.fullmatch('[ІIХXVLCDMΙ]+',s) and len(s)>1 and s not in {'CD','DVD','ICL','MD'}:why='numeral or symbol'
                if why=='unresolved capital form' and s.isupper() and any('<'+tag+'>' in morph.get(s.lower(),'') for tag in ('n','v','adj','adv','np')):why='possible heading or name'
                add(id,p,s,t,key,bt,why)
            if p+len(s)<len(source) and source[p+len(s)]=='.' and len(s)<=5 and s.isalpha():
                if s.islower() or len(s)==1:
                    add(id,p,s+'.',t+'.',s+'.',t+'.','single dotted form')
            if s.lower() in {'гтхкһәмяктик'} and 'häm' in t:
                for base_s,base_t,offset in [('ГТХК',t.split('häm')[0],p),('ЯКТИК',t.split('häm')[1],p+7)]:
                    add(id,offset,base_s,base_t,base_s,base_t,'joined abbreviations')
            # Lowercase acronyms, syllabic abbreviations and their inflected forms.
            if len(s)>3:
                for a in morph.get(s,'').split('|'):
                    if '<' not in a:continue
                    lem=a.split('<')[0]
                    if lem not in LOW or len(lem)<3 or not s.lower().startswith(lem) or len(lem)==len(s):continue
                    sg=segments(s.lower(),lower(t))
                    if sg:
                        length=sum(map(len,sg[:len(lem)]))
                        add(id,p,s,t,s[:len(lem)],t[:length],'short lexical base')
                        break
        for rx in [DOTTED,SLASH]:
            for m in rx.finditer(source):
                end=m.end()-(1 if m[0].endswith('.') else 0)
                if m.start() not in starts or end not in ends:continue
                tt=dst[starts[m.start()]:ends[end]+(m.end()-end)]
                why='dotted or slash form'
                add(id,m.start(),m[0],tt,m[0],tt,why)
        for pat in [r'(?<!\w)(?:с\.?\s*г\.?\s*[всу]\.?(?:\s*с\.)?|г\.\s*с\.|ю\.\s*к\.\s*к\.|а/ю|ц/б|[Җҗ]\.\s*б\.|һ\.\s*б\.)(?!\w)',r'(?<=\d\s)[цЦ](?!\w)']:
            for m in re.finditer(pat,source,re.I):
                end=m.end()-(1 if m[0].endswith('.') else 0)
                if m.start() in starts and end in ends:
                    tt=dst[starts[m.start()]:ends[end]+m.end()-end]
                    add(id,m.start(),m[0],tt,m[0],tt,'short form')
    summary=[]; occurrences=[]
    grouped=defaultdict(lambda:defaultdict(set))
    for (b,bt,why),obs in evidence.items():
        for id,p,s,t in obs:
            grouped[b,bt][why].add((id,p,s,t))
    for (b,bt),reasons in sorted(grouped.items()):
        obs=sorted(set.union(*reasons.values()))
        val=DIRECT.get(b,bt)
        kinds='/'.join(sorted(reasons))
        summary.append((b,bt,val,kinds,len(obs),obs[0][0],', '.join(sorted({s for _,_,s,_ in obs})[:8])))
        for id,p,s,t in obs:
            occurrences.append((b,bt,id,p,s,t))
    save('abbreviation-inventory.tsv',['base_candidate','observed_Latin','review_Latin','identification','occurrences','example','surface_examples'],summary)
    # Stage the suffix-free entries for the card separately from the discovery queue.
    card=[]
    allowed_short=set('һ.б. һ.б.ш. һ.б.ш һ.б с.г.в. с.г.в.с. с.г.с. с.г.у.с. г.с. сгв сагв. ю.к.к. а/ю ц/б т.б. һ.к. т.е. һ.б.ш. т.д. т.п. б.э.к. б.э. б.э.к ш.к. акад. проф. доц. им. пос. обл. ред. табл. рис. стр. экз. млн млрд трлн км кг см мм Гц ю.к.к.'.split())
    lexical={w for w in LOW if len(w)>=3}-{ 'мең','тел','бит','рус','тат','нче','факс','факc'}
    for b,bt,val,kind,n,id,surfaces in summary:
        if b=='ГТХКһәмЯКТИК':continue
        compact=re.sub(r'\s+','',b)
        attest=(b in known or compact in allowed_short or 'joined abbreviations' in kind or b in {'Ц20','ЕГИС'} or b.lower() in lexical)
        if not attest:continue
        # A regular uppercase spelling is also used as a lexical word in some records.
        if len(b)==1 and b not in {'ц'}:continue
        if b=='КАИ' and bt=='QAI':val='QAİ'
        if b=='КПСС' and bt=='QPSS':val='KPSS'
        card.append((b,val,bt,n,id))
    save('abbreviation-bases.tsv',['Cyrillic_base','candidate_for_card','observed_Latin','occurrences','example'],card)
    save('abbreviation-occurrences.tsv.gz',['base_candidate','base_Latin','id','offset','source','current'],occurrences)
if __name__=='__main__':main()
