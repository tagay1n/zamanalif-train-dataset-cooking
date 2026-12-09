"""Mark separating ль and нь in the approved loans and borrowed names."""

import argparse
from pathlib import Path

if __package__:
    from ._review_batch import apply_review_changes
else:
    from _review_batch import apply_review_changes

BATCH_SHA256 = "5807668ce0552f18a64f464aa099cf525415b6e176d18e263e14ef648c310a05"

REVIEWED_SPELLINGS = {
    ("аксинья", "aksinya"): "aksinʼya",
    ("альянс", "alyans"): "alʼyans",
    ("ананьевич", "ananyeviç"): "ananʼyeviç",
    ("анатольевич", "anatolyeviç"): "anatolʼyeviç",
    ("анатольевичка", "anatolyeviçqa"): "anatolʼyeviçqa",
    ("анатольевичны", "anatolyeviçnı"): "anatolʼyeviçnı",
    ("анатольевна", "anatolyevna"): "anatolʼyevna",
    ("анатольевнага", "anatolyevnağa"): "anatolʼyevnağa",
    ("анатольевнаны", "anatolyevnanı"): "anatolʼyevnanı",
    ("ателье", "atelye"): "atelʼye",
    ("ательеда", "atelyeda"): "atelʼyeda",
    ("ательесы", "atelyesı"): "atelʼyesı",
    ("браконьерских", "brakonyerskix"): "brakonʼyerskix",
    ("в.и.ульянов-ленинның", "v.i.ulyanov-leninnıñ"): "v.i.ulʼyanov-leninnıñ",
    ("варенье", "varenye"): "varenʼye",
    ("васильев", "vasilyev"): "vasilʼyev",
    ("васильева", "vasilyeva"): "vasilʼyeva",
    ("васильеваны", "vasilyevanı"): "vasilʼyevanı",
    ("васильевич", "vasilyeviç"): "vasilʼyeviç",
    ("васильевич-коммунистларның", "vasilyeviç-kommunistlarnıñ"): "vasilʼyeviç-kommunistlarnıñ",
    ("васильевичка", "vasilyeviçqa"): "vasilʼyeviçqa",
    ("васильевичны", "vasilyeviçnı"): "vasilʼyeviçnı",
    ("васильевичның", "vasilyeviçnıñ"): "vasilʼyeviçnıñ",
    ("васильевка", "vasilyevka"): "vasilʼyevka",
    ("васильевка", "vasilyevqa"): "vasilʼyevqa",
    ("васильевкаавыл", "vasilyevkaawıl"): "vasilʼyevkaawıl",
    ("васильевкада", "vasilyevkada"): "vasilʼyevkada",
    ("васильевканы", "vasilyevkanı"): "vasilʼyevkanı",
    ("васильевна", "vasilyevna"): "vasilʼyevna",
    ("васильевнага", "vasilyevnağa"): "vasilʼyevnağa",
    ("васильевнаны", "vasilyevnanı"): "vasilʼyevnanı",
    ("васильевнаның", "vasilyevnanıñ"): "vasilʼyevnanıñ",
    ("васильевның", "vasilyevnıñ"): "vasilʼyevnıñ",
    ("васильево", "vasilyevo"): "vasilʼyevo",
    ("васильевскаяны", "vasilyevskayanı"): "vasilʼyevskayanı",
    ("васильевский", "vasilyevskiy"): "vasilʼyevskiy",
    ("вельяминов", "velyaminov"): "velʼyaminov",
    ("вельяминов-зернов", "velyaminov-zernov"): "velʼyaminov-zernov",
    ("витальевичны", "vitalyeviçnı"): "vitalʼyeviçnı",
    ("витальевна", "vitalyevna"): "vitalʼyevna",
    ("витальевнаны", "vitalyevnanı"): "vitalʼyevnanı",
    ("гуляньеләрдә", "gulyanyelärdä"): "gulyanʼyelärdä",
    ("евгеньев", "yevgenyev"): "yevgenʼyev",
    ("евгеньевич", "yevgenyeviç"): "yevgenʼyeviç",
    ("евгеньевичны", "yevgenyeviçnı"): "yevgenʼyeviçnı",
    ("евгеньевна", "yevgenyevna"): "yevgenʼyevna",
    ("евгеньевнага", "yevgenyevnağa"): "yevgenʼyevnağa",
    ("евгеньевнаны", "yevgenyevnanı"): "yevgenʼyevnanı",
    ("евгеньевнаның", "yevgenyevnanıñ"): "yevgenʼyevnanıñ",
    ("емельян", "yemelyan"): "yemelʼyan",
    ("емельянов", "yemelyanov"): "yemelʼyanov",
    ("емельянова", "yemelyanova"): "yemelʼyanova",
    ("ефросинья", "yefrosinya"): "yefrosinʼya",
    ("жалованье", "jalovanye"): "jalovanʼye",
    ("жалованьеларның", "jalovanyelarnıñ"): "jalovanʼyelarnıñ",
    ("забайкалье", "zabaykalye"): "zabaykalʼye",
    ("заказанья", "zakazanya"): "zakazanʼya",
    ("илья", "ilya"): "ilʼya",
    ("клинья", "klinya"): "klinʼya",
    ("краснополье", "krasnopolye"): "krasnopolʼye",
    ("краснопольены", "krasnopolyenı"): "krasnopolʼyenı",
    ("наталья", "natalya"): "natalʼya",
    ("натальяның", "natalyanıñ"): "natalʼyanıñ",
    ("пгтвасильево", "pgtvasilyevo"): "pgtvasilʼyevo",
    ("печенье", "peçenye"): "peçenʼye",
    ("савельев", "savelyev"): "savelʼyev",
    ("савельева", "savelyeva"): "savelʼyeva",
    ("савельевич", "savelyeviç"): "savelʼyeviç",
    ("савельевна", "savelyevna"): "savelʼyevna",
    ("савельевны", "savelyevnı"): "savelʼyevnı",
    ("ульян", "ulyan"): "ulʼyan",
    ("ульяна", "ulyana"): "ulʼyana",
    ("ульянково", "ulyankovo"): "ulʼyankovo",
    ("ульянов", "ulyanov"): "ulʼyanov",
    ("ульянов-ленин", "ulyanov-lenin"): "ulʼyanov-lenin",
    ("ульянова-елизарова", "ulyanova-yelizarova"): "ulʼyanova-yelizarova",
    ("ульяновка", "ulyanovka"): "ulʼyanovka",
    ("ульяновлар", "ulyanovlar"): "ulʼyanovlar",
    ("ульяновның", "ulyanovnıñ"): "ulʼyanovnıñ",
    ("ульяновск", "ulyanovsk"): "ulʼyanovsk",
    ("ульяновск-центральный", "ulyanovsk-tsentralʼnıy"): "ulʼyanovsk-tsentralʼnıy",
    ("ульяновски", "ulyanovski"): "ulʼyanovski",
    ("ульяновскида", "ulyanovskida"): "ulʼyanovskida",
    ("ульяновский", "ulyanovskiy"): "ulʼyanovskiy",
    ("ульяновскийга", "ulyanovskiyğa"): "ulʼyanovskiyğa",
    ("фельетон", "felyeton"): "felʼyeton",
    ("фельетоннар", "felyetonnar"): "felʼyetonnar",
    ("фельетонны", "felyetonnı"): "felʼyetonnı",
    ("фельетоны", "felyetonı"): "felʼyetonı",
    ("шифоньер", "şifonyer"): "şifonʼyer",
}


def corrected_spelling(word, before):
    return REVIEWED_SPELLINGS.get((word, before), before)


def apply(path):
    return apply_review_changes(path, corrected_spelling, BATCH_SHA256)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    print(f"Updated {apply(parser.parse_args().database)} stored reviews.")
