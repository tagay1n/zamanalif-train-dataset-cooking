"""Preserve the reviewed loan stems in joined and hyphenated compounds."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


WORD_REVIEWS = (
    ("sent_000166", 23, "сендвич-панельләр", "RL", "sendviç-panellär", "sendviç-panelʼlär"),
    ("sent_000623", 40, "орден-медальләрнен", "RL", None, "orden-medalʼlärnen"),
    ("sent_000637", 8, "орден-медальләргә", "RL", None, "orden-medalʼlärgä"),
    ("sent_000662", 17, "эпизодлар-детальләр", "RL", None, "epizodlar-detalʼlär"),
    ("sent_002101", 0, "Политорган", "RL", None, "politorgan"),
    ("sent_002473", 27, "орден-медальләр", "RL", None, "orden-medalʼlär"),
    ("sent_002987", 2, "орден-медальләрен", "RL", None, "orden-medalʼlären"),
    ("sent_008364", 8, "министр-председательнең", "RL", None, "ministr-predsedatelʼneñ"),
    ("sent_008438", 6, "күренеш-детальләр", "U", None, "küreneş-detalʼlär"),
    ("sent_009451", 25, "конкурс-фестивальләрдә", "RL", "konkurs-festivallärdä", "konkurs-festivalʼlärdä"),
    ("sent_009560", 0, "Финорган", "RL", None, "Finorgan"),
    ("sent_009975", 7, "әкият-повестьлары", "U", "äkiät-povestları", "äkiät-povestʼları"),
    ("sent_011796", 22, "жанр-стильләрдә", "RL", None, "janr-stilʼlärdä"),
    ("sent_013985", 9, "жанр-стильләрендә", "RL", None, "janr-stilʼlärendä"),
    ("sent_017332", 18, "автохуҗалыкта", "N", "awtoxucalıqta", "avtoxucalıqta"),
    ("sent_023065", 25, "тикшерү-контрольдәге", "U", None, "tikşerü-kontrolʼdäge"),
    ("sent_023297", 29, "йөкләмәләр-поручительнең", "U", None, "yöklämälär-poruçitelʼneñ"),
)

CONTEXTUAL_REVIEWS = (
    ("sent_004129", 2, "автохуҗалык", "U", None, "N", "avtoxucalıq"),
    ("sent_005969", 44, "автохуҗалыклар", "U", None, "N", "avtoxucalıqlar"),
    ("sent_010546", 16, "автохуҗалыкны", "U", None, "N", "avtoxucalıqnı"),
    ("sent_016806", 16, "автохуҗалыкны", "U", None, "N", "avtoxucalıqnı"),
    ("sent_024375", 24, "автохуҗалыклары", "U", None, "N", "avtoxucalıqları"),
)


def apply(path):
    return store_word_reviews(path, WORD_REVIEWS, contextual_reviews=CONTEXTUAL_REVIEWS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")
