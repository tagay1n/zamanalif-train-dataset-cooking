"""Apply the Group 49 possessive vowel readings to the review database."""

import argparse
from pathlib import Path

from tatar_preannotator.possessive_e import reviewed_possessive_e

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "0065199845a719af5799378f19bc58d5d80cfaf1eb4ba311ecb20ff89e5dc9a8"


def apply(path):
    return apply_review_changes(path, reviewed_possessive_e, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
