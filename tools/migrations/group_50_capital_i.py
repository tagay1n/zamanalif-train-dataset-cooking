"""Apply the approved dotted capital İ spellings in Group 50."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "84a49aa0d5c4ff4d805455f1f71268ffe32f877b03d69c9746b5a5ebeb58258a"

REVIEWED_FORMS = {
    ("бабикова", "BABIKOVA"): "BABİKOVA",
    ("био-ямр", "BIO-YMR"): "BİO-YMR",
    ("в.и", "V.I"): "V.İ",
    ("в.и", "V.I."): "V.İ.",
    ("вейдлинг", "VEYDLING"): "VEYDLİNG",
    ("велика", "VELIKA"): "VELİKA",
    ("вниидад", "VNIIDAD"): "VNİİDAD",
    ("гиревканы", "GIREVKANI"): "GİREVKANI",
    ("гуллин", "GULLIN"): "GULLİN",
    ("ильеус", "Ilyeus"): "İlyeus",
    ("каи-лазер", "QAI-LAZER"): "QAİ-LAZER",
    ("какунин", "KAKUNIN"): "KAKUNİN",
    ("киэпка", "KIEPqa"): "KİEPqa",
    ("поветкин", "POVETKIN"): "POVETKİN",
    ("уфксит", "UFKSIT"): "UFKSİT",
    ("чепкас-ильмет", "Çepkas-Ilʼmet"): "Çepkas-İlmet",
}


def corrected_spelling(word, before):
    return REVIEWED_FORMS.get((word, before), before)


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
