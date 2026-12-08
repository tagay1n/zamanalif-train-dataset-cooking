"""Update the reviewed actor-family spellings in the Group 14 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "7fb066f6498da8690f34c1a33deeeabf724b9ec39693d146f6064192ade7672e"


def corrected_spelling(word, before):
    if word.startswith("актер") and before.startswith("akter"):
        return "aktyor" + before[len("akter"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
