"""Update the reviewed report spellings in the Group 20 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "e349e9944039b83ec74f7600f31302f51b88777c9b800ffb43b7ee008162ae7a"


def corrected_spelling(word, before):
    if word.startswith("отчет"):
        for stem in ("otçet", "otçyot"):
            if before.startswith(stem):
                return "otçot" + before[len(stem):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
