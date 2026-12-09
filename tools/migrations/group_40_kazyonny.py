"""Update the reviewed казённ- spellings in the Group 39 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "e35e283816e5399410b69f31df957dfcf15f7199a036bca17d505c78fa5a0be4"


def corrected_spelling(word, before):
    if word in ("казенный", "казенно-либераль") and before.startswith("kazenn"):
        return "kazyonn" + before[len("kazenn"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
