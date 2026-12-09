"""Keep the borrowed stem of акция in two reviewed compounds."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


REVIEWED_FORMS = (
    ("sent_000522", 8, "фитнес-акцияләр", "RL", None, "fitnes-aksiälär"),
    ("sent_012755", 13, "онлайн-акциясендә", "RL", None, "onlayn-aksiäsendä"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
