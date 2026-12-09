"""Keep g in the five approved borrowed stems."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


REVIEWED_FORMS = (
    ("sent_001140", 28, "Гармунчы", "RL", "ğarmunçı", "garmunçı"),
    ("sent_006730", 20, "гармунчыларыбыздан", "RL", "ğarmunçılarıbızdan", "garmunçılarıbızdan"),
    ("sent_014457", 5, "гармунчыны", "RL", "ğarmunçını", "garmunçını"),
    ("sent_005073", 14, "участогын", "RL", None, "uçastogın"),
    ("sent_008298", 29, "каторга", "RL", "katorğa", "katorga"),
    ("sent_013929", 12, "газчыларның", "N", "ğazçılarnıñ", "gazçılarnıñ"),
    ("sent_002231", 13, "значогын", "RL", None, "znaçogın"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
