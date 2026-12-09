"""Update the reviewed козырёк spellings in the Group 38 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "c6911394c972d850da11c84fdcfc2fdd8098bdd3ab9e487c8a204212c83db1cb"


def corrected_spelling(word, before):
    if word.startswith("козырек") and before.startswith("kozırek"):
        return "kozıryok" + before[len("kozırek"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
