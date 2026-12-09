"""Update the reviewed учёт spellings in the Group 23 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "ffea54f805ba08e2c2f8d4831e38bc99455ea6f6baa48c6d794c51a36085babc"


def corrected_spelling(word, before):
    if word == "учетка" and before == "uçyotqa":
        return "uçotqa"
    if word == "паспортаучетлы" and before == "pasportauçyotlı":
        return "pasportauçotlı"
    if word.startswith("учет") and before.startswith("uçet"):
        return "uçot" + before[len("uçet"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
