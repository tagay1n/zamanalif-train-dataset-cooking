"""Resolve the frozen short review in isolation using production token checks."""

import csv
from pathlib import Path
from tatar_preannotator.contextual_review import (
    ContextualReview,
    OccurrenceKey,
    validate_contextual_review,
)
from tatar_preannotator.word_export import normalize_word
from .export_gates import AUDIT, inspect, CorpusResolver, export, LIVE, META
from .word_evidence import (
    BASE,
    CURATED,
    SELECTED,
    WORD,
    check,
    read_jsonl,
)
from .word_verify import TARGET
from zamanalif_selector.short_text import BUCKETS, bucket, words

DB = Path("data/zamanalif.sqlite")
OUT = BASE / "phase7"
RESERVES = CURATED / "unused-reserve.jsonl"
PREDICTIONS = BASE / "inference/predictions.jsonl"
INPUTS = {
    SELECTED: "daadce2195e5da1716c73d19e6b20a52ebc6cbc649fe651500d8d684d48f271b",
    AUDIT: "7b1028d4eb7fa102b9202f6d349922d4858388293cfb07fe3f4ee84fec18b55f",
    LIVE: "8390cf0d7a9b2e59467ac91c1aa39c12cc0698388155bc9abadb12e3d84f0f55",
    META: "85bd7a960bb6354234bf20352e5cd5d1db4e8ef995515ae40f0e38b24cf2442f",
    RESERVES: "551f0197341243271a93ca6bf5a21495aa90a59eab5e819ae1e3b9e4f729c9d7",
    PREDICTIONS: "cf387930184eb2f80157dd8cb25e1b27b03fabec5e5dd597b27274491e7b2b8e",
}
# Literal changes are paired so a changed source can never inherit old offsets.
EDITS = {
    9407: [("гуу", "туу", "ğuu", "tuu")],
    2497: [("ПушКИН", "Пушкин", "PuşKİN", "Puşkin")],
    7313: [("универси еты", "университеты", "universi etı", "universitetı")],
    8522: [("каравыл ее", "каравыл өе", "qarawıl yeyo", "qarawıl öye")],
    1939: [
        ("кал дык ла ры", "калдыклары", "qal dıq la rı", "qaldıqları"),
        ("ку шы лып", "кушылып", "qu şı lıp", "quşılıp"),
        ("саф лы гын", "сафлыгын", "saf lı ğın", "saflığın"),
        ("югалт ты", "югалтты", "yuğalt tı", "yuğalttı"),
    ],
    # Previous line in Monocorpus 31411f3f... at 545783 has кыйласың704.
    7982: [("кый ласың", "кыйласың", "qıy lasıñ", "qıylasıñ")],
    # The following line in 949c17b7... at 468344 is about his children.
    1041: [
        ("бирган", "биргән", "birğan", "birgän"),
        ("елкан", "өлкән", "yılqan", "ölkän"),
    ],
    6663: [("потиҗәләр", "нәтиҗәләр", "poticälär", "näticälär")],
    3466: [("казандЫ", "казанды", "qazandı", "qazandı")],
    761: [("Кук", "Күк", "Kuk", "Kük")],
    7912: [("Кук", "Күк", "Kuk", "Kük")],
    1083: [("денья", "дөнья", "denya", "dönya")],
    # Short audit J17. Repair both sides and preserve surrounding text.
    81: [("санак", "саңак", "sanaq", "sañaq")],
    1832: [("тиран", "тирән", "tiran", "tirän")],
    # Editorial reconstruction from the 1949 Russian speech and Tatar parallels.
    2208: [
        ("кабызучыларның меню", "кабызучылар нәкъ менә", "qabızuçılarnıñ menyu", "qabızuçılar näq menä"),
        ("уңаю", "уңае", "uñayu", "uñayı"),
    ],
    2732: [("компьтер", "компьютер", "kompʼter", "kompyuter")],
    8543: [("пурга", "нурга", "purga", "nurğa")],
    8571: [("Брактан", "Ерактан", "Braktan", "Yıraqtan")],
}
TARGETS = {
    2816: ("Miyaw-miyaw", "Miaw-miaw"),
    # Short audit C01. Tatar datives, including the §58 exception for бак.
    511: ("Sivaşka", "Sivaşqa"),
    2889: ("tayga", "tayğa"),
    3407: ("Barnabka", "Barnabqa"),
    4931: ("baqqa", "bakka"),
    9003: ("Kroşka", "Kroşqa"),
    # Short audit C02. Native readings in these contexts, including split -рак.
    1720: ("matur rak", "matur raq"),
    2318: ("komnı", "qomnı"),
    4487: ("Kola", "Qola"),
    5745: ("şok", "şoq"),
    6282: ("kuba", "quba"),
    # Short audit C03. Undotted ё, with o after ж and ч.
    649: ("kozıregı", "kozıryogı"),
    3204: ("dirijyorlığında", "dirijorlığında"),
    3329: ("volonter", "volontyor"),
    11818: ("Flera", "Flyora"),  # sent_039574
    9751: ("nipoçem", "nipoçom"),
    # Short audit C04. Borrowed stems and names with k and g.
    912: ("Qap", "Kap"),
    1685: ("çinğaçğuqlar", "çingaçguklar"),
    1985: ("Çuq", "Çuk"),
    3158: ("Qayurnıñ", "Kayurnıñ"),
    6651: ("Şi-qay", "Şi-kay"),
    7731: ("Qot", "Kot"),
    # Short audit C05. Context distinguishes g and ğ.
    1787: ("dogadin", "doğadin"),
    5803: ("Bolgariäse", "Bolğariäse"),
    6657: ("Ğomernıñ", "Gomernıñ"),
    8096: ("oglannarı", "oğlannarı"),
    9804: ("İrğaş", "İrgaş"),
    # Short audit C06. Sufi initials and prayer formulas.
    1453: ("(ks)", "(qs)"),
    7465: ("gäläykä täwäkkältü üä gälää", "ğäläykä täwäkkältü üä ğälää"),
    7521: ("(ks)", "(qs)"),
    9219: ("kab qawsäyn", "qab qawsäyn"),
    # Short audit C07. Russian gloss and honorific, Tatar phrases and demonym.
    1214: ("Vyatskie", "Vyatskiye"),
    4269: ("Osvobojdeniye", "Osvobojdenie"),
    8125: ("siätelʼstvodan", "siyatelʼstvodan"),
    9887: ("kiyälelär", "kiälelär"),
    # Short audit C08. Geographic endings and foreign personal names.
    4473: ("Ufnaw", "Ufnau"),
    4869: ("Wasil İvanovskiy", "Vasil İvanovskiy"),
    4891: ("İngwar", "İngvar"),
    6621: ("Daxawdağı", "Daxaudağı"),
    8975: ("Yäüşirmä", "Yäwşirmä"),
    # Short audit C09. Hamza, calendar month and separating soft sign.
    3415: ("Oktyabrʼneñ", "Oktäbrneñ"),
    4383: ("izraillelär", "izrailʼlelär"),
    7980: ("manyaq", "manʼyak"),
    # Short audit C10. Gemstone and historical compound.
    1267: ("yaqut", "yakut"),
    8261: ("Yaqutnıñ yaqut", "Yaqutnıñ yakut"),
    8814: ("kolçura", "qolçura"),
    # Short audit C10b. Keep the same stem for table cells and party units.
    95: ("yäçeykaları", "yaçeykaları"),
    10714: ("yäçeykası", "yaçeykası"),  # sent_030969
    1420: ("yäçeykası", "yaçeykası"),
    5575: ("yäçeykaların", "yaçeykaların"),
    5890: (
        "yäçeykalar gabaritların üzgärtü, yäçeykalarda urnaşqan mäğlümatnı yäçeyka",
        "yaçeykalar gabaritların üzgärtü, yaçeykalarda urnaşqan mäğlümatnı yaçeyka",
    ),
    # Short audit C11. Personal names in context.
    457: ("Gölmäryam", "Gölmäryäm"),
    1343: ("Kudaşev", "Qudaşev"),
    2091: ("Xaliqov", "Xalikov"),
    5730: ("Tokaryovnıñ", "Tokarevnıñ"),
    # Short audit C12. Keep the printed single л in the technical context.
    326: ("kontrolyorı", "kontrolerı"),
    # Short audit J01. Compact -ie in mixed Tatar constructions.
    6335: ("sobraniye", "sobranie"),
    7999: ("predlojeniye", "predlojenie"),
    8323: ("upravleniye", "upravlenie"),
    # Short audit J02. Surname glide, possessive ending and initial е.
    695: ("Rastorguev", "Rastorguyev"),
    4981: ("sbruye", "sbruyı"),
    6323: ("Yeparxiä", "Yıparxiä"),
    # Short audit J03. Historical Arabic loans with medial hamza.
    510: ("xalaiklar", "xalaʼiqlar"),
    855: ("ğacaib wä ğaraib", "ğacaʼib wä ğaraʼib"),
    5492: ("ğacaib", "ğacaʼib"),
    6776: ("mail", "maʼil"),
    # Short audit J04. Row 2742 also retains the C09 correction to хаиз.
    2742: (
        "häyyäte häm din möğallimnäre nindi säläxiätläre xaiz",
        "häyʼäte häm din möğallimnäre nindi säläxiätläre xaʼiz",
    ),
    5259: ("häyätkä", "häyʼätkä"),
    # Short audit J05. Glides in names and the phonetic teaching method.
    3493: ("Näüşirwan", "Näwşirwan"),
    11902: ("Saur", "Sawr"),  # sent_033569, Mount Thawr
    5650: ("Gäühäriäneñ", "Gäwhäriäneñ"),
    5987: ("sautiä", "sawtiä"),
    # Short audit J06. Preserve the printed үв in the month name.
    7014: ("Şäwwäl", "Şäüwäl"),
    # Short audit J08. Preserve the written vowels in each reading.
    2235: ("Gunnarnıñ", "Ğunnarnıñ"),
    4779: ("Gäysä", "Ğäysä"),
    7094: ("därgäh", "därğäh"),
    # Short audit J09. Use the reading of the name in this passage.
    10297: ("Alʼfred", "Alfred"),  # sent_030108
    822: ("Alʼfred", "Alfred"),
    2006: ("Wäsil", "Väsil"),
    8320: ("Qamilla", "Kamilla"),
    # Short audit J10. Tatar and Kazakh surname stems in Tatar prose.
    1013: ("Divayev", "Diwayev"),
    2547: ("Kurmuşevlar", "Qurmuşevlar"),
    6949: ("İskakov", "İsqaqov"),
    8207: ("Abdrazyakovqa", "Abdrazäkovqa"),
    # Short audit J11. Евгений Николаевич in Гади кешеләр.
    1242: ("Qamışev", "Kamışev"),
    4717: ("Qamışev", "Kamışev"),
    # Short audit J12. Gagauz ensemble and Chuvash festival.
    1457: ("Düz awa", "Düz ava"),
    3155: ("Uyav", "Uyaw"),
    # Short audit J13. The city of Kabul, distinct from кабул итү.
    10151: ("Qabulda", "Kabulda"),  # sent_032320
    # Short audit J14. Staban and Esmar share the family name Tuek.
    9913: ("Tuyık", "Tuek"),
    # Short audit J15. Feast name, Russian rank and interjection, SI symbol.
    986: ("Poqraw", "Pokraw"),
    2004: ("kupes", "kupets"),
    7887: ("qarawl", "karaul"),
    9809: ("10 molʼ", "10 mol"),
    # Short audit J16. Preserve printed vowels and the k of нечкә, кирәк, шикәр.
    1794: ("neçqa", "neçka"),
    2419: ("kiraq", "kirak"),
    3559: ("neçqa", "neçka"),
    8796: ("şiqor", "şikor"),
}
EXCLUDE = {
    "uncertain transcription or name": {
        1587,
        1494,
        5998,
        8247,
        5116,
        1845,
        2944,
        2949,
        2084,
        9230,
        6126,
        3467,
        2030,
        1802,
        8492,
        127,
        5479,
        7001,
        6656,
        1055,
        5961,
        10529,
        2494,
        1450,
        775,
        9498,
        9800,
        4451,
        3245,
        2060,
        5641,
        5468,
        1342,
        2605,
    },
    "fragment or wrong language": {4528, 9593, 5086, 4917, 1110, 8326, 1403, 5754},
    "residual OCR or uncertain boundary": {1647, 3182, 5619, 7554, 6152, 4715},
    "unclear isolated reference or abbreviation": {
        5530,
        6105,
        686,
        6151,
        4430,
        5865,
        7527,
        7154,
        6844,
        1878,
        1598,
    },
    "uncertain historical or foreign reading": {
        724,
        2973,
        38,
        6834,
        4128,
        1853,
        7634,
        4127,
        8850,
        9072,
        7744,
        8226,
        8821,
        7138,
        8891,
        7407,
        789,
        3107,
    },
    "repeated passage": {4921, 1972, 7694, 8530, 7525, 1120, 5648},
}
REASONS = {n: k for k, ids in EXCLUDE.items() for n in ids}


def num(i):
    return int(i[6:])


def paired(n, s, t):
    for a, b, x, y in EDITS.get(n, []):
        check(s.count(a) == t.count(x) == 1, (n, a, x))
        s, t = s.replace(a, b), t.replace(x, y)
    if n in TARGETS:
        x, y = TARGETS[n]
        check(t.count(x) == 1, n)
        t = t.replace(x, y)
    return s, t


def retokenize(s, t):
    xs = list(WORD.finditer(s))
    ys = list(TARGET.finditer(t))
    check(WORD.sub("@", s) == TARGET.sub("@", t), (s, t))
    return [
        dict(
            index=i,
            start=x.start(),
            end=x.end(),
            surface=x[0],
            proposed=y[0],
            resolution=None,
            origin="U",
            branches={},
        )
        for i, (x, y) in enumerate(zip(xs, ys, strict=True))
    ]


def prepare(old):
    n = num(old["id"])
    s, t = paired(n, old["source"], old["proposed_target"])
    tokens = old["words"]
    if n in EDITS or n in TARGETS:
        tokens = retokenize(s, t)
        prior = {(w["surface"], w["proposed"]): w for w in old["words"]}
        for w in tokens:
            p = prior.get((w["surface"], w["proposed"]))
            if p:
                w.update(
                    branches=p["branches"],
                    origin=p["origin"],
                    resolution=p["resolution"],
                )
    return dict(
        id=old["id"],
        sample_id=old["sample_id"],
        source=s,
        proposed_source=s,
        proposed_target=t,
        disposition="draft",
        words=tokens,
    )


def approvals():
    result = {}
    path = Path(__file__).with_name("review") / "occurrences.psv"
    with path.open(encoding="utf-8") as file:
        for record in csv.DictReader(file, delimiter="|"):
            key = OccurrenceKey(record["sample_id"], int(record["token_index"]))
            check(key not in result, key)
            result[key] = (record["word"], record["reading"], record["origin"])
    return result


def review(row, resolver, remaining):
    sid = row["sample_id"]
    decisions = []
    actual = [w for w in row["words"] if w["surface"] != "XV"]
    for idx, w in enumerate(actual):
        s = w["surface"]
        key = OccurrenceKey(sid, idx)
        if key not in remaining:
            continue
        word, reading, origin = remaining.pop(key)
        check(normalize_word(s) == word, key)
        res = resolver.ordinary(s, w["origin"], w["resolution"] == "contextual_homonym")
        check(res.text != w["proposed"], ("redundant decision", key))
        validate_contextual_review(word, reading, origin)
        check(key not in resolver.context, key)
        resolver.context[key] = ContextualReview(sid, idx, word, reading, origin)
        decisions.append(
            dict(
                index=idx,
                surface=s,
                normalized_word=word,
                reading=reading,
                origin=origin,
                previous=res.text,
                reason=res.source,
            )
        )
    tokens, issues = inspect(row, resolver)
    return tokens, decisions, issues


# Eight source rejections and a ninth swap compensate for the changes in
# length of 1939 (18 -> 10) and 7982 (4 -> 3) after joining broken words.
FIXED = {
    4528: 10137,
    9593: 10036,
    5086: 10018,
    4917: 10039,
    1110: 10256,
    8326: 10897,
    1403: 10143,
    5754: 10324,
    5530: 10859,
}
CHOICES = [
    11511,
    11821,
    11957,
    10879,
    10744,
    11543,
    10195,
    10357,
    10119,
    10118,
    10152,
    10362,
    10410,
    10418,
    10442,
    10466,
    10519,
    10565,
    10654,
    10716,
    10852,
    10869,
    10902,
    10974,
    10077,
    10094,
    10217,
    10289,
    10375,
    10409,
    10411,
    10483,
    10520,
    10635,
    10717,
    10722,
    10759,
    10830,
    10853,
    10866,
    10870,
    10872,
    10884,
    10040,
    10070,
    10086,
    10087,
    10150,
    10176,
    10177,
    10179,
    10190,
    10204,
    10269,
    10282,
    10321,
    10395,
    10421,
    10434,
    10461,
    10531,
    10050,
    10053,
    10127,
    10182,
    10205,
    10223,
    10232,
    10260,
    10494,
    10511,
    10610,
    10724,
    10778,
    10898,
]


def replacements(selected, reserve):
    def group(r):
        return r["bucket"], r["category"]

    swaps = dict(FIXED)
    pool = list(CHOICES)
    for i in sorted(REASONS.keys() - swaps.keys()):
        key = group(selected[i])
        choice = next((k for k in pool if group(reserve[k]) == key), None)
        check(choice, ("missing", i, key))
        pool.remove(choice)
        swaps[i] = choice
    check(not pool and len(set(swaps.values())) == len(swaps), pool)
    return swaps


def reserve_row(old, entry, pred):
    s = entry["sentence"]
    check(s == pred["cyrillic"] and pred["has_eos"] and not pred["flags"], entry["id"])
    t = pred["prediction"]
    return dict(
        id=entry["id"],
        sample_id=old["sample_id"],
        source=s,
        proposed_source=s,
        proposed_target=t,
        disposition="draft",
        words=retokenize(s, t),
    )


def sources():
    selected = {num(r["id"]): r for r in read_jsonl(SELECTED)}
    reserve = {num(r["id"]): r for r in read_jsonl(RESERVES)}
    swaps = replacements(selected, reserve)
    preds = {
        num(r["id"]): r for r in read_jsonl(PREDICTIONS) if num(r["id"]) in reserve
    }
    for old in read_jsonl(AUDIT):
        n = num(old["id"])
        src = selected[n]
        check(
            src["sentence"] == old.get("original_source", old["source"])
            and old["sample_id"] == f"sent_{30000 + src['slot']:06}",
            n,
        )
        if n in swaps:
            src = reserve[swaps[n]]
            r = reserve_row(old, src, preds[swaps[n]])
        else:
            r = prepare(old)
        yield old, r, src


def resolve(db, conn):
    resolver = CorpusResolver(db, conn, export.parse_policy_overrides([])[0])
    remaining = approvals()
    results = []
    for old, r, src in sources():
        tokens, d, issues = review(r, resolver, remaining)
        n = num(old["id"])
        if n in REASONS:
            check(not d, ("reserve needs review", r["id"], d))
        check(not issues, (r["id"], issues))
        s = r["source"]
        count = len(words(s))
        label = "%d-%d" % BUCKETS[bucket(count)]
        results.append(
            dict(
                id=r["id"],
                sample_id=r["sample_id"],
                original_id=old["id"],
                batch=old["batch"],
                source=s,
                target=r["proposed_target"],
                original_source=src["sentence"],
                source_id=src["source_id"],
                start=src["start"],
                end=src["end"],
                category=src["category"],
                bucket=label,
                word_count=count,
                removed_period=src["terminal_period_removed"],
                resolution=REASONS.get(
                    n,
                    "source correction"
                    if src["sentence"] != s
                    else "reading correction"
                    if n in TARGETS
                    else "retain",
                ),
                tokens=tokens,
                decisions=d,
            )
        )
    check(not remaining, "Unused occurrence decisions")
    return sorted(results, key=lambda r: r["sample_id"])
