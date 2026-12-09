"""Store the Group 48 Russian adjective endings and the two contextual readings."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from tatar_preannotator.russian_endings import reviewed_russian_ending

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "127b17fb2600aa4bc789b823cb7f11493c66e451250cd1eaf899a2b9ceb6029b"
CONTEXTUAL = (
    ("sent_005504", 1, "Вожатые", "vojatıye"),
    ("sent_008631", 10, "ое", "oye"),
)


def record_contextual_endings(db):
    now = datetime.now(timezone.utc).isoformat()
    for sample, index, source, target in CONTEXTUAL:
        row = db.execute(
            "select tokens_json from preannotation_state where sample_id=?", (sample,)
        ).fetchone()
        tokens = json.loads(row[0]) if row else []
        if index >= len(tokens) or (tokens[index].get("text"), tokens[index].get("label")) != (source, "RL"):
            raise ValueError(f"Expected {source} at {sample}, token {index}.")

        existing = db.execute(
            "select normalized_word, zamanalif_dsl, origin from contextual_reviews "
            "where sample_id=? and token_index=?", (sample, index)
        ).fetchone()
        review = (source.lower(), target, "RL")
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
        path, reviewed_russian_ending, BATCH_SHA256, update_evidence=record_contextual_endings
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    apply(parser.parse_args().database)
