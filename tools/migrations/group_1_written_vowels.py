"""Apply the approved written-vowel reviews to a copy of the pre-audit SQLite release."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sqlite3

# normalized source stem, previously reviewed spelling, approved spelling
STEMS = (
    ("кәгаз", "qäğäz", "qäğaz"),
    ("кагаз", "qäğäz", "qağaz"),
    ("кагәз", "qäğäz", "qağäz"),
    ("фигыл", "fiğel", "fiğıl"),
    ("шигыр", "şiğer", "şiğır"),
    ("мәшгул", "mäşğül", "mäşğul"),
)
BATCH_SHA256 = "fbbe5f4cef3390f7ed46dd0cf11089fac4c8417b5a12b5678d0872353053aa9a"


def changes(db):
    batch = []
    queries = {
        "reviewed_words": "select normalized_word, zamanalif_dsl from reviewed_words order by normalized_word",
        "contextual_reviews": """select sample_id, token_index, normalized_word, zamanalif_dsl
                                 from contextual_reviews order by sample_id, token_index""",
    }
    for table, query in queries.items():
        for row in db.execute(query):
            word, before = row[-2:]
            after = before
            for source, old, new in STEMS:
                if source in word:
                    after = after.replace(old, new)
            if before != after:
                batch.append((table, *row, after))
    return batch


def apply(path):
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        batch = changes(db)
        if not batch:
            return 0
        signature = hashlib.sha256(json.dumps(batch, ensure_ascii=False).encode()).hexdigest()
        if signature != BATCH_SHA256:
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


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
