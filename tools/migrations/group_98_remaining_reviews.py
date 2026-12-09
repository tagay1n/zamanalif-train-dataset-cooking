"""Apply the remaining approved Group 98 readings."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


WORD_REVIEWS = (
    ("sent_000435", 27, "механигы", "RL", "mexaniğı", "mexanigı"),
    ("sent_000995", 27, "тау-тайга", "U", "taw-tayğa", "taw-tayga"),
    ("sent_001295", 1, "альфонсның", "N", "alfonsnıñ", "alʼfonsnıñ"),
    ("sent_002008", 22, "чиркәүне", "RL", "çirkäüne", "çirkäwne"),
    ("sent_002047", 1, "инциативасы", "RL", "intsiativası", "insiativası"),
    ("sent_002248", 30, "наместнигына", "RL", "namestniğına", "namestnigına"),
    ("sent_002273", 2, "частьлә-ренең", "RL", None, "çastʼlä-reneñ"),
    ("sent_002848", 1, "коллега", "RL", "kolleğa", "kollega"),
    ("sent_003647", 15, "чиркәүләре", "RL", "çirkäüläre", "çirkäwläre"),
    ("sent_005358", 1, "чиркәүнең", "RL", "çirkäüneñ", "çirkäwneñ"),
    ("sent_005436", 5, "бомбардировщигын", "RL", "bombardirovşçiğın", "bombardirovşçigın"),
    ("sent_005948", 6, "юнь", "N", "yun", "yün"),
    ("sent_006125", 32, "гамь", "N", "ğäm", "ğam"),
    ("sent_007177", 5, "Сугышчы-интернационалистлар", "U", "sugışçı-internatsionalistlar", "suğışçı-internatsionalistlar"),
    ("sent_007863", 6, "план-картаның", "RL", None, "plan-kartanıñ"),
    ("sent_007883", 21, "цех-гильдияләр", "RL", None, "sex-gilʼdiälär"),
    ("sent_008150", 3, "Бакуны", "N", "baqunı", "bakunı"),
    ("sent_008384", 17, "чиркәүләренең", "RL", "çirkäüläreneñ", "çirkäwläreneñ"),
    ("sent_008523", 24, "руднигын", "RL", None, "rudnigın"),
    ("sent_008537", 9, "Тувада", "N", "tuwada", "tuvada"),
    ("sent_008823", 13, "чиркәүләребез", "RL", "çirkäülärebez", "çirkäwlärebez"),
    ("sent_009082", 35, "космонавт-сынаучысы", "U", "kosmonavt-sınauçısı", "kosmonavt-sınawçısı"),
    ("sent_009257", 4, "наркоҗинаять", "U", "narqocinayät", "narkocinayät"),
    ("sent_010255", 3, "фин-угырлар", "RL", "fin-ugırlar", "fin-uğırlar"),
    ("sent_010640", 28, "бакулы", "N", "baqulı", "bakulı"),
    ("sent_010995", 24, "кладка", "RL", "kladqa", "kladka"),
    ("sent_011270", 25, "механигын", "RL", None, "mexanigın"),
    ("sent_011719", 9, "Бакуның", "N", "baqunıñ", "bakunıñ"),
    ("sent_013148", 9, "вәисевчеләр", "N", "wäisewçelär", "wäisevçelär"),
    ("sent_013364", 9, "КХФ", "U", "KHF", "KXF"),
    ("sent_013510", 24, "Батенчукның", "N", "batençuqnıñ", "batençuknıñ"),
    ("sent_013893", 36, "гомумроссия", "RL", "gomumrossiä", "ğomumrossiä"),
    ("sent_013894", 4, "работнигын", "RL", None, "rabotnigın"),
    ("sent_014008", 11, "гомумсоциалистик", "U", "gomumsotsialistik", "ğomumsotsialistik"),
    ("sent_014047", 20, "гомумподстанция", "U", "gomumpodstansiä", "ğomumpodstansiä"),
    ("sent_014666", 5, "Бакудагы", "N", "baqudağı", "bakudağı"),
    ("sent_017918", 33, "тред-юнионнарының", "RL", None, "tred-yunionnarınıñ"),
    ("sent_021879", 34, "инциаторлары", "RL", "intsiatorları", "insiatorları"),
    ("sent_023001", 32, "летчигын", "RL", None, "lyotçigın"),
    ("sent_024476", 8, "начальнигын", "RL", "naçalʼniğın", "naçalʼnigın"),
    ("sent_025110", 10, "китап-альбомның", "U", None, "kitap-alʼbomnıñ"),
    ("sent_025523", 23, "бродяга", "RL", None, "brodyaga"),
    ("sent_028971", 23, "рес-публикаларның", "RL", None, "res-publikalarnıñ"),
)

CONTEXTUAL_REVIEWS = (
    ("sent_000633", 7, "ансамбльдә", "N", "ansambldä", "N", "ansamblʼdä"),
    ("sent_001148", 1, "кдэу", "U", None, "N", "QDEU"),
    ("sent_003854", 8, "чепкас-ильмет", "U", None, "N", "Çepqas-İlmet"),
    ("sent_003854", 18, "чепкас-ильмет", "U", None, "N", "Çepqas-İlmet"),
    ("sent_003854", 24, "чепкас-ильмет", "U", None, "N", "Çepqas-İlmet"),
    ("sent_005066", 16, "гөкһаәдп", "N", None, "N", "ĞÖKHAÄDP"),
    ("sent_005331", 17, "сәүбәнованың", "U", None, "RL", "Säwbänovanıñ"),
    ("sent_008671", 11, "гамь-фикерләрен", "N", None, "N", "ğam-fikerlären"),
    ("sent_010085", 6, "страхованиеләүгә", "RL", None, "RL", "straxovanieläwgä"),
    ("sent_010230", 36, "ориентлашканда", "RL", None, "RL", "orientlaşqanda"),
    ("sent_010629", 33, "тувадан", "U", None, "N", "Tuvadan"),
    ("sent_014394", 41, "страхованиеләүне", "RL", None, "RL", "straxovanieläwne"),
    ("sent_016746", 0, "баграж-никольский", "RL", None, "RL", "Bağraj-Nikolʼskiy"),
    ("sent_018841", 8, "багряж", "N", None, "N", "Bağryaj"),
    ("sent_019953", 8, "баграж-никольский", "RL", None, "RL", "Bağraj-Nikolʼskiy"),
    ("sent_020541", 33, "кдпиның", "U", None, "N", "QDPİnıñ"),
    ("sent_024274", 23, "кдпи", "RL", None, "RL", "QDPİ"),
    ("sent_025405", 8, "багряж", "RL", None, "N", "Bağryaj"),
)


def apply(path):
    return store_word_reviews(path, WORD_REVIEWS, contextual_reviews=CONTEXTUAL_REVIEWS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} reviews.")
