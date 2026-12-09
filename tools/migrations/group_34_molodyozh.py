"""Update the reviewed молодёжь spelling in the Group 33 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "96ee9ee6ef3b7cde5c84491da7540538278547e973dd4e2f817f1872c9f7de39"


def corrected_spelling(word, before):
    if word == "молодежь" and before == "molodej":
        return "molodyoj"
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
