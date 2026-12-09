"""Update the reviewed зачёт spellings in the Group 22 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "6d5134805c4bc5ab8c8d2900924a63eca74f56f4b5daf678231d49c7c1a66078"


def corrected_spelling(word, before):
    if word.startswith("зачет") and before.startswith("zaçyot"):
        return "zaçot" + before[len("zaçyot"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
