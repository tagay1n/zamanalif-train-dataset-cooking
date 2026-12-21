"""Read-only linguistic checks for the privacy-reviewed 45k complement."""

from collections import Counter, defaultdict
from contextlib import closing
from functools import lru_cache
import json
import re
from .word_verify import TARGET
from pathlib import Path

from tatar_preannotator.corpus_index import CorpusResolver, fold
from tatar_preannotator.literal_projection import literal_source_view
from tatar_preannotator.training_export import _apply_source_case
from .latest_evidence import aligned_words, LIVE, META
from .word_evidence import (
    WORD,
    check,
    digest,
    expected,
    readonly,
    read_jsonl,
    write_jsonl,
)
from .word_verify import align

BASE = Path("data/complement-45k")
RUN = BASE / "inference"
OUT = BASE / "linguistic"
DB = Path("data/zamanalif.sqlite")
# The privacy manifest records the release before the six G26 target edits.
G26_RELEASE = {
    "8d58e9f9bf6d2c473e25b05ef3cfff6c5e5519ad084e724785b6f37493d75399":
        "c66c768b26c772cfaa8fa7d82cff65f6ffb437aebd617756b769fff768b3d874"
}
REPAIRS = {
    801: "Ällä plandağı sıyırlarnıñ baş sannarın kimettelärme, yäki, kiresençä, plandağıdan östämä baş sannarın kimettelärme, yäki, kiresençä, plandağıdan östämä baş sannarı buldırdılarmı?",
    4699: "Xäbärnamä uçrejdeniegä elektron dokument räweşendä yäisä yazma räweştä Qazan şähäre Başqarma komitetınıñ Mäğarif idaräsenä elektron dokument räweşendä kergän ğarizada kürsätelgän elektron poçta adresı buyınça yäisä Qazan şähäre Başqarma komitetınıñ Mäğarif idaräsenä kergän ğarizada kürsätelgän poçta adresı buyınça yazma räweştä cibärelä.",
}


def index():
    OUT.mkdir(exist_ok=True, mode=0o700)
    privacy = json.loads((BASE / "privacy/manifest.json").read_text())
    status = json.loads((RUN / "progress.json").read_text())
    check(
        status["finished"]
        and status["predictions_sha256"] == digest(RUN / "predictions.jsonl"),
        "Predictions changed",
    )
    check(
        digest(LIVE) in (privacy["baseline"], G26_RELEASE.get(privacy["baseline"]))
        and digest(RUN / "input.jsonl") == privacy["files"]["input.jsonl"],
        "Input changed",
    )
    check(
        privacy["pending"] == 0
        and privacy["files"]["input.jsonl"]
        == "ec07134e435d3a72b488a0be99b93fea6cb434898a4e2601be5fe6bb12b9c930"
        and status["predictions_sha256"]
        == "f916b83daf977749d7b8e1a449dea952efd0dbd4994dd5c6010cf936eb80cde8",
        "Sentence decisions are bound to the reviewed batch and model run",
    )
    predictions = list(read_jsonl(RUN / "predictions.jsonl"))
    check(len(predictions) == 6159, "Incomplete batch")
    wanted = {s.lower() for row in predictions for s in WORD.findall(row["cyrillic"])}
    readings = defaultdict(Counter)
    examples = {}
    for n, pair in enumerate(read_jsonl(LIVE), 1):
        for _, surface, target in aligned_words(pair["cyrillic"], pair["zamanalif"]):
            w = surface.lower()
            if w in wanted:
                latin = fold("zamanalif", target)
                readings[w][latin] += 1
                examples.setdefault((w, latin), pair["id"])
    check(n == 38841 and "qızı20" not in readings["кызы"], "Evidence mismatch")
    print("Release indexed", n, len(wanted), flush=True)
    write_jsonl(
        OUT / "evidence.jsonl",
        (
            dict(
                word=w,
                readings=readings[w],
                examples={t: examples[w, t] for t in readings[w]},
            )
            for w in sorted(wanted)
        ),
    )
    policy = json.loads(META.read_text())["effective_policy"]
    with closing(readonly(DB)) as db:
        resolver = CorpusResolver(DB, db, policy)
        rule = lru_cache(None)(lambda s, v: expected(resolver, s, v))

        def scan():
            for i, (r, src) in enumerate(
                zip(predictions, read_jsonl(RUN / "input.jsonl"), strict=True), 1
            ):
                check(
                    r["id"] == f"complement_{i:06}"
                    and all(r[k] == v for k, v in src.items()),
                    "Input mismatch",
                )
                s = r["cyrillic"]
                view = literal_source_view(s)
                tokens = [
                    dict(start=m.start(), end=m.end(), surface=m[0])
                    for m in WORD.finditer(s)
                ]
                spans = align(s, tokens, r)
                if i in REPAIRS:
                    check(spans is None, "Unexpected repair")
                    spans = align(
                        s, tokens, dict(prediction=REPAIRS[i], has_eos=True, flags=[])
                    )
                check(spans is not None, f"Alignment {i}")
                for token, span in zip(tokens, spans, strict=True):
                    data = rule(token["surface"], view[token["start"] : token["end"]])
                    token.update(
                        model=span[0],
                        basis=data["basis"],
                        expected=data["expected"],
                        branches=data["branches"],
                    )
                yield dict(id=r["id"], source=s, tokens=tokens)
                if i % 1000 == 0:
                    print("Aligned", i, flush=True)

        write_jsonl(OUT / "tokens.jsonl", scan())
    (OUT / "snapshot.json").write_text(
        json.dumps(
            {
                str(f): digest(f)
                for f in [
                    DB,
                    LIVE,
                    META,
                    RUN / "predictions.jsonl",
                    OUT / "tokens.jsonl",
                    OUT / "evidence.jsonl",
                ]
            },
            indent=2,
        )
    )


# These choices apply only to the frozen occurrences below.
CHOICES = {}


def choose(slots, word, latin, why):
    for i in slots:
        check((i, word) not in CHOICES, "Duplicate decision")
        CHOICES[i, word] = (latin, why)


choose([41], "альфред", "Alʼfred", "Explicit list of foreign names")
choose(
    [815, 1525, 1668, 3107, 4442, 4684],
    "альфред",
    "Alfred",
    "G17 · Approved given name",
)
choose(
    [1488, 1616, 3539, 4654, 5422], "васил", "Wasil", "G18 · Approved Tatar given name"
)

# G20 applies to these personal names and anthem references only.
# French city and French personal names retain Marselʼ.
choose(
    [1126, 1315, 2027, 2894, 2999, 3310, 3312, 3819, 4015, 5009, 5091, 5912],
    "марсель",
    "Marsel",
    "G20 · Tatar personal name",
)
choose(
    [301, 622, 3780], "марсельнең", "Marselneñ", "G20 · Genitive of Tatar personal name"
)
choose([372, 2758], "марсельеза", "Marselʼyeza", "G20 · French anthem")

choose([762, 1518, 2895, 3546, 3877], "сария", "Sariä", "G21 · Tatar personal name")

for word, latin, slots in [
    ("соловьевка", "Solovyovka", [89, 1731]),
    ("хафизовка", "Xafizovka", [1558]),
    ("матвеевка", "Matveyevka", [1242, 5592]),
    ("федоровка", "Fyodorovka", [1239, 3415, 4775]),
    ("николаевка", "Nikolayevka", [1988, 2350, 4437, 5269]),
    ("андреевка", "Andreyevka", [1973, 3606, 5501]),
    ("васильевка", "Vasilʼyevka", [347, 2016, 3087, 5609]),
    ("чернышевка", "Çernışovka", [562, 1294, 3180, 3782, 5104]),
    ("коноваловка", "Konovalovka", [4437]),
    ("латышовка", "Latışovka", [2857]),
]:
    choose(slots, word, latin, "Settlement or administrative unit")
choose([365, 2038, 4281], "хафизовка", "Xafizovqa", "Person in the dative")
choose(
    [331, 961, 1680, 2458, 2823, 4550],
    "ростовка",
    "Rostovqa",
    "Destination Rostov in the dative",
)
choose([1081, 2692], "кфу", "KFU", "Municipal services centre")
choose([4807, 5952], "кфу", "QFU", "University in Kazan")
choose([19], "ра", "PA", "Segment PA maps to QK")
choose([417], "р", "P", "Intersection of AB with the line PT")
choose([417, 2533, 3195, 4450, 6105], "ас", "AC", "Geometry endpoints")
choose([417, 1391, 2237, 4450, 5243, 6105], "вс", "BC", "Geometry endpoints")
choose([444, 1391], "ос", "OC", "Geometry endpoints")
choose([3090], "ц", "TS", "G29 · Letter name")
choose([3090], "щ", "ŞÇ", "G29 · Letter name")
choose([3090], "в", "V", "G29 · Letter name")
choose([3090], "ё", "YO", "G29 · Letter name")
choose([135, 599], "рак", "rak", "Disease, compare sent_006042")
choose([1155], "рак", "raq", "Apparent detached suffix, check source")
choose([14, 2850, 3480, 5917], "чук", "Çuk", "Character name")
choose([5454], "сок", "sok", "Juice")
choose([1329, 5096], "кура", "Kura", "River")
choose([5161], "куба", "Kuba", "Country")
choose([1530], "куба", "quba", "Verb in паника куба")
choose([2622], "казаклар", "qazaqlar", "Kazakhs")
choose([2622], "казак", "Qazaq", "Kazakh Uplands")
choose([1371, 4980], "кола", "Kola", "Peninsula")
choose([5511], "акты", "aqtı", "Water flowed")
choose([1830], "акты", "aqtı", "People swept away by water")
choose([5437], "диван", "divan", "Furniture")
choose([2923], "диваны", "divanı", "Furniture")
choose([2478], "диваннар", "Divannar", "Furniture")
choose([3218, 3259], "диван", "diwan", "Court or council")
choose(
    [231, 788, 1497, 2054, 2373, 4181, 5203],
    "болгариясе",
    "Bolğariäse",
    "Volga Bulgaria",
)
choose([926, 3006, 4716], "болгария", "Bolğariä", "Title about Volga Bulgaria")
choose([249, 703, 2509], "ермакның", "Yermaknıñ", "Historical person")
choose([1396, 2125, 4467, 5330], "ермакның", "yırmaqnıñ", "Channel or dictionary headword")
choose([75, 1677, 1714], "ярмөхәммәт", "Yarmöxämmät", "J04 · Yar + Möxämmät")
choose([134], "кариб", "Qarib", "J04 · Qarib Xäyrullin")
choose([148], "давыдов", "Davıdov", "J04 · Axo Davıdov")
choose([1645], "камилла", "Kamilla", "J04 · Given name with double л")
choose([5147], "алялетдин", "Aläletdin", "J04 · Tatar name with ля")
choose([3795], "комсомолец", "Komsomolets", "J05 · Settlement name")
choose([5764], "яния", "Yaniä", "J05 · Ottoman Yanya")
choose([4557], "язык", "Yazık", "Russian book title")
choose([4027], "авар", "avar", "Ethnonym")
choose([587, 1625, 2957, 3991], "тайга", "tayga", "Forest")
choose([52, 697, 4020, 5301], "шок", "şoq", "Sound imitation in шак та шок")
choose([761, 5476], "колыма", "qolıma", "Possessive form of кол")
choose([5325], "октябрьдә", "Oktyabrʼdä", "Historical event")
choose([4471], "октябрьгә", "Oktyabrʼgä", "Anniversary of the October Revolution")
choose([271], "октябрьлылар", "oktyabrʼlılar", "Collective designation")
choose([2993], "октябрь", "Oktäbr", "Calendar month")
choose([599, 3420], "октябрьдә", "Oktäbrdä", "Calendar month")
choose([132, 3343, 5863], "октябрьда", "oktäbrda", "Calendar month")
choose([180, 593, 2481, 2741, 5362], "октябрьнең", "oktäbrneñ", "Calendar month")
choose([4359], "октябрьнең", "Oktäbrneñ", "Personified calendar month")
choose([220], "октябрьдагы", "Oktäbrdağı", "October 1905")
choose([2029, 6124], "октябрьдагы", "Oktäbrdağı", "Month of the general strike")
choose([3226], "карале", "Qarale", "Imperative")
choose([2376], "козырегы", "kozıryogı", "Visor, omitted ё")
choose([3098], "вил", "Vil", "Given name")
choose([4157], "йога", "yoğa", "Infection spreads, verb")
choose([5244], "целлюлоза", "Sellyuloza", "Integrated loan")
choose([2900], "семеновка", "Semyonovqa", "G22 · Speaker receiving the floor")
choose(
    [4128], "орловка", "Orlovka", "G22 · Communications endpoint calling itself Орловка"
)
choose([4372], "киевка", "Kievqa", "G22 · Travel destination in the dative")
choose([2151], "кәйумарс", "Käyumars", "G23 · Persian given name")
choose([3219], "тарик", "Tariq", "G23 · Arabic Ṭāriq ibn Shihāb")
choose([770], "мәдияр", "Mädiar", "J04 · Back suffixes in the novel")
choose([2278], "вильдан", "Wildan", "G23 · Same stem as Wildanov")
choose([4420], "гәмилә", "ğämilä", "G23 · Verb in Arabic quotation")
choose([4996], "мәгъдән", "Mäğdän", "G23 · Given name")
choose([5206], "вильданов", "Wildanov", "G23 · Family name")
choose([5751], "гәбделкәрим", "Ğäbdelkärim", "G23 · Given name")
choose([451], "яэҗүҗ-мәэҗүҗ", "yäʼcüc-mäʼcüc", "G24 · Hamza in both names")
choose([1546], "мөәссәсәләре", "möʼässäsäläre", "G24 · Hamza in мөәссәсә")
choose([2297], "нәгбүду", "näğbüdu", "G24 · Arabic quotation")
choose([2297], "нәрҗүү", "närcüü", "G24 · Long vowel in Arabic quotation")
choose([2547], "коръән-е", "Qorʼän-e", "G24 · Preserve linking vowel")
choose([2554], "бидгать", "bidğat", "G24 · Same stem as bidğatlär")
choose([2822], "расүүлүһ", "rasüülüh", "G24 · Long vowel in Arabic quotation")
choose([4435], "бәраәте", "bäraʼäte", "G24 · Hamza in бәраәт")
choose([5803], "әстәгфироллааһә", "Ästäğfirollaahä", "G24 · Arabic quotation")
choose([5803], "әстәгфиролләәһә", "ästäğfirolläähä", "G24 · Arabic quotation")
choose([5803], "әстәгфироллаһә", "ästäğfirollahä", "G24 · Arabic quotation")
choose([54], "неандерталецлар", "neandertaleslar", "G25 · Stem-final ц")
choose([107], "ополченецлар", "opolçeneslar", "G25 · Stem-final ц")
choose([289], "үздисциплина", "üzdissiplina", "G25 · Preserve dissiplina")
choose([836], "санэпидстанцияләр", "sanepidstansiälär", "G25 · Preserve stansiä")
choose([4477], "гелиоцентрик", "geliosentrik", "G25 · Component-initial ц")
choose([5257], "инъекцияләр", "inyeksiälär", "G25 · Postconsonantal ц")
choose(
    [78, 1092, 1741, 4005, 6153],
    "большие",
    "Bolʼşiye",
    "G26 · Preserve -iye in Большие Ключи",
)
choose(
    [935, 1597, 5572],
    "вятские",
    "Vyatskiye",
    "G26 · Preserve -iye in Вятские Поляны",
)
choose([131, 1410, 4277], "го", "GO", "G27 · Гражданская оборона")
choose([131, 1410, 4277], "гтх", "ĞTX", "G27 · Гадәттән тыш хәлләр")
choose([3624], "ттокитк", "TTOQİTK", "G27 · Qabul and küzätçelek")
choose([70], "алачык", "alaçıq", "G28 · Same stem as alaçıqqa")
choose([389], "танык", "tanıq", "G28 · Witness, same stem as tanıqlıq")
choose([5189], "җыерчык", "cıyırçıq", "G28 · Same stem as cıyırçıqlı")
choose([30, 1505, 2762, 3939, 4408], "наклонение", "nakloneniye", "Russian gloss of төркемчә")
choose([873], "ое", "oye", "Russian adjective ending in большое")
choose([195], "освобождение", "Osvobojdenie", "Mixed name with союзы")
choose([1336], "доброволец", "dobrovolets", "Russian name Красный доброволец")
choose([4958], "собрания", "sobraniä", "Tatar construction собрания ясап")
choose([588, 2322, 3591], "петрдан", "Pyotrdan", "Given name Пётр with ablative ending")
choose([714], "петрда", "Pyotrda", "Given name Пётр with locative ending")
choose([1381], "петрнын", "Pyotrnın", "Given name Пётр with printed final н")
choose([2276], "петрлар", "Pyotrlar", "Пётр and companions")
choose([4350], "подъем", "podyom", "Wake-up command подъём")
choose([4845], "пошел", "poşol", "Russian past tense пошёл")
choose([5977], "инженер-сапер", "injener-sapyor", "Military engineer сапёр")
choose([303, 946], "василович", "Wasiloviç", "Patronymic in Вагыйз Василович")
choose([305], "туганов", "Tuganov", "Director Aleksandr Tuganov")
choose([411], "яхин", "Yäxin", "Established spelling of the composer's surname")
choose([531], "давыдовка", "Dawıdovqa", "Änwär Dawıdov in the dative")
choose([966, 5947], "якуб", "Yakub", "Belarusian poet Yakub Kolas")
choose([1006, 4568], "гомер", "Gomer", "Homer in a list of poets")
choose([1066], "эмиль", "Emilʼ", "Émile Zola")
choose([3144], "гимади", "Ğimadi", "Historian Хәйри Гыймади with printed и")
choose([3496], "рафаэль", "Rafaelʼ", "Historian Stepanov")
choose([3671], "кудашев", "Qudaşev", "Prince in Сират күпере, compare sent_031343")
choose([5877], "микаил", "Mikail", "Archangel")
choose([409, 1342, 3273, 4478, 5196], "фриц", "fris", "Common noun for a German soldier")
choose([2724], "конвенция", "Konventsiya", "Russian name of the aircraft carrier")
choose([4849], "виктория", "Viktoriya", "Russian name of the collective farm")
choose([2896], "дворецны", "dvoresnı", "Palace")
choose([1267], "төнбоек", "Tönboyıq", "Personified water lily")
choose([1584], "ихтиляль", "İxtiläl", "Historical upheaval")
choose([1753], "әл-хәлик", "Äl-Xäliq", "Divine name")
choose([2444], "ямщик", "yamşçik", "Coachman")
choose([3859], "олау", "OLAU", "Town of Ohlau")
choose([5549], "эйлау", "Eylau", "Preußisch Eylau")
choose([6008], "отарка", "Otarka", "Village name")
choose([5328], "асфальтта", "asfalʼta", "Locative with overlapping т")
choose([2702], "у", "y", "Dependent variable in a linear function")
choose([3195], "ху", "xy", "Line label in a geometric construction")
choose([4357, 5208, 5813], "га", "ga", "Hectares")
choose([6060], "яс", "YS", "Яшьләр советы")
choose([445], "һәйәтенең", "häyʼäteneñ", "Genitive of һәйәте")
choose([1503], "ләихә", "läʼixä", "Draft proposal")
choose([1503], "ләихәгә", "läʼixägä", "Dative of the same draft proposal")
choose([4062], "мөтәәссир", "Mötäʼässir", "Hamza between the two printed vowels")
choose([4912], "жаиз", "jaʼiz", "Permissible, with printed ж")
choose([5294], "бәраә", "Bäraʼä", "Name of sura 9")
choose([748], "янгелденең", "Yangeldeneñ", "Genitive of the village name Янгелде")
choose([2297], "нәсгәә", "näsğää", "Qunut prayer نسعى")
choose([2297], "гәзәәбәк", "ğäzääbäk", "Qunut prayer عذابك")
choose([2321], "рәгаиб", "Räğaʼib", "Rajab observance رغائب")
choose([2511], "загел", "Zağel", "Arabic verb ضاع in the quotation")
choose([2822], "гәбдүһү", "ğäbdühü", "Testimony عبده")
choose([3221], "мәдаин", "Mädaʼin", "Sasanian capital المدائن")
choose([5803], "тәгәлә", "täğälä", "Divine epithet with printed ә")
choose([5803], "гәмдән", "ğämdän", "Prayer formula عمداً")
choose([5803], "хатаән", "xataʼän", "Hamza in the prayer formula")
choose([5803], "гәлә", "ğälä", "Initial ʿayn in the split word علانية")
choose([5803], "нияһ", "niyäh", "Consonantal glide in the second part of علانية")
choose([2334], "е", "e", "Vowel represented by е and э")
choose([3228, 3333, 5991], "е", "ye", "G29 · Letter in a spelling lesson")
choose([3228], "ё", "yo", "G29 · Letter name")
choose([3228], "ю", "yu", "G29 · Letter name")
choose([3228], "я", "ya", "G29 · Letter name")
choose([3333], "ю", "yu", "G29 · Contrast with йү")

# Preserve the release's lexical exceptions when the generative rule disagrees.
REUSE = set(
    """алешин березово бинаән бреслау гәзаб дубенка журавлевны кельнише курса лавреневның левашево маневрда петр потемкин пәйгәмбәребезнең шлемин""".split()
)
RULE = set(
    """амигдалинны амигдалинның инсааааф караватыннан козырекларына козыреклы козырёк козырёклы кыямәт-дәһшәт кыямәт-мәхшәр стажер стажерлар стажер-фәләндер тётя чёртиклар шиһабетттин ясса-кишинев""".split()
)
# Keep suspected source defects out of pair approval. Original strings are frozen.
SOURCE = {
    64: "текэ / арасынная → текә / арасыннан",
    1155: "булуы рак may represent буларак. Check the original or replace.",
    1230: "операциялор → операцияләр",
    1379: "Check озер and прар against the source before interpreting them.",
    1507: "позициясена → позициясенә",
    2101: "Check the triple т in Шиһабетттин.",
    2362: "Check сөалеңнезне against the historical text.",
    2761: "Безнец → Безнең",
    2860: "фунцияләрен → функцияләрен",
    4238: "тюр-кологиядә → тюркологиядә",
    5068: "пар-тиядән → партиядән",
    5496: "Check whether еле represents елы.",
}

# One policy question can span many forms. Do not prescribe a single spelling
# across distinct referents when the context does not identify a pronunciation.
QUESTIONS = [
    (
        "флера",
        "Which people named Флера can be identified as Flyora? Keep unresolved people separate from confirmed examples.",
    ),
    (
        "алена",
        "Use Alyona for Russian given names printed Алена or preserve Alena without explicit ё?",
    ),
    (
        "маневр",
        "Unify manevr and manyovr across inflections? The release uses both stems.",
    ),
    (
        "курган",
        "Check kurgan for burial mounds versus qurğan. The release differs between singular and plural forms.",
    ),
    ("альфред", "Alfred or Alʼfred for the same given name?"),
    (
        "васил",
        "Check Wasil versus Vasil for the individual names Васил. Exclude Василий and Russian patronymics.",
    ),
    (
        "фомичев демин королев нефедов сухарев грачев",
        "Check omitted ё by surname and referent. Do not generalize to unrelated people.",
    ),
    (
        "марсель",
        "Check the final soft sign in Marsel and Marselʼ by referent and inflection.",
    ),
    ("сария", "Check Sariä versus Saria for personal names."),
    (
        "киевка орловка семеновка",
        "Check the dative versus locality interpretation. The two short responses lack enough identifying context.",
    ),
    (
        "вильдан гәбделкәрим мәдияр гәмилә кәйумарс тарик тамиян мәгъдән",
        "Review previously unseen names against attested family spellings.",
    ),
    (
        "бидгать бәраәте мөәссәсәләре әстәгфирол нәгбүду яэҗүҗ расүүлүһ нәрҗүү коръән-е",
        "Check hamza, vowel sequences and consonants in Arabic-derived forms.",
    ),
    (
        "неандерталец ополченец инъекция санэпидстанция гелиоцентрик үздисциплина",
        "Check s versus ts by loan family.",
    ),
    (
        "большие вятские",
        "Confirm Russian plural endings in place names embedded in Tatar.",
    ),
    (
        "гтх ттокитк",
        "Check expansion and initial consonants of administrative abbreviations.",
    ),
    (
        "танык алачык җыерчык",
        "Confirm regular native drafts without exact prior release examples.",
    ),
    (
        "letter_names",
        "Check selected isolated Cyrillic letter names in spelling lessons.",
    ),
]


# Keep occurrence approvals separate from inferred spelling recommendations.
APPROVED = {
    # Modern Tatar village spelling in Tatarica, Möslim district.
    3715: ("G23", [("Тамиян", "Тәмьян", "Tamian", "Tämyan")]),
    # G04 deliberately retains прар / prar.
    1379: ("G04", [("озер", "әзер", "ozer", "äzer")]),
    1155: (
        "G02",
        [
            ("актив, лидер", "актив лидер", "aktiv, lider", "aktiv lider"),
            ("булуы рак", "булуы белән", "buluı raq", "buluı belän"),
        ],
    ),
    64: (
        "G01",
        [
            ("текэ", "текә", "teke", "tekä"),
            ("арасынная", "арасыннан", "arasınnaya", "arasınnan"),
            ("Васил", "Васил", "Vasil", "Wasil"),
        ],
    ),
}


# Source repairs delegated by the maintainer. Record the evidence separately.
REVIEWED = {
    1230: (
        "G03",
        "операциялор",
        "операцияләр",
        "operatsiälor",
        "operatsiälär",
        "Plural ending, 32 release examples",
    ),
    1507: (
        "G05",
        "позициясена",
        "позициясенә",
        "pozitsiäsena",
        "pozitsiäsenä",
        "Possessive dative, six release examples",
    ),
    2101: (
        "G06",
        "Шиһабетттин",
        "Шиһабетдин",
        "Şihabetttin",
        "Şihabetdin",
        "The preceding sentence names the same person in the title",
    ),
    2362: (
        "G07",
        "сөалеңнезне",
        "сөалеңезне",
        "söʼaleñnezne",
        "söʼaleñezne",
        "Remove intrusive н, keeping the historical ending as in китердеңез",
    ),
    2761: (
        "G08",
        "Безнец",
        "Безнең",
        "Beznets",
        "Bezneñ",
        "Possessive pronoun before район",
    ),
    2860: (
        "G09",
        "фунцияләрен",
        "функцияләрен",
        "funsiälären",
        "funksiälären",
        "Missing к, 45 release examples",
    ),
    4238: (
        "G10",
        "тюр-кологиядә",
        "тюркологиядә",
        "tyur-kologiädä",
        "tyurkologiädä",
        "Remove internal line break in the discipline name",
    ),
    5068: (
        "G11",
        "пар-тиядән",
        "партиядән",
        "par-tiädän",
        "partiädän",
        "Remove internal line break, 18 release examples",
    ),
    5496: (
        "G12",
        "еле",
        "әле",
        "yıle",
        "äle",
        "The preceding passage discusses the practice of printing prices, not publication years",
    ),
}


def apply_approval(i, uid, source, target, changes, attention):
    if i in REVIEWED:
        group, old, new, latin, corrected, reason = REVIEWED[i]
        edits = [(old, new, latin, corrected)]
    else:
        group, edits = APPROVED[i]
        reason = "Approved pair edit"
    for old, new, latin, corrected in edits:
        check(
            source.count(old) == 1 and target.count(latin) == 1,
            f"Approval drift at {uid}",
        )
        source = source.replace(old, new)
        target = target.replace(latin, corrected)
        changes.append(
            dict(
                id=uid,
                group=group,
                reason=reason,
                source_before=old,
                source_after=new,
                before=latin,
                after=corrected,
            )
        )
        for item in attention:
            if item["id"] == uid and item["surface"] in old.split():
                pos = old.split().index(item["surface"])
                item.update(
                    draft=corrected.split()[pos],
                    working_surface=new.split()[pos],
                    decision=f"{group} · {reason}",
                )
    tokens = [dict(start=m.start(), end=m.end()) for m in WORD.finditer(source)]
    check(
        align(source, tokens, dict(prediction=target, flags=[], has_eos=True))
        is not None,
        uid,
    )
    return source, target


# G19 decisions are occurrence-specific. For example, an unrelated street
# cannot safely inherit the pronunciation of an academician's surname.
for slots, word, latin, reason in [
    (
        [477, 1500, 2076, 5233],
        "королев",
        "Korolyov",
        "Space programme or Akademik Korolyov Street, compare sent_019930 and sent_031650",
    ),
    (
        [390, 1039, 1800, 2675, 5145, 5409],
        "королева",
        "koroleva",
        "Queen, not a surname",
    ),
    ([471, 1750, 3677, 4917], "все", "vsyo", "Russian и всё meaning that is all"),
    (
        [429, 2359],
        "маркерлар",
        "markyorlar",
        "Agricultural implements, compare sent_007929",
    ),
    ([685], "маркерлар", "markerlar", "Coloured pens, compare sent_029549"),
    (
        [3926, 5592],
        "буденный",
        "Budyonnıy",
        "Namesake of a collective farm or district",
    ),
    (
        [891],
        "демин",
        "Dyomin",
        "Philosopher V. Demin in adjacent text, compare sent_004682",
    ),
    (
        [3315],
        "нефедов",
        "Nefyodov",
        "Election official Andrey Nefyodov, compare sent_015838",
    ),
    (
        [1291, 2582, 3642, 4079, 4745],
        "поселение",
        "Poselenie",
        "Municipal term in a Tatar possessive construction",
    ),
    ([317], "сачеп", "saçep", "Quoted Tatar verb, no evidence of ё"),
]:
    choose(slots, word, latin, "G19 · " + reason)

# Occurrence-specific editorial decisions, not a rule for every bearer of a name.
G19P = [
    ([3178], "королев", "Korolyov"),
    ([421], "нефедов", "Nefyodov"),
    ([512, 2021, 4243], "чернышев", "Çernışov"),
    ([405, 1665], "фомичев", "Fomiçov"),
    ([3108], "грачев", "Graçov"),
    ([678], "сухарев", "Suxaryov"),
]
for slots, word, latin in G19P:
    choose(slots, word, latin, "G19P · Approved omitted ё")
choose([5402], "токарев", "Tokarev", "J02 · Preserve written е")
choose([3489], "ведерников", "Vedernikov", "J02 · Preserve written е")


def yo_inventory(pairs):
    """Include explicit ё, candidate restorations, and reviewed contrasts."""
    alternatives = set()
    for entry in read_jsonl(OUT / "evidence.jsonl"):
        if any("yo" in t or re.search("[çşj]o", t) for t in entry["readings"]):
            alternatives.add(entry["word"])
    inventory = defaultdict(list)
    ids = []
    for row in pairs:
        uid = row["id"]
        for s, t in zip(
            WORD.findall(row["cyrillic"]), TARGET.findall(row["zamanalif"]), strict=True
        ):
            w, latin = s.lower(), fold("zamanalif", t)
            if "ё" in w:
                for pos, ch in enumerate(w):
                    if ch == "ё":
                        after = pos > 0 and w[pos - 1] in "жшчщ"
                        check(
                            bool(re.search("[jşç]o", latin))
                            if after
                            else "yo" in latin,
                            f"Bad ё in {uid} {s}",
                        )
                kind = "Printed ё"
            elif (
                "е" in w
                and "йо" not in w
                and (
                    "yo" in latin
                    or (re.search("[жшчщ]е", w) and re.search("[çşj]o", latin))
                )
            ):
                kind = "Possible restored ё"
            elif (
                "е" in w
                and "йо" not in w
                and w != "шоссе"
                and (
                    w in alternatives
                    or w
                    in {
                        "токарев",
                        "сухарев",
                        "поселение",
                        "грачев",
                        "землемерга",
                        "сачеп",
                    }
                )
            ):
                kind = "Check е versus ё"
            else:
                continue
            inventory[kind, w, latin].append(uid[-6:])
            ids.append(uid)
    lines = [
        "# G19 · е and ё across the complement",
        "",
        "Each row groups a printed form and its current draft spelling. Printed ё and the approved names and manevr family are included for reference. Possible restorations are detected from the draft and previously attested readings. Nine G19P readings restore ё. J02 keeps е in Токарев and Ведерников.",
        "",
    ]
    for kind in ("Check е versus ё", "Possible restored ё", "Printed ё"):
        lines.extend(
            [
                "## " + kind,
                "",
                "| Source | Draft | Occurrences | Slots |",
                "|---|---|---:|---|",
            ]
        )
        for (k, w, t), numbers in sorted(inventory.items()):
            if k == kind:
                lines.append(f"| {w} | {t} | {len(numbers)} | {', '.join(numbers)} |")
        lines.append("")
    (OUT / "yo.md").write_text("\n".join(lines))
    return sorted(set(ids)), len(ids)


# Classify by meaning, including capitalized common nouns at sentence start.
KURGAN_PLACES = {
    226,
    824,
    829,
    971,
    1048,
    1053,
    1553,
    1910,
    2274,
    2310,
    4088,
    4294,
    4949,
    5251,
    5774,
    5868,
}
KURGAN_MOUNDS = {
    94,
    107,
    117,
    122,
    476,
    502,
    509,
    616,
    838,
    872,
    962,
    1100,
    1146,
    1271,
    1314,
    1340,
    1470,
    1537,
    1602,
    1737,
    1742,
    1785,
    1885,
    2261,
    2423,
    2446,
    2479,
    2942,
    3357,
    3752,
    3815,
    4043,
    4379,
    4413,
    4575,
    4687,
    4886,
    5488,
    5506,
    5738,
    5977,
}
KURGAN_CONTEXT = {
    194: ("курганны", "kurgannı", "Silage mound"),
    369: ("курганы", "qurğanı", "Kazan fortress"),
    490: ("курганнары", "kurgannarı", "Silage mounds"),
    524: ("курганда", "Qurğanda", "Kättä Qurğan in Uzbekistan"),
    653: ("курганы", "kurganı", "Silage mound"),
    906: ("курганны", "Kurgannı", "Horse name"),
    994: ("курганнан", "Qurğannan", "Kättä Qurğan in Uzbekistan"),
    1618: ("курганнары", "kurgannarı", "Silage mounds"),
    2137: ("курганны", "Kurgannı", "Silage mound"),
    2463: ("курганда", "Qurğanda", "Kättä Qurğan in Uzbekistan"),
    2971: ("курганнар", "kurgannar", "Silage mounds"),
    3971: ("курганны", "kurgannı", "Silage mound"),
    4451: ("курганда", "Qurğanda", "Kättä Qurğan in Uzbekistan"),
    5574: ("курган", "Qurğan", "Mound in verse"),
}
for slot, (word, latin, meaning) in KURGAN_CONTEXT.items():
    choose([slot], word, latin, "G16P · " + meaning)


def handoff(pairs, attention, changes, stats):
    by_id = {row["id"]: row for row in pairs}
    groups = []
    for i, reason in SOURCE.items():
        groups.append(dict(kind="source", question=reason, ids=[f"complement_{i:06}"]))
    for keys, question in QUESTIONS:
        hits = []
        for row in pairs:
            i = int(row["id"][-6:])
            ws = [w.lower() for w in WORD.findall(row["cyrillic"])]
            if keys == "letter_names":
                match = i in (3090, 3228, 3333, 5991)
            elif keys in {"васил", "танык алачык җыерчык", "киевка орловка семеновка"}:
                match = bool(set(keys.split()).intersection(ws))
            else:
                match = any(w.startswith(tuple(keys.split())) for w in ws)
            if match and not (keys == "васил" and i == 64):
                hits.append(row["id"])
        if hits:
            groups.append(dict(kind="spelling", question=question, ids=hits))
    check(len(groups) <= 100, "Review cap")
    for n, g in enumerate(groups, 1):
        g["group"] = f"G{n:02}"
    completed = {group for group, edits in APPROVED.values()}
    completed.update(
        {"G13", "G14", "G15", "G16", "G17", "G18", "G19", "G20", "G21", "G22",
         "G24", "G25", "G26", "G27", "G28", "G29", "G16P"}
    )
    ids = {
        int(uid[-6:]) for uid in next(g for g in groups if g["group"] == "G16")["ids"]
    }
    check(
        ids == KURGAN_PLACES | KURGAN_MOUNDS | set(KURGAN_CONTEXT)
        and len(ids) == len(KURGAN_PLACES) + len(KURGAN_MOUNDS) + len(KURGAN_CONTEXT),
        "G16 classification drift",
    )
    yo_ids, stats["yo_occurrences"] = yo_inventory(pairs)
    stats["yo_rows"] = len(yo_ids)
    approved_yo = {f"complement_{i:06}" for slots, _, _ in G19P for i in slots}
    check(len(approved_yo) == 9 and approved_yo <= set(yo_ids), "G19P scope drift")
    completed.add("G19P")
    stats["yo_pending"] = 0
    write_jsonl(OUT / "yo-pending.jsonl", [])
    (OUT / "yo-pending.md").write_text(
        "# G19P · No pending pronunciations\n\n"
        "Nine G19P readings restore ё. J02 keeps е in Токарев and Ведерников.\n"
    )
    repaired = {edit[0] for edit in REVIEWED.values()}
    stats["reviewed_source_groups"] = sorted(repaired)
    groups = [g for g in groups if g["group"] not in completed | repaired]
    stats["approved_groups"] = sorted(completed)
    write_jsonl(OUT / "groups.jsonl", groups)
    lines = [
        "# Grouped review",
        "",
        "Working drafts for full-pair review.",
        "",
    ]
    overview = [
        "# Linguistic review of the 45k complement",
        "",
        f"Compared {stats['words']:,} word positions in {len(pairs):,} sentences with the current release and the conversion rules. Proposed changes affect {stats['changed_rows']:,} sentences. Drafts align with their working Cyrillic text. Approved groups include {', '.join(sorted(completed))}. Nine additional source fixes are documented in the change log.",
        "",
        "The raw model and independent converter differed at "
        + str(stats["model_rule_disagreements"])
        + " comparable word positions. This excludes the two reconstructed sentences and words without a rule output. Disagreement counts cannot establish CER.",
        "",
        "G21 retains Saria for the SARIA brand in sent_002475 and Sariä for the five new personal names.",
        "",
        "## Repetition repairs",
        "",
        "000801 preserves both occurrences of the repeated clause. 004699 restores the distinct electronic and postal delivery instructions, including the final verb. Neither repair changes the source.",
        "",
        "## G19 · Approved е/ё policy",
        "",
        "Preserve explicit ё and restore omitted ё in established readings. Use o after ж, ш, ч and щ, and yo elsewhere. Distinguish meanings in context. [Conversion inventory](yo.md) · [G19P decisions](yo-pending.md)",
        "",
        "## Open decisions",
        "",
    ]
    if groups:
        overview.extend(["| Group | Rows | Question |", "|---|---:|---|"])
    else:
        overview.append("All grouped decisions are complete.")
        lines.append("All grouped decisions are complete.")
    for g in groups:
        anchor = g["group"].lower() + "--" + g["kind"]
        overview.append(
            f"| [{g['group']}](review.md#{anchor}) | {len(g['ids'])} | {g['question']} |"
        )
        lines.extend([f"## {g['group']} · {g['kind']}", "", g["question"], ""])
        for uid in g["ids"]:
            p = by_id[uid]
            lines.extend([f"**{uid}**", "", p["cyrillic"], "", p["zamanalif"], ""])
    (OUT / "review.md").write_text("\n".join(lines))
    overview.extend(
        [
            "",
            "## Files",
            "",
            "[Draft pairs](drafts.jsonl) · [Change log](corrections.jsonl) · [Token audit](attention.jsonl) · [Counts and checksums](report.json)",
            "",
            "These are proposals pending full pair review. The grouped questions prioritize areas of uncertainty. Agreement between a model and a rule can still hide errors. No release or database edits were made.",
        ]
    )
    (OUT / "report.md").write_text("\n".join(overview) + "\n")
    selected = {uid for g in groups for uid in g["ids"]}
    stats.update(
        groups=len(groups),
        grouped_rows=len(selected),
        source_holds=len(SOURCE.keys() - APPROVED.keys() - REVIEWED.keys()),
        attention_rows=len({r["id"] for r in attention}),
    )
    stats["reasons"] = Counter(c["reason"] for c in changes)
    stats["duplicate_drafts"] = len(pairs) - len({p["zamanalif"] for p in pairs})
    released = {p["zamanalif"] for p in read_jsonl(LIVE)}
    stats["target_matches_in_release"] = sum(p["zamanalif"] in released for p in pairs)
    stats["outputs"] = {
        f: digest(OUT / f)
        for f in (
            "drafts.jsonl",
            "corrections.jsonl",
            "groups.jsonl",
            "attention.jsonl",
            "review.md",
            "report.md",
            "yo.md",
            "yo-pending.md",
            "yo-pending.jsonl",
        )
    }
    (OUT / "report.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=2) + "\n"
    )


def propose(i, t, h):
    s = t["surface"]
    w = s.lower()
    v, m = t["expected"], t["model"]
    norm = fold("zamanalif", m)
    if (i, w) in CHOICES:
        val, reason = CHOICES[i, w]
        return _apply_source_case(s, val), reason
    if w.startswith("курган"):
        check(norm.startswith(("kurgan", "qurğan")), "Unexpected G16 stem")
        check(i in KURGAN_PLACES or i in KURGAN_MOUNDS, "Unclassified G16 occurrence")
        stem, meaning = (
            ("kurgan", "Place name")
            if i in KURGAN_PLACES
            else ("qurğan", "Mound or hill")
        )
        return _apply_source_case(s, stem + norm[6:]), "G16 · " + meaning
    if w.startswith("маневр"):
        check(norm.startswith(("manevr", "manyovr")), "Unexpected G15 stem")
        # Only the title «Хикмәтуллинның маневрда күргәннәре» restores ё.
        if w == "маневрда" and i in {302, 2008, 2764, 5959}:
            return _apply_source_case(s, "manyovrda"), "G15 · Story title"
        return _apply_source_case(s, norm.replace("manyovr", "manevr", 1)), "G15 · Ordinary маневр"
    if s in {"Алена", "Аленаны"}:
        check(m.startswith(("Alena", "Alyona")), "Unexpected G14 stem")
        return m.replace("Alena", "Alyona", 1), "G14 · Approved Alyona stem"
    if s.startswith("Флера"):
        check(m.startswith(("Flera", "Flyora")), "Unexpected G13 stem")
        return m.replace("Flera", "Flyora", 1), "G13 · Approved Flyora stem"
    if w.startswith("потемкин") and m.startswith("Potemkin"):
        return "Potyomkin" + m[len("Potemkin") :], "Potyomkin stem, six prior examples"
    if w.startswith("сөал") and norm.startswith("söal"):
        return m[:2] + "ʼ" + m[2:], "Hamza from söʼal"
    if w == "землемерга":
        return "zemlemerğa", "Russian stem землемер"
    if w == "йәүмил-кыямәти":
        return "yäwmil-qiämäti", "Retain qiämät stem"
    if w == "наган":
        return _apply_source_case(s, "nagan"), "Revolver, compare sent_030115"
    if w == "наклонение":
        return _apply_source_case(s, "naklonenie"), "Grammatical term in Tatar"
    if w in REUSE and len(h) == 1:
        return _apply_source_case(s, next(iter(h))), "Release exception"
    if w.startswith("октябрь"):
        return m, "Calendar or proper noun, preserve model provisionally"
    if w in RULE and v:
        return v, "Stem or character rule"
    if v and m != v and len(h) == 1 and fold("zamanalif", v) in h and norm not in h:
        return v, "Rule and release agree"
    return m, "Model retained"


def review():
    snapshot = json.loads((OUT / "snapshot.json").read_text())
    check(
        all(digest(Path(f)) == h for f, h in snapshot.items()), "Reindex changed inputs"
    )
    evidence = {x["word"]: x["readings"] for x in read_jsonl(OUT / "evidence.jsonl")}
    pairs, changes, attention = [], [], []
    seen = set()
    stats = Counter()
    for i, (row, pred) in enumerate(
        zip(
            read_jsonl(OUT / "tokens.jsonl"),
            read_jsonl(RUN / "predictions.jsonl"),
            strict=True,
        ),
        1,
    ):
        uid = row["id"]
        s = row["source"]
        cursor = 0
        parts = []
        if i in REPAIRS:
            changes.append(
                dict(
                    id=uid,
                    reason="Reconstructed against the Cyrillic clauses",
                    before=pred["prediction"],
                    after=REPAIRS[i],
                )
            )
        for j, t in enumerate(row["tokens"]):
            w = t["surface"].lower()
            h = evidence[w]
            val, why = propose(i, t, h)
            stats["words"] += 1
            if len(h) > 1:
                stats["multiple_readings"] += 1
            if i not in REPAIRS and t["expected"] and t["expected"] != t["model"]:
                stats["model_rule_disagreements"] += 1
            parts.extend([s[cursor : t["start"]], val])
            cursor = t["end"]
            if val != t["model"]:
                changes.append(
                    dict(
                        id=uid,
                        index=j,
                        surface=t["surface"],
                        before=t["model"],
                        after=val,
                        reason=why,
                    )
                )
            if (i, w) in CHOICES:
                seen.add((i, w))
            if (
                (i, w) in CHOICES
                or why.startswith(("G13", "G14", "G15", "G16"))
                or val != t["model"]
                or len(h) > 1
                or not t["expected"]
                or t["model"] != t["expected"]
                or (h and fold("zamanalif", val) not in h)
            ):
                attention.append(
                    dict(
                        id=uid,
                        index=j,
                        word=w,
                        surface=t["surface"],
                        model=None if i in REPAIRS else t["model"],
                        draft=val,
                        rule=t["expected"],
                        basis=t["basis"],
                        readings=h,
                        decision=why,
                    )
                )
        target = "".join(parts) + s[cursor:]
        aligned = align(
            s, row["tokens"], dict(prediction=target, flags=[], has_eos=True)
        )
        check(aligned is not None, uid)
        if i in APPROVED or i in REVIEWED:
            s, target = apply_approval(i, uid, s, target, changes, attention)
        pairs.append(dict(id=uid, cyrillic=s, zamanalif=target))
    check(seen == CHOICES.keys(), str(CHOICES.keys() - seen))
    check(len(pairs) == 6159, "Missing rows")
    stats.update(
        rows=len(pairs),
        changed_rows=len({r["id"] for r in changes}),
        edits=len(changes),
        attention=len(attention),
    )
    for name, rows in [
        ("drafts", pairs),
        ("corrections", changes),
        ("attention", attention),
    ]:
        write_jsonl(OUT / (name + ".jsonl"), rows)
    handoff(pairs, attention, changes, stats)
    print(dict(stats))


if __name__ == "__main__":
    index()
    review()
