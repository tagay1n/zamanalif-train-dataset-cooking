"""Record the two readings of КФУ in the reviewed university and centre passages."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3

OCCURRENCES = (
    ("sent_007687", 22, "U"),
    ("sent_010998", 31, "RL"),
    ("sent_010998", 35, "RL"),
    ("sent_013940", 22, "U"),
    ("sent_016683", 0, "RL"),
    ("sent_016822", 18, "RL"),
    ("sent_018419", 22, "U"),
    ("sent_018419", 27, "U"),
    ("sent_018768", 36, "RL"),
    ("sent_020557", 27, "RL"),
    ("sent_020802", 0, "RL"),
    ("sent_021074", 25, "U"),
    ("sent_021291", 0, "RL"),
    ("sent_022598", 4, "U"),
    ("sent_022715", 27, "U"),
    ("sent_023055", 0, "RL"),
    ("sent_023514", 0, "RL"),
    ("sent_023832", 23, "U"),
    ("sent_024953", 27, "U"),
    ("sent_025892", 34, "N"),
    ("sent_026696", 27, "U"),
    ("sent_026837", 0, "U"),
    ("sent_027869", 22, "U"),
    ("sent_028319", 0, "U"),
    ("sent_028441", 21, "U"),
    ("sent_029209", 0, "U"),
    ("sent_029353", 5, "U"),
    ("sent_029353", 6, "U"),
    ("sent_029673", 0, "RL"),
    ("sent_029984", 0, "RL"),
)


def apply(path):
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("begin immediate")
        now = datetime.now(timezone.utc).isoformat()
        if db.execute("select origin, zamanalif_dsl from reviewed_words where normalized_word='кфу'").fetchone() != ("RL", "qfu"):
            raise ValueError("Expected the bare university spelling QFU.")
        for word, before, after in (("кфуның", "kfunıñ", "qfunıñ"), ("кфуда", "kfuda", "qfuda")):
            existing = db.execute(
                "select origin, zamanalif_dsl from reviewed_words where normalized_word=?", (word,)
            ).fetchone()
            if existing == ("RL", after):
                continue
            if existing != ("RL", before):
                raise ValueError(f"Conflicting word review for {word}.")
            db.execute("update reviewed_words set zamanalif_dsl=?, updated_at=? where normalized_word=?",
                       (after, now, word))
        for sample, index, label in OCCURRENCES:
            row = db.execute("select tokens_json from preannotation_state where sample_id=?", (sample,)).fetchone()
            tokens = json.loads(row[0]) if row else []
            if index >= len(tokens) or (tokens[index].get("text"), tokens[index].get("label")) != ("КФУ", label):
                raise ValueError(f"Expected КФУ at {sample}, token {index}.")

            existing = db.execute("""select normalized_word, zamanalif_dsl, origin from contextual_reviews
                                     where sample_id=? and token_index=?""", (sample, index)).fetchone()
            review = ("кфу", "kfu", "RL")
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
