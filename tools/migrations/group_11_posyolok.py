"""Update the reviewed поселок and поселог spellings in the Group 10 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "3dfe255017cfd973678eee49d4d11f3c6bdf0efc38304449365107b47cfe48a5"


def corrected_spelling(word, before):
    for source, old in (("поселок", "poselok"), ("поселог", "poselog")):
        if word.startswith(source) and before.startswith(old):
            return "posyol" + before[len("posel"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
