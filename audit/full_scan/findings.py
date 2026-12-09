"""Generate review occurrences from independent lexical checks and the agreed decisions."""
from common import *
from abbreviations import DIRECT
from lexical import SUFFIX, dictionary

AGREED='agreed change'
CHECK='review'
MATCH='agrees'
SPECIAL65=set('''абонемент авиатраспорт автотранспорт агропаспорт акт аспект аэропорт бассейн бриллиант вариант гарант гигант гимн горизонт грант грунт департамент диалект диктант документ заезд инструмент инфаркт капиталист квест комбайн коминтерн коммунист компонент конверт контакт контекст континент контракт конфликт концерн концерт кронштейн курорт лейтенант лист манифест марксист материалист медиафайл металл момент мотоцикл объект пазл пакт парламент парламентаризм поезд порт пост предпарламент проект процент пукт пункт регламент ремонт сайт спирт спорт студент субъект съезд такст текст тест транспорт файл факт фонд фронт холл цикл экодиктант экстерн элемент эффект'''.split())
PROPER65=set('''бернштейн брест будапешт бухарест валленштейн верн гогенцоллерн дербент златоуст кронштадт рейн ташкент фонтейн'''.split())
GIVEN={'голль':(r'[gğ]ollʼ?','gollʼ'),'эйзенхауэр':(r'e[ıi]senhower|eyzenxauer','eyzenxauer'),'бьярмия':('biarmia|byarmiä','byarmiä'),'бьярмланд':('bjarmaland|byarmland','byarmland'),'яушев':('ya[wu]şev','yauşev'),'даниял':('daniy?äl','daniäl'),'данияр':('daniy?ar','daniar'),'елаур':('y[ıe]laur','yelaur')}
ORIGIN={'baqteri':'bakteri','demoqrat':'demokrat','aqtiw':'aktiv','qommuniqatsi':'kommunikatsi','teleqommuniqatsi':'telekommunikatsi','qapitalizm':'kapitalizm','qommunist':'kommunist','qonferensi':'konferensi','disqussi':'diskussi','telewidenie':'televidenie','gıylʼmi':'ğıylmi','qorreksi':'korreksi','xoreoğrafik':'xoreografik','qonqursant':'konkursant','şowin':'şovin','şturmowik':'şturmovik','slowaki':'slovaki','terapewt':'terapevt','lizinğ':'lizing','monitorinğ':'monitoring','reytinğ':'reyting','dialoğ':'dialog','monoloğ':'monolog','tyurkoloğ':'tyurkolog','stomatoloğ':'stomatolog','demağoğ':'demagog','trevoğa':'trevoga','marqsizm':'marksizm','küpfunqsi':'küpfunksi','illyüstr':'illyustr','bolşewik':'bolʼşevik','menşewik':'menʼşevik','qpss':'kpss','derjawa':'derjava','fabriqa':'fabrika','festiwal':'festival'}
WRITTEN={'сәгать':'säğat','сәнгать':'sänğat'}
HAM={'мөәзин':'مؤذن','мөәззин':'مؤذن','мөәккәд':'مؤكد','мөәннәс':'مؤنث','мөәррих':'مؤرخ','мөәссәсә':'مؤسسة','тәәссер':'تأثر','тәәссеф':'تأسف'}
# A boundary following the dotted letter still needs stress checking in Russian derivatives.
YO_STEMS='''посёлок посёлог посёлоч самолёт пулемёт миномёт вертолёт отчёт зачёт расчёт подсчёт учёт счёт почёт партнёр волонтёр режиссёр актёр шофёр дирижёр контролёр тренажёр призёр шахтёр гримёр гравёр стажёр шофёр сапёр вахтёр боксёр бомбардёр туберкулёз бруцеллёз манёвр заём приём приёмник подъём объём тяжёл молодёж сгущён ребёнок кошелёк ларёк гимнастёрк горбачёв пугачёв хрущёв чебышёв берёзов орёл артём фёдор семён алён кишинёв транспортёр комбайнёр галёрк бобёр вишнёв зелёны зелёна казённ тетёр черёмух приозёр озёр чёрн чёрт слёт лётчик сёмг репортёр мушкетёр веретён влечёт артёмов платёж полёт плёнк клёпк фонарёк козырёк мотылёк акушёр манёвр'''.split()
YO_STEMS.extend('бронетранспортёр чертёж путёвка учёный учёные вперёд сальмонеллёз жонглёр суфлёр электромонтёр заклёпка защёлка костёр вёрстка'.split())
YO_STEMS=sorted([x for x in YO_STEMS if 'ё' in x],key=len,reverse=True)
LEX_GLIDES={'елаучыны':('yelaw','yılaw'),'елардабашлангыч':('yelar','yılar'),'жыентыклар':('jıyen','jıyın'),'буенчататарстан':('buyen','buyın'),'буе':('buye','buyı'),'герое':('geroye','geroyı'),'безводное':('bezvodnoyı','bezvodnoye'),'ярцева':('yärtseva','yartseva'),'настроениедән':('nastroyı','nastroye'),'егеттә':('eget','yeget'),'самые':('samıyı','samıye')}
NAMECHECK=re.compile('иль(?:дар|шат|нар|нур|гиз|дус|һам|хам|фат|сур|наз|фир|сөяр)|гуль(?:наз|шат|нур|фия|синә|ч[әе]ч[әе]к)|айгуль|гыйльфан|абульхан')
def stable_replace(t,pat,new):
    mt=re.search(pat,lower(t))
    if not mt:return ''
    a,b=mt.span()
    return t[:a]+case(t[a:b],new)+t[b:]

def run():
    db=checkpoint()
    russian=dictionary()
    yos=defaultdict(list)
    for r in csv.DictReader((HERE/'yo-lexicon.tsv').open(),delimiter='\t'):
        yos[r['source'],r['current']].append(r)
    refs=defaultdict(list)
    for r in csv.DictReader((HERE/'references.tsv').open(),delimiter='\t'):
        if r['result']=='compare':refs[r['source'],r['current']].append(r['reference']+' '+r['reference_spelling'])
    exact={r['source'] for r in csv.DictReader((HERE/'same-form.tsv').open(),delimiter='\t')}
    stems=defaultdict(set)
    for r in csv.DictReader((HERE/'stem-variants.tsv').open(),delimiter='\t'):stems[r['source'],r['target']].add(r['lemma'])
    glide_forms={(r['source'],r['current']) for r in csv.DictReader((HERE/'glide-comparisons.tsv').open(),delimiter='\t')}
    @lru_cache(maxsize=180000)
    def candidates(src,t,origin):
        s,l=src.lower(),lower(t)
        out=[]
        def emit(topic,status,prop,why):
            out.append((topic,MATCH if prop==t and status==AGREED else status,prop,why))
        if src=='КАИ' and t=='QAI':
            emit('Printed capital И',CHECK,'QAİ','Dotted final И in both documented expansions; confirm first letter from referent.')
        if 'И' in src and 'I' in t:
            alt=segments(s,l.replace('ı','i'))
            if alt:
                for j,k in enumerate(src):
                    if k=='И' and alt[j]=='i':
                        z=sum(map(len,alt[:j]))
                        if t[z]=='I' and s!='каи' and not s.startswith(('егис','егрип')):
                            proposal=t[:z]+'İ'+t[z+1:]
                            emit('Printed capital И',CHECK,proposal,'Card correspondence И → İ; inspect registered Latin brands, literals and compound names.')
        if 'гыйнвар' in s:
            emit('January',AGREED,stable_replace(t,'ğ[iı]y?nwar','ğinwar'),'§40')
        if s.startswith(('гинвар','гыйнвр','январ')):
            emit('January source variants',CHECK,stable_replace(t,'^ginvar','ğinwar') if s.startswith('гинвар') else '',
                 'January with another source spelling; preserve source and distinguish Russian date, Tatar inflection and damaged form.')
        if s.startswith('шигъри'):
            emit('Written vowels derivative',MATCH,t,'Syncopated шигъри- has no written ы to restore.')
        if s.startswith('поселыг'):
            emit('Undotted ё variant',CHECK,'','Damaged settlement spelling; compare поселогы without regularizing written ы.')
        for k,(pat,rep) in GIVEN.items():
            if k in s and not (k=='даниял' and s.startswith('данияле')):
                emit('Names',AGREED,stable_replace(t,pat,rep),'Agreed '+k+' stem')
        if re.search('(?:[кқ][аә]г[аә]з|фиг[ые]л|шиг[ые]р|мәшг[уү]л)',s) and not re.search('фигерейд',s):
            prop=t
            for m in re.finditer(r'[кқ]([аә])г([аә])з',s):
                prop=stable_replace(prop,'q[äa]ğ[äa]z','q'+('ä' if m[1]=='ә' else 'a')+'ğ'+('ä' if m[2]=='ә' else 'a')+'z') or prop
            for pat,sr,tr in [('фигыл','fiğel','fiğıl'),('шигыр','şiğer','şiğır'),('мәшгул','mäşğül','mäşğul')]:
                if pat in s:
                    for m in reversed(list(re.finditer(sr,lower(prop)))):
                        prop=prop[:m.start()]+case(prop[m.start():m.end()],tr)+prop[m.end():]
            emit('Written vowels',AGREED,prop,'Written stem vowels in agreed four families')
        for m in re.finditer('[лн]ьо',s):
            c={'л':'l','н':'n'}[m[0][0]]
            pat=c+'ʼ?y?o'
            if s=='казаньоргсинтез' or 'шамильоглу' in s:
                emit('льо/ньо boundary',CHECK,'','Compound boundary. Verify name before extending the loan sequence.')
            else:emit('льо/ньо',AGREED,stable_replace(t,pat,c+'ʼo'),'Agreed loan sequence; check identity for foreign names.')
        for base,printed in [('камзул','kamzul'),('карават','karawat'),('кораб','korab')]:
            if s.startswith(base) and not (base=='кораб' and s.startswith(('корабл','корабель','корабей'))) and l.startswith('q'+printed[1:]):
                emit('Printed lexical spelling',CHECK,stable_replace(t,'^q','k'),'§§1,19 kamzul; §41 karawat; §10 korab. Compare explicit lexical example and local policy.')
        if s=='камал' and l=='qamal':
            emit('Named reference example',CHECK,stable_replace(t,'^q','k'),'§19 Kamal; §84 Ğaliäskär Kamal theatre. Confirm identity before applying to another person.')
        if 'лыгы' in s and 'lıgı' in l and s not in {'полыгы','поселыгында'}:
            emit('Tatar suffix consonant',CHECK,stable_replace(t,'lıgı','lığı'),'Possessed -лык/-lığı. Compare underlying bare form and other cases.')
        for ending,old,new in [('дагы','dagı','dağı'),('тагы','tagı','tağı'),('лаган','lagan','lağan')]:
            if ending not in s or old not in l or s=='характерлаганда':
                continue
            why = 'Tatar suffix in context. Compare the PDF forms baştağıları and andağı; the draft also contains paragraflardagı.'
            if ending=='лаган':
                why = 'Tatar verbal suffix. Compare монтажлаганнан earlier in the same sentence.'
            if s=='арендагы':
                why = 'Source арендагы бирүчегә may contain damaged арендага. Check the boundary before proposing a target.'
            emit('Tatar suffix consonant',CHECK,'' if s=='арендагы' else stable_replace(t,old,new),why)
        if s in {'формалаштырганда','планлаштырганда','характерлаганда','ачылгач'} and re.search('ga(?:nda|ç)$',l):
            emit('Tatar suffix consonant',CHECK,stable_replace(t,'ga(?=(?:nda|ç)$)','ğa'),'Tatar verbal suffix with a back vowel.')
        if s in {'метрга','эрага','наймга','газга','расага','бюрога','июльга','пеняга','агитаторларга','ассрга','орелга'} and l.endswith('ga'):
            emit('Tatar suffix consonant',CHECK,t[:-2]+case(t[-2:],'ğa'),'Tatar dative -га; keep the borrowed stem. Confirm referent for a name.')
        if s in {'егоровка','демидовка','грызловка','сычевка','ростовка','андреевка','васильевка','козловка','коневка','медведевка','соловьевка','хафизовка'}:
            emit('Person vs settlement',CHECK,'','Inspect lexical -ка vs dative -ка on a surname in the released sentence.')
        if re.search('ь[яе]',s):
            for m in re.finditer('([а-яёәөүһҗң])ь([яе])',s):
                if re.search('д[ео]нья|лонья|[тк]енья|кульязма|исәньяр|дөнья|[кт]өнь[яе]|[пшзрть]ьел|мәрьям|дәрья|мөхәммәдьяр|ильяс|берьяк|һәрьяк|сүзья|күпья|дөнье',s):continue
                seg=segments(s,l) or (segments(s,'i'+l[1:]) if src.startswith('И') and t.startswith('I') else None)
                if seg is None or 'yo' in seg[m.end()-1] or (s.startswith(('соловьев','воробьев','муравьев','артемьев','репьев','белье')) and m[2]=='е'):continue
                sign=m.start()+1
                if seg[sign+1] not in ('ya','ye') or seg[sign] not in ('','ʼ'):continue
                j=sum(map(len,seg[:sign]))
                prop=t[:j]+('ʼ' if m[1] in 'лн' else '')+t[j+len(seg[sign]):]
                emit('Separating ь hypothesis','hypothesis matches' if prop==t else 'hypothesis changes',prop,'§35; loan reading requires confirmation' if origin!='RL' else 'Borrowed reading; law statʼya differs from candidate statya.')
        if re.search('[кг]ка$',s) and re.search('[kg][kq]a$',l) and s not in {'үкка','ркка'}:
            emit('Dative §58',AGREED if not (src[:1].isupper() or s in ('райкка','татфакка')) else CHECK,t[:-2]+case(t[-2:],'ka'),'§58 dative after k/g; verify referent of a capitalized or abbreviated stem')
        for m in re.finditer(r'([бвгджзйклмнпрстфхцчшщ])([бвгджзйклмнпрстфхцчшщ])\2',s):
            end=m.end()-1;base=s[:end]
            if base not in SPECIAL65|PROPER65|{'август','март'}:continue
            if not re.match('^(?:[тд][аә]|[лн][аә]|[лн][ые]|[с][ые]|м[ые])',s[end:]):continue
            if base in {'август','март'}:
                emit('Calendar §40 vs §65',CHECK,'','§40 explicitly writes mart(ta), avgust(ta); confirm precedence and extension to derivatives.');continue
            seg=segments(s,l)
            if seg and seg[end-1]==seg[end]:
                j=sum(map(len,seg[:end]));prop=t[:j]+t[j+len(seg[end]):]
            else:prop=''
            emit('Consonant overlap §65',AGREED if prop and base in SPECIAL65 and base not in {'пукт','такст','авиатраспорт'} else CHECK,prop,base+' + '+s[end:]+'; §65')
        if s in {'аргументт','фронттовикларның','объекттларын','подпункттны','эвангарддык'}:
            emit('Apparent §65 boundary',CHECK,'','Printed extra consonant or damaged ending. The adjacent letters alone do not establish a Tatar suffix beginning with that sound.')
        if s=='люксембургга':
            emit('Dative §58',CHECK,'','Personal surname after Р. Preserve the printed га in the source; compare §§58–59 before extending the loan dative decision.')
        for base,new in DIRECT.items():
            if src.startswith(base) and base!='ЕГИС' or src=='ЕГИСТа' and base=='ЕГИС':
                old={'ЮНЕСКО':'UNESCO','ЮХИДИ':'YUXİDİ','КДУ':'QDU','ЕлАЗ':'ElAZ','ЕлАЗстрой':'YılAZstroy','ЕлАЗнефтепродукт':'YelAZnefteprodukt','ЕГРЮЛ':'EGRUL'}.get(base,base.translate(str.maketrans('ЕГИСТОРПНЮЛУ','EGISTORPNULU')))
                if base=='ЕлАЗ' and s not in ('елаз','елазның'):continue
                if t.startswith(old):
                    status=CHECK if base in ('ЕГИС','ЕГРЮЛ','ЕГРН','ЕГРП','ЕПГУ','ЕлАЗстрой','ЕлАЗнефтепродукт') else AGREED
                    emit('Abbreviation',status,new+t[len(old):],base+'; §§86–89 or documented Russian reading')
        seg=segments(s,l) if 'е' in s or 'ё' in s else None
        dotted={int(r['letter_index']):r for r in yos[s,l]}
        known={}
        for stem in YO_STEMS:
            start=s.replace('ё','е').find(stem.replace('ё','е'))
            if start<0 or (start and s[:start] not in {'хоз','суб','спец','авто','аэро','пере','недо','под','мед','кино','электро','взаимо','сверх','водо','огне'}):continue
            j=start+stem.index('ё')
            if j in known:continue
            # Russian variants with mobile stress or Russian suffix -ов in счетов, счетовод etc.
            rest=s[start+len(stem):]
            if re.match('^(?:ов|а́|н[ао]я|ыр|чиковой)',rest) and stem in ('счёт','зачёт','подсчёт','заём'):continue
            if j in dotted or stem in ('посёлог','посёлок','посёлоч','чебышёв','тяжёл','хрущёв') or SUFFIX.fullmatch(rest) or not rest:
                known[j]=stem
        for j in sorted(dotted.keys()|known.keys()):
            token=dotted.get(j,{})
            val='o' if j and s[j-1] in 'жчшщ' else 'yo'
            prop=''
            if seg:
                a=sum(map(len,seg[:j])); prop=t[:a]+case(t[a:a+len(seg[j])],val)+t[a+len(seg[j]):]
            why=token.get('evidence','')+' '+known.get(j,'')
            if s[j]=='ё':topic='Printed ё'; status=AGREED if val=='o' else CHECK
            elif re.fullmatch('петр(?:ның|ны)?',s) and src[:1].isupper() and j==1:
                topic='Undotted ё';status=CHECK
            elif j in known:topic='Undotted ё';status=CHECK
            elif val=='o' and token.get('current_reading')=='yo':topic='Undotted ё';status=CHECK
            else:continue
            if prop==t:status=MATCH
            emit(topic,status,prop,why.strip()+'; evaluate word, stress and passage')
        if s in ('легкими','ее') and l in ('legkimi','yeye'):
            emit('Undotted ё context',CHECK,case(t,{'легкими':'lyogkimi','ее':'yeyo'}[s]),'Russian adjective лёгкими in sent_000916 or pronoun её in sent_004096.')
        if s in ('падеж','счетовой','челны','запрещено') or s=='мед' and src=='Мед':
            emit('Dictionary false-positive control',MATCH,t,'Case in grammar, account adjective, city name, final-stressed запрещено or medical abbreviation in context.')
        if s=='тяжелые' and l=='tyajyolıye':
            emit('Russian quotation',AGREED,stable_replace(t,'jy','j'),'Agreed sent_000916; Russian тяжёлые')
        if s=='самые' and l=='samıyı':
            emit('Russian quotation',AGREED,stable_replace(t,'yı$','ye'),'Agreed sent_000916; Russian ending -ые')
        if s.startswith(('елазстрой','елазнефтепродукт')):
            prop=stable_replace(t,'y[еeı]laz','yelaz')
            emit('Abbreviation compound',MATCH if prop==t else CHECK,prop,'ЕлАЗ family; preserve capitalization of the printed compound')
        if s.startswith(('маена','маеннан','музеен','мастерскоен','краена','краеның','строена','строеның')) and ('yı' in l or 'ye' in l):
            emit('Possessive е',CHECK,'','Inspect Tatar possessive after й and its suffix harmony, including май meaning oil vs the month.')
        if s.endswith(('ые','ое')) and l.endswith('yı') and len(s)>3 and russian(s) and s not in {'строе','герое','каурые'}:
            emit('Russian -ые/-ое',CHECK,t[:-2]+case(t[-2:],'ye'),'Check Russian plural/neuter adjective or place name in context against -ıye/-oye.')
        if s in LEX_GLIDES and LEX_GLIDES[s][0] in l:
            pat,new=LEX_GLIDES[s]
            emit('е/я reading',CHECK,stable_replace(t,pat,new),'§33, sentence meaning and comparison family')
        for base,old,new in [('киная','kinaya','kinayä'),('кыямәт','qıyämät','qıyamät'),('мияубикә','miyäw','miyaw'),('якшәмбе','yäqş','yäkş')]:
            if base in s and old in l:emit('Lexical reference',CHECK,stable_replace(t,old,new),{'киная':'ANTAT figurative reading kinayä; verify lexical choice.', 'кыямәт':'§39 prints qiämät. qıyamät is a separate written-vowel proposal; compare historical qyjämät.', 'мияубикә':'§78 directly prints Miyawbikä.', 'якшәмбе':'§91 prints yäkşämbe.'}[base])
        if s=='ерыклы':emit('е/я reading',CHECK,stable_replace(t,'y[eı]','yı'),'Same Aksubay settlement under three spellings of the first component; confirm pronunciation.')
        if NAMECHECK.search(s) and re.search('[ln]ʼ',l):
            emit('Name origin',CHECK,re.sub(r'([lLnN])ʼ',r'\1',t,count=1),'Check Tatar personal-name identity and nonseparating soft sign.')
        for old,new in ORIGIN.items():
            if l.startswith(old) and re.search('[а-яәөү]',s):
                emit('Origin / compound',CHECK,stable_replace(t,re.escape(old),new),'Compare borrowed/Tatar component against other inflections; inspect authority.')
        if s in {'юл','югары','туган','уку','караш','чыгу','чыгыш','урынга'}:
            wrong={'юл':('yül','yul'),'югары':('yugarı','yuğarı'),'туган':('tugan','tuğan'),'уку':('uku','uqu'),'караш':('karaş','qaraş'),'чыгу':('çıgu','çığu'),'чыгыш':('çıgış','çığış'),'урынга':('urınga','urınğa')}
            if l==wrong[s][0]:emit('Origin / compound',CHECK,case(t,wrong[s][1]),'Native lexical reading; compare same word outside compounds')
        for st,new in WRITTEN.items():
            if st in s and new.replace('at','ät') in l:
                emit('Written vowels elsewhere',CHECK,stable_replace(t,new.replace('at','ät'),new),'Card follows written а; compare simple and hyphenated forms.')
        for stem,old,new,etymon in [('кыйраәт','raä','raʼä','قراءة'),('бәраәт','raä','raʼä','براءة'),('сөаль','söa','söʼa','سؤال')]:
            if s.startswith(stem) and old in l:
                emit('Hamza lexical candidate',CHECK,stable_replace(t,old,new),'Arabic '+etymon+'; compare attested Tatar reading, see research notes.')
        if re.match('м[аә]в[аә]р[аә][эә]',s):
            emit('Hamza historical name',CHECK,'','Transoxiana: Arabic ما وراء النهر. Locate hamza in the historical Tatar name before choosing a spelling.')
        if 'көрән'==s:emit('Quran / color control',MATCH,t,'Meaning distinguished in released context')
        for base,ar in HAM.items():
            if s.startswith(base) and 'ʼ' not in l:
                emit('Hamza lexical candidate',CHECK,t[:2]+'ʼ'+t[2:],'Arabic '+ar+'; Tatar entry and reading in research notes.')
        if s.startswith('мөэмин') and 'ʼ' not in l:
            emit('Hamza known family',CHECK,stable_replace(t,'möe','möʼ'),'Card мөэмин, paired marked occurrence')
        if re.match(r'^мәсәлә(?:ләр|се)',s) or s.startswith('мәзин'):
            emit('Hamza unmarked source',CHECK,stable_replace(t,'mäsälä','mäsʼälä') if s.startswith('мәсәлә') else '', 'Check мәсәлә vs мәсьәлә, contracted мәзин, or Quran vs brown in context.')
        return out
    stats=Counter(); samples=defaultdict(list)
    def occurrences():
        for id,p,s,t,cs,lt,label,origin,authority,txt in db.execute('select id,pos,s,t,cs,lt,label,origin,authority,src from words join records using(id) order by id,pos'):
            observed=list(candidates(s,t,origin))
            if cs=='ильмет' and 'чепкас' in txt.lower() and t=='Ilʼmet':
                observed.append(('Name origin',CHECK,'İlmet','Official bilingual register lists Чепкас-Илмәт. Dotted И; review non-separating ь and preserve printed е.'))
            if cs=='грызловка' and 'грызловка' in txt.lower() and lt.endswith('ka') and re.search(r'б\.\s*в\.\s*$',txt[max(0,p-12):p].lower()):
                observed.append(('Dative of named person',CHECK,t[:-2]+case(t[-2:],'qa'),'Initials Б. В. and title of the Duma chair identify the recipient.'))
            if cs=='все':
                if 'все это было' in txt.lower():
                    observed.append(('Undotted ё context',CHECK,case(t,'vsyo'),'Russian quotation: всё это, singular было.'))
                else:
                    observed.append(('Undotted ё context',MATCH,t,'Plural quantifier in the programme title or before татарские литераторы.'))
            for topic,status,expected,why in observed:
                stats[topic,status]+=1
                samples[topic,status,cs,lt,lower(expected),why].append(id)
                yield topic,status,id,p,s,t,expected,label,origin,authority,why,clipping(txt,p,len(s))
    save('findings.tsv.gz',['topic','status','sentence_id','source_offset','source','current','proposal','annotation','export_origin','authority','evidence','context'],occurrences())
    save('review-by-form.tsv',['topic','status','normalized_source','normalized_current','normalized_proposal','evidence','occurrences','sentences','first_id'],((*k,len(v),len(set(v)),v[0]) for k,v in sorted(samples.items())))
    save('totals.tsv',['topic','status','occurrences'],((*k,v) for k,v in sorted(stats.items())))
    def extra():
        for id,p,s,t,cs,lt in db.execute('select id,pos,s,t,cs,lt from words order by id,pos'):
            signals=[]
            if cs in exact:signals.append('same form')
            if (cs,lt) in stems:signals.append('stem '+','.join(sorted(stems[cs,lt])))
            if (cs,lt) in glide_forms:signals.append('glide')
            if ys:=yos.get((cs,lt)):signals.append('ё lexicon')
            if rr:=refs.get((cs,lt)):signals.append('reference')
            if signals:yield id,p,s,t,'; '.join(signals)
    save('comparison-occurrences.tsv.gz',['id','offset','source','current','comparisons'],extra())
if __name__=='__main__':run()
