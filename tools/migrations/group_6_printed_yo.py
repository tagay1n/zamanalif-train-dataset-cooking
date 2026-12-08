"""Update stored Russian spellings with ё after a sibilant in the Group 5 release."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "a78c7008757633a48131e68ab30f6745718537aa6e4e1ef255fe87721cd43f77"
SIBILANTS = {"ж": "j", "ч": "ç", "ш": "ş", "щ": "şç"}


def corrected_spelling(word, before):
    for source, target in SIBILANTS.items():
        if source + "ё" in word:
            return before.replace(target + "yo", target + "o", 1)
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
