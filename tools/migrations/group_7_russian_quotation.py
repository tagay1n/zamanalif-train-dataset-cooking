"""Apply the three reviewed spellings in the Russian quotation in sent_000916."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3

SAMPLE = "sent_000916"
CONTEXTUAL = {28: ("самые", "samıye"), 31: ("легкими", "lyogkimi")}


def apply(path):
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        row = db.execute("select tokens_json from preannotation_state where sample_id=?", (SAMPLE,)).fetchone()
        tokens = json.loads(row[0]) if row else []
        for index, word in ((28, "самые"), (29, "тяжелые"), (31, "легкими")):
            if index >= len(tokens) or (tokens[index].get("text"), tokens[index].get("label")) != (word, "RL"):
                raise ValueError(f"Expected {word} at token {index} in {SAMPLE}.")

        now = datetime.now(timezone.utc).isoformat()
        stored = db.execute("select zamanalif_dsl, origin from reviewed_words where normalized_word='тяжелые'").fetchone()
        if stored not in (("tyajyolıye", "RL"), ("tyajolıye", "RL")):
            raise ValueError("Unexpected dictionary review for тяжелые.")
        db.execute("""update reviewed_words set zamanalif_dsl='tyajolıye', updated_at=?
                      where normalized_word='тяжелые' and zamanalif_dsl='tyajyolıye'""", (now,))

        for index, (word, target) in CONTEXTUAL.items():
            existing = db.execute("""select normalized_word, zamanalif_dsl, origin from contextual_reviews
                                     where sample_id=? and token_index=?""", (SAMPLE, index)).fetchone()
            if existing is None:
                db.execute("""insert into contextual_reviews
                              (sample_id, token_index, normalized_word, zamanalif_dsl, origin, updated_at)
                              values (?, ?, ?, ?, 'RL', ?)""", (SAMPLE, index, word, target, now))
            elif existing != (word, target, "RL"):
                raise ValueError(f"Conflicting contextual review for {word} at token {index}.")
        return db.total_changes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Changed {apply(parser.parse_args().database)} stored reviews.")
