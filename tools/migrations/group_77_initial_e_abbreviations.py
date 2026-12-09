"""Apply the initial Е readings in reviewed Russian abbreviations and Елазстрой."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_020087", 20, "ЕГИСТа", "U", "EGISTa", "YEGİSTa"),
    ("sent_003712", 32, "ЕГРН", "RL", "EGRN", "YEGRN"),
    ("sent_009523", 3, "ЕГРНда", "RL", "EGRNda", "YEGRNda"),
    ("sent_005431", 38, "ЕГРНнан", "RL", "EGRNnan", "YEGRNnan"),
    ("sent_003034", 1, "ЕГРП", "RL", "EGRP", "YEGRP"),
    ("sent_013163", 45, "ЕГРП-да", "RL", "EGRP-da", "YEGRP-da"),
    ("sent_023708", 10, "ЕГРП-дан", "RL", "EGRP-dan", "YEGRP-dan"),
    ("sent_003160", 39, "ЕГРПта", "RL", "EGRPta", "YEGRPta"),
    ("sent_012452", 36, "ЕГРПтан", "RL", "EGRPtan", "YEGRPtan"),
    ("sent_010895", 38, "ЕГРЮЛ", "RL", "EGRUL", "YEGRYUL"),
    ("sent_002719", 10, "ЕГРЮЛГА", "RL", "EGRULğa", "YEGRYULğa"),
    ("sent_003712", 39, "ЕГРЮЛдан", "RL", "EGRULdan", "YEGRYULdan"),
    ("sent_019909", 38, "ЕДВ", "RL", "yıdv", "YEDV"),
    ("sent_008524", 40, "ЕДДС", "RL", None, "YEDDS"),
    ("sent_026338", 31, "ЕДДСка", "RL", "eddsqa", "YEDDSqa"),
    ("sent_007388", 3, "Елазстрой", "RL", None, "yelazstroy"),
    ("sent_002439", 11, "ЕПГУ", "RL", "EPGU", "YEPGU"),
    ("sent_006063", 0, "ЕПГУда", "RL", "EPGUda", "YEPGUda"),
    ("sent_012666", 7, "ЕСИАга", "RL", "esiağa", "YESİAğa"),
)

CONTEXTUAL_REVIEWS = (
    ("sent_002137", 43, "еддска", "RL", "EDDSqa", "RL", "YEDDSqa"),
    ("sent_012666", 7, "есиага", "RL", "ESİAğa", "RL", "YESİAğa"),
    ("sent_017940", 11, "есиага", "RL", "ESİAğa", "RL", "YESİAğa"),
    ("sent_026338", 31, "еддска", "RL", "EDDSqa", "RL", "YEDDSqa"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS, contextual_reviews=CONTEXTUAL_REVIEWS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")
