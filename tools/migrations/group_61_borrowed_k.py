"""Store the Group 61 borrowed к spellings and the contextual dative конкурсантка."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# The previous spelling is None for words previously converted automatically.
REVIEWED_FORMS = (
    ("sent_028675", 18, "активның-партия", "RL", None, "aktivnıñ-partiä"),
    ("sent_002714", 9, "завод-фабрикаларның", "RL", "zavod-fabriqalarnıñ", "zavod-fabrikalarnıñ"),
    ("sent_007441", 15, "Империализм-капитализмның", "RL", None, "imperializm-kapitalizmnıñ"),
    ("sent_023352", 7, "коммуникацияләре-инженер-техник", "RL", None, "kommunikatsiäläre-injener-texnik"),
    ("sent_028339", 1, "Коррекцияләү-үстерү", "U", None, "korreksiäläw-üsterü"),
    ("sent_001775", 11, "ленинизм-марксизмның", "RL", None, "leninizm-marksizmnıñ"),
    ("sent_000529", 4, "микроб-бактерияләрне", "RL", None, "mikrob-bakteriälärne"),
    ("sent_011572", 19, "мәгълүмат-телекоммуникацияләр", "U", None, "mäğlümat-telekommunikatsiälär"),
    ("sent_015963", 5, "мәгълүмати-телекоммуникацияләр", "U", None, "mäğlümati-telekommunikatsiälär"),
    ("sent_009050", 23, "пресс-конференциядә", "RL", None, "press-konferensiädä"),
    ("sent_028702", 27, "таба-күпфункцияле", "U", None, "taba-küpfunksiäle"),
    ("sent_003385", 28, "улы-коммунистларның", "U", None, "ulı-kommunistlarnıñ"),
    ("sent_002462", 2, "фабрикаларның-Большая", "RL", "fabriqalarnıñ-bolʼşaya", "fabrikalarnıñ-bolʼşaya"),
    ("sent_009639", 21, "фәнни-дискуссияләр", "U", None, "fänni-diskussiälär"),
)


CONTEXTUAL_REVIEWS = (
    ("sent_004048", 2, "конкурсантка", "N", "qonqursantqa", "RL", "konkursantqa"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS, contextual_reviews=CONTEXTUAL_REVIEWS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")
