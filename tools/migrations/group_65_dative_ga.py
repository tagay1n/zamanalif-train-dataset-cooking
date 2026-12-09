"""Apply the approved Group 65 dative spellings."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "d33a806ae33ef69d057bceb36a894f1a8262488cfc17eb11cde2d0b2e1d082a5"

REVIEWED_FORMS = {
    ("агитаторларга-лекторларга", "agitatorlarga-lektorlarğa"): "agitatorlarğa-lektorlarğa",
    ("аннага", "annaga"): "annağa",
    ("ассрга", "assrga"): "assrğa",
    ("бюрога", "byuroga"): "byuroğa",
    ("венага", "venaga"): "venağa",
    ("газга", "gazga"): "gazğa",
    ("гарга", "garga"): "ğarğa",
    ("данга", "danga"): "danğa",
    ("енейга", "yeneyga"): "yeneyğa",
    ("июльга", "iyülga"): "iyülğa",
    ("курганга", "kurganga"): "kurganğa",
    ("м.га", "m.ga"): "m.ğa",
    ("мауга", "mauga"): "mauğa",
    ("метрга", "metrga"): "metrğa",
    ("наймга", "naymga"): "naymğa",
    ("пеняга", "penyaga"): "penyağa",
    ("расага", "rasaga"): "rasağa",
    ("эрага", "eraga"): "erağa",
    ("юмга", "yumga"): "yumğa",
    ("юфенга", "yufenga"): "yufenğa",
}


def corrected_spelling(word, before):
    return REVIEWED_FORMS.get((word, before), before)


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
