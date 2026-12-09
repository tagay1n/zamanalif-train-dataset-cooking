"""Find lexicon-backed е/ё leads, including in families with no dotted corpus entry."""
import ctypes as C
from common import *

def dictionary():
    lib=C.CDLL('libhunspell-1.7.so.0')
    lib.Hunspell_create.argtypes=[C.c_char_p,C.c_char_p]
    lib.Hunspell_create.restype=C.c_void_p
    lib.Hunspell_spell.argtypes=[C.c_void_p,C.c_char_p]
    root=b'/usr/share/hunspell/ru_RU'
    handle=lib.Hunspell_create(root+b'.aff',root+b'.dic')
    @lru_cache(None)
    def lookup(w):return bool(lib.Hunspell_spell(handle,w.encode()))
    return lookup

SUFFIX=re.compile(r'(?:(?:лар|ләр|нар|нәр|н[ые]ң|[нкгдт][аә]|[дтн][аә]н|н[ые]|[ыие]н?|с[ые]|[лн][ыиеәа]|г[аә]|л[ые]к|ч[ые]|л[аә]|[дт][аә]ге?)){1,5}$')
def discover(db):
    vocab={s for s, in db.execute('select distinct cs from words')}
    yp=defaultdict(set)
    for w in vocab:
        if 'ё' in w:yp[w.replace('ё','е')].add(w)
    lookup=dictionary()
    results=[]
    for s,t,n in db.execute("select cs,lt,count(*) from words where instr(cs,'е') or instr(cs,'ё') group by cs,lt"):
        if not re.fullmatch('[а-яёәөүһҗң]+',s):continue
        for i,k in enumerate(s):
            if k not in 'ёе':continue
            sources=[]
            if k=='ё':sources.append('printed')
            else:
                dotted=s[:i]+'ё'+s[i+1:]
                if dotted in yp[s]:sources.append('dotted corpus form')
                for end in range(len(s),i,-1):
                    if end<len(s) and not SUFFIX.fullmatch(s[end:]):continue
                    cand=dotted[:end]
                    if cand in yp.get(s[:end],()) and 'dotted corpus form' not in sources:sources.append('dotted corpus stem '+cand)
                    if len(cand)>1 and (lookup(cand) or lookup(cand.capitalize())):
                        sources.append('ru_RU '+cand);break
            if not sources:continue
            seg=segments(s,t)
            pos=sum(map(len,seg[:i])) if seg else -1
            old=seg[i] if seg else '?'
            val='o' if i and s[i-1] in 'жчшщ' else 'yo'
            prop=t[:pos]+val+t[pos+len(old):] if seg else ''
            results.append((s,t,i,old,prop,n,' / '.join(sources)))
    save('yo-lexicon.tsv',['source','current','letter_index','current_reading','if_ё','occurrences','evidence'],sorted(results))

if __name__=='__main__':discover(checkpoint())
