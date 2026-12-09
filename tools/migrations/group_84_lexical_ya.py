"""Record the approved readings of кыямәт and киная in the corpus."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_001492", 36, "кинаяне", "N", None, "kinayäne"),
    ("sent_001928", 4, "кинаяләр", "N", None, "kinayälär"),
    ("sent_003239", 38, "кинаяләп", "N", None, "kinayäläp"),
    ("sent_005365", 17, "кинаяле", "N", None, "kinayäle"),
    ("sent_005938", 42, "киная", "N", None, "kinayä"),
    ("sent_017099", 7, "кинаяләрен", "N", None, "kinayälären"),
    ("sent_020995", 22, "кинаяләре", "N", None, "kinayäläre"),
    ("sent_000503", 6, "кыямәт", "N", "qıyämät", "qiämät"),
    ("sent_001424", 17, "Кыямәткә", "N", "qıyämätkä", "qiämätkä"),
    ("sent_009643", 33, "Кыямәттә", "N", "qıyämättä", "qiämättä"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
