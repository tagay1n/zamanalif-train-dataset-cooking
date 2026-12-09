"""Update the reviewed Орёл dative in the Group 34 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "11c0eda40681fb7f09cc2dc526aae2924e53b69c1120d6a75988470ae25d4220"


def corrected_spelling(word, before):
    if word == "орелга" and before == "orelga":
        return "oryolğa"
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
