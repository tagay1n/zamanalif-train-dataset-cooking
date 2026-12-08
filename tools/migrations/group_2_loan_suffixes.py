"""Update stored reviews for the approved §65 inflections in the Group 1 SQLite release."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

from tatar_preannotator.loan_suffixes import REDUCED_LOAN_INFLECTIONS

BATCH_SHA256 = "b2d32cd6dd270dc58e39acfec5e0743497fbf435266f7d3e17680fbb213d1b5a"


def corrected_spelling(word, before):
    components = word.split("-")
    if not any(part in REDUCED_LOAN_INFLECTIONS for part in components):
        return before
    return "-".join(
        REDUCED_LOAN_INFLECTIONS.get(part, spelling)
        for part, spelling in zip(components, before.split("-"), strict=True)
    )


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
