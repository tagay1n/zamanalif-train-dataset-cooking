"""Apply the approved Group 98 stem, compound and abbreviation readings."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


WORD_REVIEWS = (
    ("sent_001496", 7, "дугаланган", "N", "duğalanğan", "dugalanğan"),
    ("sent_001535", 36, "мәгьнәсе", "N", "mägnäse", "mäğnäse"),
    ("sent_003547", 11, "дугалы", "RL", "duğalı", "dugalı"),
    ("sent_003553", 23, "тувалылар", "N", "tuwalılar", "tuvalılar"),
    ("sent_005375", 6, "дуганы", "RL", "duğanı", "duganı"),
    ("sent_006011", 20, "дугасы", "N", "duğası", "dugası"),
    ("sent_006050", 14, "туваларда", "N", "tuwalarda", "tuvalarda"),
    ("sent_007477", 19, "игтибарга", "N", None, "iğtibarğa"),
    ("sent_007589", 24, "игтибарлы", "N", None, "iğtibarlı"),
    ("sent_009673", 21, "һинд-европа-лыларны", "U", "hind-evropa-lılarnı", "hind-yevropa-lılarnı"),
    ("sent_010264", 14, "мәгьнә", "N", "mägnä", "mäğnä"),
    ("sent_010264", 39, "мәгьнәне", "N", "mägnäne", "mäğnäne"),
    ("sent_011145", 21, "синодигына", "RL", "sinodiğına", "sinodigına"),
    ("sent_013128", 18, "гомумевропа", "U", "ğomumevropa", "ğomumyevropa"),
    ("sent_017655", 14, "һинд-европа", "U", "hind-evropa", "hind-yevropa"),
    ("sent_021797", 12, "игтибарын", "N", None, "iğtibarın"),
    ("sent_024967", 34, "игтибарны", "N", None, "iğtibarnı"),
    ("sent_026036", 4, "Покров-Урустамак", "RL", "pokrov-urustamak", "pokrov-urustamaq"),
    ("sent_029503", 17, "игтибар", "N", None, "iğtibar"),
)

CONTEXTUAL_REVIEWS = (
    ("sent_001284", 13, "ттгк", "N", None, "N", "TTĞQ"),
    ("sent_001284", 30, "ттгк", "N", None, "N", "TTĞQ"),
    ("sent_007635", 19, "юмр", "U", None, "N", "YMR"),
    ("sent_007635", 24, "юмр", "U", None, "N", "YMR"),
    ("sent_007635", 35, "юмр", "U", None, "N", "YMR"),
    ("sent_011018", 10, "юмр", "U", None, "N", "YMR"),
    ("sent_011018", 33, "юмр", "U", None, "N", "YMR"),
    ("sent_019215", 29, "ттгк", "RL", None, "N", "TTĞQ"),
    ("sent_022422", 24, "юмр", "RL", None, "N", "YMR"),
    ("sent_024172", 30, "юмр", "U", None, "N", "YMR"),
    ("sent_024172", 35, "юмрның", "U", None, "N", "YMRnıñ"),
)


def apply(path):
    return store_word_reviews(path, WORD_REVIEWS, contextual_reviews=CONTEXTUAL_REVIEWS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")
