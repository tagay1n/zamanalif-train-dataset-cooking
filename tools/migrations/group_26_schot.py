"""Update the reviewed счёт spellings in the Group 25 database."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "d3c496de73c9a2dd8e543cfea4cc7a2e83bc22d4e24d0629008d1a483e5aac25"


def corrected_spelling(word, before):
    if word == "счеттагы" and before == "sçettagı":
        return "sçottağı"
    if word == "субсчетка" and before == "subsçyotqa":
        return "subsçotqa"
    if word.startswith("счет-фактура") and before.startswith("sçyot-"):
        return "sçot-" + before[len("sçyot-"):]
    return before


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
