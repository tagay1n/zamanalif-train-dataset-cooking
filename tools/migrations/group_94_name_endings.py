"""Keep v in the approved surname and patronymic endings."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


WORD_REVIEWS = (
    ("sent_001392", 25, "Шәрәф-Акҗитовадан", "U", None, "Şäräf-Aqcitovadan"),
    ("sent_005163", 6, "Шәрәф-Акҗитовага", "U", None, "Şäräf-Aqcitovağa"),
    ("sent_005163", 14, "Шәрәф-Сәгыйтованың", "U", None, "Şäräf-Säğıytovanıñ"),
    ("sent_017884", 14, "Ярми-Ярмөхәммәтовлардан", "U", None, "Yärmi-Yärmöxämmätovlardan"),
)

CONTEXTUAL_REVIEWS = (
    ("sent_000429", 2, "маратович", "N", "maratowiç", "N", "Maratoviç"),
    ("sent_000429", 5, "камилевич", "N", "qamilewiç", "N", "Qamileviç"),
    ("sent_000429", 8, "равилевна", "N", "rawilewna", "N", "Rawilevna"),
    ("sent_000429", 11, "маратовна", "N", "maratowna", "N", "Maratovna"),
    ("sent_000429", 14, "азатовна", "N", "azatowna", "N", "Azatovna"),
    ("sent_000429", 17, "фәритовна", "N", "färitowna", "N", "Färitovna"),
    ("sent_000429", 20, "маратовна", "N", "maratowna", "N", "Maratovna"),
    ("sent_000429", 23, "саматовна", "N", "samatowna", "N", "Samatovna"),
    ("sent_000485", 2, "рәшитовна", "N", "räşitowna", "N", "Räşitovna"),
    ("sent_000485", 24, "саматовна", "N", "samatowna", "N", "Samatovna"),
    ("sent_000793", 4, "таҗетдин-рахманкуловның", "N", None, "N", "Tacetdin-Raxmanqulovnıñ"),
    ("sent_001599", 21, "юнысовның", "N", None, "N", "Yunısovnıñ"),
    ("sent_001633", 6, "илгизовна", "N", "ilgizowna", "N", "İlgizovna"),
    ("sent_001633", 13, "ринатович", "N", "rinatowiç", "N", "Rinatoviç"),
    ("sent_001633", 20, "шамилевна", "N", "şamilewna", "N", "Şamilevna"),
    ("sent_001633", 27, "камилевна", "N", "qamilewna", "N", "Qamilevna"),
    ("sent_001633", 34, "равилевна", "N", "rawilewna", "N", "Rawilevna"),
    ("sent_001691", 20, "сули-ковичның", "RL", None, "RL", "Suli-koviçnıñ"),
    ("sent_002179", 7, "борһановларның", "N", None, "N", "Borhanovlarnıñ"),
    ("sent_002887", 15, "шинаси-ибраһимовның", "RL", None, "RL", "Şinasi-İbrahimovnıñ"),
    ("sent_002926", 25, "табовның", "N", None, "N", "Tabovnıñ"),
    ("sent_003006", 23, "вәлиева-сөләйманованың", "N", None, "N", "Wälieva-Söläymanovanıñ"),
    ("sent_003746", 21, "бухаринның-пятаковның", "RL", None, "RL", "Buxarinnıñ-Pyatakovnıñ"),
    ("sent_004509", 34, "туфан-кусиновның", "N", None, "N", "Tufan-Qusinovnıñ"),
    ("sent_004674", 6, "сөләймановалар", "N", "söläymanowalar", "N", "Söläymanovalar"),
    ("sent_004696", 24, "юнысовның", "N", None, "N", "Yunısovnıñ"),
    ("sent_004810", 2, "камилевна", "N", "qamilewna", "N", "Qamilevna"),
    ("sent_004810", 10, "рәшитовна", "N", "räşitowna", "N", "Räşitovna"),
    ("sent_004810", 18, "равилевич", "N", "rawilewiç", "N", "Rawileviç"),
    ("sent_004810", 26, "фәритович", "N", "färitowiç", "N", "Färitoviç"),
    ("sent_006174", 6, "моратовка", "N", None, "N", "Moratovqa"),
    ("sent_006431", 2, "азатович", "N", "azatowiç", "N", "Azatoviç"),
    ("sent_006431", 5, "фәритович", "N", "färitowiç", "N", "Färitoviç"),
    ("sent_006431", 36, "маратовна", "N", "maratowna", "N", "Maratovna"),
    ("sent_008113", 6, "юнысовның", "U", None, "N", "Yunısovnıñ"),
    ("sent_008113", 30, "юнысовның", "U", None, "N", "Yunısovnıñ"),
    ("sent_009091", 6, "гыйльфановлар", "N", None, "N", "Ğıylfanovlar"),
    ("sent_009552", 7, "мансуровның", "N", None, "N", "Mansurovnıñ"),
    ("sent_009672", 9, "рәшитович", "N", "räşitowiç", "N", "Räşitoviç"),
    ("sent_010260", 15, "арслановның", "N", None, "N", "Arslanovnıñ"),
    ("sent_010926", 13, "юнысовның", "N", None, "N", "Yunısovnıñ"),
    ("sent_011552", 7, "ахматованың", "N", None, "N", "Axmatovanıñ"),
    ("sent_011952", 33, "абязовның", "N", None, "N", "Abyazovnıñ"),
    ("sent_016327", 37, "р.даутовның", "N", None, "N", "R.Dautovnıñ"),
    ("sent_016662", 5, "жаббаровның", "N", None, "N", "Jabbarovnıñ"),
    ("sent_017203", 1, "казыйхановның", "N", None, "N", "Qazıyxanovnıñ"),
    ("sent_017371", 6, "моратовка", "N", None, "N", "Moratovqa"),
    ("sent_020855", 4, "мансуровның", "N", None, "N", "Mansurovnıñ"),
    ("sent_021185", 6, "ахуновны", "N", None, "N", "Axunovnı"),
)


def apply(path):
    return store_word_reviews(path, WORD_REVIEWS, contextual_reviews=CONTEXTUAL_REVIEWS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")
