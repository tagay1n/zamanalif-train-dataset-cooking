"""Apply the four reviewed Tatar initialism bases across their attested forms."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_003580", 5, "КИЭП", "RL", None, "QİEP"),
    ("sent_003580", 0, "КИЭПка", "RL", "KİEPqa", "QİEPqa"),
    ("sent_003580", 38, "КИЭПның", "RL", None, "QİEPnıñ"),
    ("sent_011622", 10, "ККК", "RL", "kkk", "QKQ"),
    ("sent_000646", 13, "ЯАЖ", "U", None, "YAJ"),
    ("sent_002393", 38, "ЯАЖнең", "U", "YAAJneñ", "YAJneñ"),
    ("sent_000218", 25, "ЯАҖ", "N", None, "YAC"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
