"""Record the four approved dative readings of Грызловка in the Group 9 database."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3

OCCURRENCES = (
    ("sent_002680", 33),
    ("sent_011242", 32),
    ("sent_020759", 24),
    ("sent_029928", 31),
)


def apply(path):
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        now = datetime.now(timezone.utc).isoformat()
        for sample, index in OCCURRENCES:
            row = db.execute("select tokens_json from preannotation_state where sample_id=?", (sample,)).fetchone()
            tokens = json.loads(row[0]) if row else []
            if index >= len(tokens) or (tokens[index].get("text"), tokens[index].get("label")) != ("Грызловка", "RL"):
                raise ValueError(f"Expected Грызловка at {sample}, token {index}.")

            existing = db.execute("""select normalized_word, zamanalif_dsl, origin from contextual_reviews
                                     where sample_id=? and token_index=?""", (sample, index)).fetchone()
            review = ("грызловка", "grızlovqa", "RL")
            if existing is None:
                db.execute("""insert into contextual_reviews
                              (sample_id, token_index, normalized_word, zamanalif_dsl, origin, updated_at)
                              values (?, ?, ?, ?, ?, ?)""", (sample, index, *review, now))
            elif existing != review:
                raise ValueError(f"Conflicting contextual review at {sample}, token {index}.")
        return db.total_changes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Changed {apply(parser.parse_args().database)} stored reviews.")
