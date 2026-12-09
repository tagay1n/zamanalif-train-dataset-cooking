"""Store the four approved foreign-name spellings with separating льо and ньо."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_003366", 33, "Мундиньо", "U", "mundinyo", "mundinʼo"),
    ("sent_008285", 26, "Шильон", "RL", "şilyon", "şilʼon"),
    ("sent_013240", 8, "Михальовце", "RL", "Mixalyovtse", "Mixalʼovtse"),
    ("sent_022523", 19, "Мурильоның", "RL", "murilyonıñ", "murilʼonıñ"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
