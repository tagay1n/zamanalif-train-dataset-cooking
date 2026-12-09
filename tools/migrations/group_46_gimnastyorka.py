"""Update the reviewed гимнастёрка spellings in the Group 45 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "9c7a1a73d24a95ed3bfe9f6c83c36e63c633afcb7ebc36a2a17f63539b36dd9f"


def corrected_spelling(word, before):
    if word in ("гимнастерка", "гимнастеркалы") and before.startswith("gimnasterka"):
        return "gimnastyorka" + before[len("gimnasterka"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
