"""Apply the approved undotted-ё spellings to the Group 46 review database."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from tatar_preannotator.reviewed_yo import CONTEXTUAL_YO_READINGS, UNDOTTED_YO_READINGS

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "84aa1cd32b81140b8fbd1826a287bf6f518edb3c56c36dc1640f5e0f32eb01d3"


def corrected_spelling(word, before):
    return UNDOTTED_YO_READINGS.get((word, before), before)


def record_contextual_names(db):
    now = datetime.now(timezone.utc).isoformat()
    for (sample, index, source), target in CONTEXTUAL_YO_READINGS.items():
        row = db.execute(
            "select tokens_json from preannotation_state where sample_id=?", (sample,)
        ).fetchone()
        tokens = json.loads(row[0]) if row else []
        if index >= len(tokens) or tokens[index]["text"] != source or tokens[index]["label"] != "RL":
            raise ValueError(f"Expected {source} at {sample}, token {index}.")

        existing = db.execute(
            "select normalized_word, zamanalif_dsl, origin from contextual_reviews "
            "where sample_id=? and token_index=?", (sample, index)
        ).fetchone()
        review = (source.lower(), target.lower(), "RL")
        if existing is None:
            db.execute(
                "insert into contextual_reviews "
                "(sample_id, token_index, normalized_word, zamanalif_dsl, origin, updated_at) "
                "values (?, ?, ?, ?, ?, ?)", (sample, index, *review, now)
            )
        elif existing != review:
            raise ValueError(f"Conflicting contextual review at {sample}, token {index}.")


def apply(path):
    return apply_review_changes(
        path, corrected_spelling, BATCH_SHA256, update_evidence=record_contextual_names
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    apply(parser.parse_args().database)
