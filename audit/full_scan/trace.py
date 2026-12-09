"""Look up the winning review and derivation for occurrences flagged for origin review."""
from common import *
import json
from tatar_preannotator import training_export as ex

def main():
    db=checkpoint()
    source=sqlite3.connect(f'file:{ROOT}/data/zamanalif.sqlite?mode=ro&immutable=1',uri=True)
    words=dict((w,(o,d)) for w,o,d in source.execute('select normalized_word,origin,zamanalif_dsl from reviewed_words'))
    family=dict(source.execute('select normalized_word,source_word from reviewed_word_derivations'))
    compounds=dict(source.execute('select normalized_word,components_json from reviewed_word_compound_derivations'))
    ctx={(i,n):d for i,n,d in source.execute('select sample_id, token_index,zamanalif_dsl from contextual_reviews')}
    tokens={}
    out=[]
    with gzip.open(HERE/'findings.tsv.gz','rt') as f:
        for r in csv.DictReader(f,delimiter='\t'):
            if r['topic'] not in {'Origin / compound','Name origin','е/я reading','Written vowels elsewhere','Hamza known family','Printed capital И','Names','Dative of named person','Tatar suffix consonant','Russian -ые/-ое'}:continue
            i,p=r['sentence_id'],int(r['source_offset'])
            if i not in tokens:
                tokens[i]=json.loads(source.execute('select tokens_json from preannotation_state where sample_id=?',(i,)).fetchone()[0])
            k,=db.execute('select token from words where id=? and pos=?',(i,p)).fetchone()
            if k<0:continue
            tok=tokens[i][k]['text']; word=ex.normalize_word(tok)
            branches=ex.conversion_branches(word)
            auth=r['authority']
            item=ctx.get((i,k),'') if auth=='contextual' else words.get(word,('',''))[1] if auth=='dictionary' else ''
            state=branches.state
            if auth=='automatic' and state=='origin_independent':reason='Both automatic branches give the same suggestion for the annotated token.'
            elif auth=='dictionary':reason='Word-wide review supplied the spelling.'
            elif auth=='contextual':reason='Occurrence-specific review supplied the spelling.'
            else:reason='Branch or literal handling requires inspection.'
            components='; '.join(c['word']+' ('+c['status']+')' for c in json.loads(compounds.get(word,'[]')))
            out.append((i,p,r['topic'],r['source'],r['current'],r['proposal'],tok,r['annotation'],r['export_origin'],auth,item,family.get(word,''),components,state,reason))
    save('origin-trace.tsv',['id','offset','topic','source','current','proposal','whole_annotation_token','original_label','export_origin','authority','winning_stored_DSL','family_donor','stored_compound_derivation','branch_state','cause_evidence'],out)
if __name__=='__main__':main()
