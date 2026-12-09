"""Apply the approved established hamza spellings in Group 54."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "869e9fe9eed166763d48c21ca29d73b39df0fbcadf6775403fc2e8da215edfd1"

REVIEWED_FORMS = {
    ("мөэмин-мөэминә", "möʼmin-möeminä"): "möʼmin-möʼminä",
}


def corrected_spelling(word, before):
    return REVIEWED_FORMS.get((word, before), before)


def record_new_spellings(db):
    now = datetime.now(timezone.utc).isoformat()
    for sample, index, source, spelling, origin in (
        ("sent_018420", 34, "мәсәләләрдә", "mäsʼälälärdä", "N"),
        ("sent_022425", 25, "мәсәләләрен", "mäsʼälälären", "N"),
        ("sent_002770", 27, "мәсәләләрне", "mäsʼälälärne", "N"),
        ("sent_002770", 34, "мәсәләләрнең", "mäsʼälälärneñ", "N"),
        ("sent_018010", 3, "мәсәләсендәге", "mäsʼäläsendäge", "N"),
    ):
        row = db.execute(
            "select tokens_json from preannotation_state where sample_id=?", (sample,)
        ).fetchone()
        tokens = json.loads(row[0]) if row else []
        if index >= len(tokens) or (tokens[index].get("text"), tokens[index].get("label")) != (source, origin):
            raise ValueError(f"Expected {source} at {sample}, token {index}.")

        word = source.lower()
        existing = db.execute(
            "select zamanalif_dsl, origin from reviewed_words where normalized_word=?", (word,)
        ).fetchone()
        if existing is None:
            db.execute(
                "insert into reviewed_words (normalized_word, zamanalif_dsl, origin, updated_at) "
                "values (?, ?, ?, ?)", (word, spelling, origin, now),
            )
        elif existing != (spelling, origin):
            raise ValueError(f"Conflicting word review for {word}.")


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256, update_evidence=record_new_spellings)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    apply(parser.parse_args().database)
