"""Record reviewed soft signs, hamza and the Bashkir poet’s name."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes


REVIEWED_SPELLINGS = {
    ("аквильяновка", "akvilyanovqa"): "akvilʼyanovqa",
    ("вильямс", "vilyams"): "vilʼyams",
    ("вильямсларның", "vilyamslarnıñ"): "vilʼyamslarnıñ",
    ("вильямсның", "vilyamsnıñ"): "vilʼyamsnıñ",
    ("джульетта", "djulyetta"): "djulʼyetta",
    ("жюльен", "jyulyen"): "jyulʼyen",
    ("кавеньяк", "kavenyak"): "kavenʼyak",
    ("карльега", "karlyeğa"): "karlʼyeğa",
    ("киньябулатовның", "kinyabulatovnıñ"): "kinyäbulatovnıñ",
    ("клод-луигальен", "klod-luigalyen"): "klod-luigalʼyen",
    ("леруа-больедан", "lerua-bolyedan"): "lerua-bolʼyedan",
    ("льеж", "lyej"): "lʼyej",
    ("льежда", "lyejda"): "lʼyejda",
    ("льяшево", "lyaşevo"): "lʼyaşevo",
    ("мавәраэннәһер", "mawäraennäher"): "mawäraʼennäher",
    ("мавәраәннәһердә", "mawäraännäherdä"): "mawäraʼännäherdä",
    ("мартиньян-иванов", "martinyan-ivanov"): "martinʼyan-ivanov",
    ("мольерның", "molyernıñ"): "molʼyernıñ",
    ("мәвараэннәһердә", "mäwaraennäherdä"): "mäwaraʼennäherdä",
    ("мәвараэннәһәрдәге", "mäwaraennähärdäge"): "mäwaraʼennähärdäge",
    ("мәварәэ", "mäwaräe"): "mäwaräʼe",
    ("мәварәэннәһер", "mäwaräennäher"): "mäwaräʼennäher",
    ("мәварәэннәһердә", "mäwaräennäherdä"): "mäwaräʼennäherdä",
    ("сабельев", "sabelyev"): "sabelʼyev",
    ("срульевичны", "srulyeviçnı"): "srulʼyeviçnı",
    ("тольятти", "tolyatti"): "tolʼyatti",
    ("тольяттиның", "tolyattinıñ"): "tolʼyattinıñ",
}


def apply(path):
    return apply_review_changes(
        path,
        lambda word, before: REVIEWED_SPELLINGS.get((word, before), before),
        "429bcef8e062c164b279475184e7a33e17848f1ff94ecdd426238be0c70999e0",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} stored reviews.")
