"""Update the reviewed honour spelling in the Group 21 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "15c16f28a0bb29206aadee5847c3633c704513f571bedc6eb6c5d1b1056bd501"


def corrected_spelling(word, before):
    if word == "почетного" and before == "poçyotnogo":
        return "poçotnogo"
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
