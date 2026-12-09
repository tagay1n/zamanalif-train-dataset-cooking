"""Apply the final approved hyphen spellings from the release audit."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


WORD_REVIEWS = (
    ("sent_002155", 6, "ноя-брендә", "RL", None, "noyä-brendä"),
    ("sent_005983", 26, "фи-дакарь", "N", "fi-daqar", "fi-dakär"),
    ("sent_007860", 18, "кон-трольгә", "RL", "kon-trolgä", "kon-trolʼgä"),
    ("sent_008064", 4, "респуб-ликакүләм", "U", None, "respub-likaküläm"),
    ("sent_012629", 24, "Со-ветының", "RL", None, "so-vetınıñ"),
    ("sent_012920", 23, "классификаци-яләү", "RL", "klassifikatsi-yäläw", "klassifikatsi-äläw"),
    ("sent_016690", 47, "кә-газьләр", "N", None, "qä-ğazlär"),
    ("sent_016798", 5, "җәм-гыятьнең", "N", None, "cäm-ğıyätneñ"),
    ("sent_027583", 28, "рево-люциянең", "RL", "revo-lyütsiäneñ", "revo-lyutsiäneñ"),
    ("sent_000268", 15, "Идел-Жаек", "N", "idel-jayık", "idel-jayıq"),
    ("sent_016188", 7, "Кай-шиның", "U", "qay-şinıñ", "kay-şinıñ"),
    ("sent_007512", 26, "артист-артисткаларыбызның", "RL", None, "artist-artistkalarıbıznıñ"),
    ("sent_003954", 8, "Таҗетдинов-Рах-манкуловның", "U", "tacetdinov-rax-mankulovnıñ", "tacetdinov-rax-manqulovnıñ"),
    ("sent_009970", 18, "профессор-преподавательләр", "RL", None, "professor-prepodavatelʼlär"),
    ("sent_009066", 27, "Карачай-Черкес", "U", "karaçay-çerkes", "qaraçay-çerkes"),
    ("sent_018139", 22, "Нурлат-Кузайкино", "U", "nurlat-quzaykino", "nurlat-kuzaykino"),
    ("sent_003961", 20, "БИО-ЯМР", "RL", "BİO-YMR", "BİO-YAMR"),
    ("sent_023315", 12, "батрак-ярлы", "U", "batrak-yarlı", "batraq-yarlı"),
    ("sent_015970", 35, "ширкать-кооперативлар", "U", "şirqat-kooperativlar", "şirkat-kooperativlar"),
)

# These readings depend on the passage. For 90-е the exporter supplies the
# numeric prefix from the source, so only the reading of е is stored.
CONTEXTUAL_REVIEWS = (
    ("sent_009271", 38, "ки-е-рен-ке-лек", "N", None, "N", "ki-ye-ren-ke-lek"),
    ("sent_001327", 15, "казан-кавказ", "U", None, "N", "Qazan-Kavkaz"),
    ("sent_004960", 17, "казан-кавказ", "N", None, "N", "Qazan-Kavkaz"),
    ("sent_002556", 28, "уразаев-кормаши", "U", None, "N", "Urazayev-Qormaşi"),
    ("sent_012754", 27, "уразаев-кормаши", "N", None, "N", "Urazayev-Qormaşi"),
    ("sent_005611", 32, "әл-казани", "N", None, "N", "äl-Qazani"),
    ("sent_007056", 9, "әл-казани", "N", None, "N", "äl-qazani"),
    ("sent_008324", 9, "е", "U", None, "RL", "ye"),
    ("sent_013773", 27, "ы-е", "N", None, "N", "ı-e"),
    ("sent_000567", 38, "ю-юк", "N", None, "N", "yu-yuq"),
    ("sent_000018", 3, "лөгат-е", "N", None, "N", "löğat-e"),
    ("sent_000018", 39, "лисан-е", "N", None, "N", "lisan-e"),
    ("sent_000018", 40, "гарәби-е", "N", None, "N", "ğaräbi-e"),
    ("sent_001042", 25, "мәкиини-ль", "N", None, "N", "mäkiini-l"),
)


def apply(path):
    return store_word_reviews(path, WORD_REVIEWS, contextual_reviews=CONTEXTUAL_REVIEWS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")
