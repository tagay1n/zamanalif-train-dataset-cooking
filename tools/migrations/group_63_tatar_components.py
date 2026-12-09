"""Store the Group 63 Tatar components in mixed-origin tokens."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_006831", 24, "гыйльми-публицистик", "U", "gıylʼmi-publitsistik", "ğıylmi-publitsistik"),
    ("sent_021588", 14, "заездлар-чыгу", "U", "zayezdlar-çıgu", "zayezdlar-çığu"),
    ("sent_003730", 24, "караш-феодаль", "U", "karaş-feodalʼ", "qaraş-feodalʼ"),
    ("sent_021493", 31, "машина-урынга", "U", "maşina-urınga", "maşina-urınğa"),
    ("sent_004481", 30, "уку-консультация", "U", "uku-konsulʼtatsiä", "uqu-konsulʼtatsiä"),
    ("sent_003492", 44, "чыгыш-презентацияләр", "U", "çıgış-prezentatsiälär", "çığış-prezentatsiälär"),
    ("sent_016984", 7, "Югары-Исет", "U", "yugarı-iset", "yuğarı-iset"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
