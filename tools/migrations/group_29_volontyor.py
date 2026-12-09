"""Update the reviewed волонтёр common-noun forms in the Group 28 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "00b2c9e143a132b22e345eb26b803c2311b73beea0b81d01b99e688470b295e7"


def corrected_spelling(word, before):
    if word.startswith(("волонтерлар", "волонтерлык")) and before.startswith("volonter"):
        return "volontyor" + before[len("volonter"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
