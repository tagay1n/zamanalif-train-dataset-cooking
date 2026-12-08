"""Record the reviewed reading of поселыгында in the Актүбә passage."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3

SAMPLE = "sent_016953"
TOKEN = 19
WORD = "поселыгында"
TARGET = "posyolıgında"


def apply(path):
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        row = db.execute("select tokens_json from preannotation_state where sample_id=?", (SAMPLE,)).fetchone()
        tokens = json.loads(row[0]) if row else []
        if TOKEN >= len(tokens) or (tokens[TOKEN].get("text"), tokens[TOKEN].get("label")) != (WORD, "RL"):
            raise ValueError(f"Expected {WORD} at {SAMPLE}, token {TOKEN}.")

        existing = db.execute("""select normalized_word, zamanalif_dsl, origin from contextual_reviews
                                 where sample_id=? and token_index=?""", (SAMPLE, TOKEN)).fetchone()
        if existing == (WORD, TARGET, "RL"):
            return 0
        if existing is not None:
            raise ValueError(f"Conflicting contextual review at {SAMPLE}, token {TOKEN}.")
        db.execute("""insert into contextual_reviews
                      (sample_id, token_index, normalized_word, zamanalif_dsl, origin, updated_at)
                      values (?, ?, ?, ?, 'RL', ?)""", (SAMPLE, TOKEN, WORD, TARGET, datetime.now(timezone.utc).isoformat()))
        return db.total_changes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Changed {apply(parser.parse_args().database)} stored reviews.")
