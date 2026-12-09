"""Reconcile dictionary leads with findings and test the twelve printed calendar examples."""
import csv
import gzip
from collections import Counter, defaultdict
from common import HERE, checkpoint, lower, save, clipping


MONTHS = [
    ('гыйнвар','да','ğinwar','da'), ('февраль','дә','fevralʼ','dä'),
    ('март','та','mart','ta'), ('апрель','дә','aprel','dä'),
    ('май','да','may','da'), ('июнь','дә','iyün','dä'),
    ('июль','дә','iyül','dä'), ('август','та','avgust','ta'),
    ('сентябрь','дә','sentäbr','dä'), ('октябрь','дә','oktäbr','dä'),
    ('ноябрь','дә','noyäbr','dä'), ('декабрь','дә','dekäbr','dä'),
]


def main():
    db = checkpoint()
    months = []
    for base,suffix,latin,ending in MONTHS:
        for source,target in ((base,latin),(base+suffix,latin+ending)):
            for i,p,s,t,src in db.execute(
                'select id,pos,s,t,src from words join records using(id) where cs=? order by id,pos', (source,)
            ):
                status = 'matches printed calendar form' if lower(t)==target else 'check calendar vs other referent'
                months.append((source,target,i,p,s,t,status,clipping(src,p,len(s))))
    save('calendar-examples.tsv',['source_lookup','printed_calendar_target','id','offset','source','current','comparison','context'], months)
    findings = defaultdict(Counter)
    with gzip.open(HERE/'findings.tsv.gz','rt') as stream:
        for r in csv.DictReader(stream,delimiter='\t'):
            if 'ё' in r['topic'] or r['topic'] in {'Dictionary false-positive control','Russian quotation'}:
                findings[r['source'].lower(),lower(r['current'])][r['topic'],lower(r['proposal'])]+=1
    leads = []
    with (HERE/'yo-lexicon.tsv').open() as stream:
        for r in csv.DictReader(stream,delimiter='\t'):
            source,current,target = r['source'],r['current'],r['if_ё']
            if 'ё' in source or current==target:
                continue
            i,p,s,src = db.execute(
                'select id,pos,s,src from words join records using(id) where cs=? and lt=? order by id,pos limit 1',
                (source,current)
            ).fetchone()
            seen = findings[source,current]
            matched = sum(n for (topic,proposal),n in seen.items() if proposal==target and target)
            status = 'proposal in review' if matched else 'other finding on this form' if seen else 'dictionary lead only'
            leads.append((source,current,r['letter_index'],target,r['occurrences'],status,r['evidence'],i,p,clipping(src,p,len(s))))
    save('undotted-yo-coverage.tsv',['source','current','letter_index','dictionary_candidate','occurrences','status','evidence','example','offset','example_context'],leads)


if __name__=='__main__':
    main()
