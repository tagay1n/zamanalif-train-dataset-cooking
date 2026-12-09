"""Store the Group 64 possessed forms of Tatar -лык in loanwords."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import store_word_reviews
else:
    from _review_batch import store_word_reviews


# Each stored review is checked against its previous whole-token spelling.
REVIEWED_FORMS = (
    ("sent_026474", 13, "авторлыгындагы", "RL", "avtorlıgındağı", "avtorlığındağı"),
    ("sent_001285", 1, "агентлыгының", "RL", "agentlıgınıñ", "agentlığınıñ"),
    ("sent_008181", 31, "бернштейнчылыгының", "RL", "bernşteynçılıgınıñ", "bernşteynçılığınıñ"),
    ("sent_014442", 20, "гражданлыгында", "RL", "grajdanlıgında", "grajdanlığında"),
    ("sent_028611", 14, "гражданлыгының", "RL", "grajdanlıgınıñ", "grajdanlığınıñ"),
    ("sent_005441", 10, "закончалыгына", "RL", "zakonçalıgına", "zakonçalığına"),
    ("sent_009227", 9, "императорлыгына", "RL", "imperatorlıgına", "imperatorlığına"),
    ("sent_003252", 29, "интенсивлыгына", "RL", "intensivlıgına", "intensivlığına"),
    ("sent_001569", 33, "интенсивлыгыннан", "RL", "intensivlıgınnan", "intensivlığınnan"),
    ("sent_002812", 23, "командалыгында", "RL", "komandalıgında", "komandalığında"),
    ("sent_001892", 18, "министрлыгына", "RL", "ministrlıgına", "ministrlığına"),
    ("sent_004568", 5, "министрлыгында", "RL", "ministrlıgında", "ministrlığında"),
    ("sent_002023", 16, "министрлыгыннан", "RL", "ministrlıgınnan", "ministrlığınnan"),
    ("sent_001087", 20, "министрлыгының", "RL", "ministrlıgınıñ", "ministrlığınıñ"),
    ("sent_028038", 29, "министрлыгың", "RL", "ministrlıgıñ", "ministrlığıñ"),
)


def apply(path):
    return store_word_reviews(path, REVIEWED_FORMS)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Applied {apply(parser.parse_args().database)} word reviews.")
