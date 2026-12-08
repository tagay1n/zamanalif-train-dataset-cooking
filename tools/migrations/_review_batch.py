"""Apply a fingerprinted batch of reviewed spellings in one SQLite transaction."""

from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
import sqlite3


def apply_review_changes(path, update_spelling, expected_sha256, *, update_evidence=None):
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        batch = []
        queries = {
            "reviewed_words": "select normalized_word, zamanalif_dsl from reviewed_words order by normalized_word",
            "contextual_reviews": """select sample_id, token_index, normalized_word, zamanalif_dsl
                                     from contextual_reviews order by sample_id, token_index""",
        }
        for table, query in queries.items():
            for row in db.execute(query):
                word, before = row[-2:]
                after = update_spelling(word, before)
                if after != before:
                    batch.append((table, *row, after))
        if update_evidence is not None:
            update_evidence(db)
        if not batch:
            return 0
        signature = hashlib.sha256(json.dumps(batch, ensure_ascii=False).encode()).hexdigest()
        if signature != expected_sha256:
            raise ValueError("Stored reviews differ from the approved batch. No changes were applied.")
        now = datetime.now(timezone.utc).isoformat()
        for table, *fields in batch:
            if table == "reviewed_words":
                word, before, after = fields
                result = db.execute("""update reviewed_words set zamanalif_dsl=?, updated_at=?
                    where normalized_word=? and zamanalif_dsl=?""", (after, now, word, before))
            else:
                sample, token, word, before, after = fields
                result = db.execute("""update contextual_reviews set zamanalif_dsl=?, updated_at=?
                    where sample_id=? and token_index=? and normalized_word=? and zamanalif_dsl=?""",
                    (after, now, sample, token, word, before))
            if result.rowcount != 1:
                raise ValueError("Could not locate the reviewed annotation.")
        return len(batch)
