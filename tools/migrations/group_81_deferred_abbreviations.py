"""Store the Group 81 abbreviation readings, including the Council of Europe in context."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_004433", 12, "ЕМСДНЫҢ", "U", None, "YEMSDNIÑ"),
    ("sent_017048", 21, "ЕМСДга", "RL", "EMSDğa", "YEMSDğa"),
    ("sent_010323", 15, "ТАИФ-НК", "U", "TAIF-NK", "TAİF-NK"),
    ("sent_017211", 32, "РОКка", "U", "ROKqa", "ROKka"),
    ("sent_020794", 13, "АВИА", "RL", "AVIA", "AVİA"),
    ("sent_021877", 8, "ВАМИН", "U", "VAMIN", "VAMİN"),
)


def apply(path):
    return store_word_reviews(
        path, REVIEWED_FORMS,
        contextual_reviews=(("sent_013883", 21, "ес", "RL", None, "RL", "YS"),),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")
