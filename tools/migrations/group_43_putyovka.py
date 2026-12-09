"""Update the reviewed путёвка inflections in the Group 42 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "dbf116d225ab1e154f9ef94da8b6b36011f034aeda3fbf6b9217e2497da9b1c5"


def corrected_spelling(word, before):
    if word in ("путевкалар", "путевкасы") and before.startswith("putevka"):
        return "putyovka" + before[len("putevka"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
