"""Store the Group 69 January variant spellings."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_018624", 6, "январендагыча", "RL", "yanvarendagıça", "yanvarendağıça"),
    ("sent_000941", 4, "гинварында", "RL", "ginvarında", "ğinwarında"),
    ("sent_019242", 11, "гыйнврыннан", "N", "ğıynwrınnan", "ğinwrınnan"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
