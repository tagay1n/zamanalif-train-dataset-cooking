"""Store the Group 62 reviewed loan stems and the КПСС initialism."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# The previous spelling is None for words previously converted automatically.
REVIEWED_FORMS = (
    ("sent_022805", 31, "аңлатмалы-иллюстратив", "U", "añlatmalı-illyüstrativ", "añlatmalı-illyustrativ"),
    ("sent_005548", 10, "большевикларының-Коммунизм", "RL", "bolşewiklarınıñ-kommunizm", "bolʼşeviklarınıñ-kommunizm"),
    ("sent_013167", 33, "буын-большевикларның", "U", "buın-bolşewiklarnıñ", "buın-bolʼşeviklarnıñ"),
    ("sent_020694", 6, "лейборист-демагогларның", "RL", None, "leyborist-demagoglarnıñ"),
    ("sent_025435", 5, "оратор-КПССның", "RL", None, "orator-kpssnıñ"),
    ("sent_018263", 12, "партияче-меньшевикларның", "U", None, "partiäçe-menʼşeviklarnıñ"),
    ("sent_004662", 13, "рәсем-иллюстрацияләре", "U", None, "räsem-illyustratsiäläre"),
    ("sent_004983", 8, "тревога", "RL", "trevoğa", "trevoga"),
    ("sent_013998", 10, "төзүчесе-большевикка", "U", "tözüçese-bolşevikka", "tözüçese-bolʼşevikka"),
    ("sent_003377", 7, "әдәби-хореографик", "U", "ädäbi-xoreoğrafik", "ädäbi-xoreografik"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS, superseded_derivations=(("тревога", "тревогасы"),))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
