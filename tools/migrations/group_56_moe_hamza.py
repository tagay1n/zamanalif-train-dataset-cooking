"""Store the Group 56 hamza spellings for the reviewed мөә- loans."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3


# Each exact word form has an approved native occurrence in the corpus.
REVIEWED_FORMS = (
    ("sent_001115", 4, "мөәззине", "möʼäzzine"),
    ("sent_001913", 14, "мөәзин", "möʼäzin"),
    ("sent_006752", 6, "мөәзиннәр", "möʼäzinnär"),
    ("sent_021680", 34, "мөәзиннәрнең", "möʼäzinnärneñ"),
    ("sent_006548", 20, "мөәккәд", "möʼäkkäd"),
    ("sent_001804", 7, "мөәннәс", "möʼännäs"),
    ("sent_000398", 22, "мөәррих", "möʼärrix"),
    ("sent_005910", 23, "мөәррихләр", "möʼärrixlär"),
    ("sent_022601", 20, "мөәррихләрендә", "möʼärrixlärendä"),
    ("sent_006548", 9, "мөәссәсә", "möʼässäsä"),
    ("sent_004604", 34, "мөәссәсәләр", "möʼässäsälär"),
    ("sent_006260", 47, "мөәссәсәләрендә", "möʼässäsälärendä"),
)


def apply(path):
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        now = datetime.now(timezone.utc).isoformat()
        added = 0
        for sample, index, word, spelling in REVIEWED_FORMS:
            row = db.execute(
                "select tokens_json from preannotation_state where sample_id=?", (sample,)
            ).fetchone()
            tokens = json.loads(row[0]) if row else []
            if index >= len(tokens) or (tokens[index].get("text"), tokens[index].get("label")) != (word, "N"):
                raise ValueError(f"Expected {word} at {sample}, token {index}.")

            existing = db.execute(
                "select zamanalif_dsl, origin from reviewed_words where normalized_word=?", (word,)
            ).fetchone()
            if existing is None:
                db.execute(
                    "insert into reviewed_words (normalized_word, zamanalif_dsl, origin, updated_at) "
                    "values (?, ?, 'N', ?)", (word, spelling, now),
                )
                added += 1
            elif existing != (spelling, "N"):
                raise ValueError(f"Conflicting word review for {word}.")
        return added


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Added {apply(parser.parse_args().database)} word reviews.")
