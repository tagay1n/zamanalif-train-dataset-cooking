"""Apply the §40 spelling of гыйнвар to the reviewed Group 2 SQLite release."""

import argparse
import hashlib
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "252ffe2da304c93fa9e4f023121a741043a28e9ea31f32a24801382014da2cc6"
COMPOUND_EVIDENCE_SHA256 = "b2e0e4cf7a654eb9170040438aa9198973b00287d0477803c953576a82f9ba2d"


def corrected_spelling(word, before):
    if word.startswith("гыйнвар") and before.startswith("ğiynwar"):
        return "ğinwar" + before[len("ğiynwar"):]
    return before


def update_compound_evidence(db):
    # The month range stores its own component DSL and copies of its donor reviews.
    rows = db.execute("""select normalized_word, components_json from reviewed_word_compound_derivations
                         where instr(components_json, 'ğiynwar') > 0""").fetchall()
    for word, evidence in rows:
        if word != "гыйнвар-февраль" or hashlib.sha256(evidence.encode()).hexdigest() != COMPOUND_EVIDENCE_SHA256:
            raise ValueError(f"Unrecognized January compound evidence for {word}.")
        db.execute("""update reviewed_word_compound_derivations set components_json=?
                      where normalized_word=?""", (evidence.replace("ğiynwar", "ğinwar"), word))


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256, update_evidence=update_compound_evidence)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
