"""Reconcile the reviewed complement with the production exporter in isolation."""

from collections import Counter
from contextlib import closing
import json
from pathlib import Path
import sqlite3

from tatar_preannotator.contextual_review import (
    ContextualReview,
    OccurrenceKey,
    validate_contextual_review,
)
from tatar_preannotator.corpus_index import CorpusResolver, fold
from tatar_preannotator.word_export import normalize_word
from .export_gates import inspect
from .complement_review import BASE, OUT
from .word_evidence import WORD, check, digest, readonly, read_jsonl, write_jsonl
from .word_verify import TARGET

DEST = BASE / "final"
# Always replay against the archived pre-integration inputs, never the expanded release.
BEFORE = DEST / "before"
DB = BEFORE / "zamanalif.sqlite"
LIVE = BEFORE / "training.jsonl"
META = BEFORE / "training.jsonl.manifest.json"


# Keep only the reviewed reserve sentences, with their original document IDs.
# The numbered reserve rows are one-based, like the draft IDs.
RESERVE = {
    118: (
        51,
        "Sin säxnädä üzeñ bulıp qal: cırçı ikänseñ – cırla, süzçe ikänseñ – söylä, biesäñ – bie, muzıkant ikänseñ – uyna!",
        "Repeated dispatcher fragment",
    ),
    1476: (
        92,
        "Tatarstan konkurentlıqqa sälätle iqtisad buldıra ala, dimäk, moña ireşergä tieş, bu bezgä Rossiädäge aldınğı pozitsiälärebezne saqlap qalırğa mömkinlek birer.",
        "Duplicated legal wording",
    ),
    3471: (
        509,
        "Sin inde uquçılarıñnıñ däftären qarap çığarğa ölgerdeñ, köne buyına mäktäptä däres añlatudan, östäwenä öygä qaytqaç, aş-su peşerüdän arıdıñ, sineñ inde küzläreñ yomıla, tik äle sin yoqlarğa yatmıysıñ, sin anı — qırdan qaytası, raykom byurosınnan qaytası, deputatlar sessiäsennän qaytası ireñne kötäseñ.",
        "Duplicated budget clause",
    ),
    4984: (
        188,
        "Stalin rayonında — 80 meñ sumlıq, Bauman rayonında — 60 meñ sumlıq, Kirov rayonında — 50 meñ sumlıq, Molotov rayonında — 45 meñ sumlıq, Dzerjinskiy rayonında — 40 meñ sumlıq cılı kiemnär cıyıldı.",
        "Four copies of the same administrative noun",
    ),
    201: (
        1063,
        "Cır betkäç, Saq belän Soq qanatların salıp taşlıylar.",
        "Ж/Җ variant of sent_037094",
    ),
    2245: (
        199,
        "Üzara bäylängän bu öç teoriä xäzerge tözeleş teoriäseneñ asılın täşkil itä.",
        "Broken newspaper text",
    ),
    2328: (
        348,
        "Zöhrä qarçıq lapasta käcäsen sawa ide, söt — kötkän keşegä şirbät!",
        "Damaged clothing phrase",
    ),
    2389: (
        212,
        "İptäş Stalin «inde praktika tarafınnan yuqqa çığarılğan plannı xäzer ük, hiç kiçekmästän üzgärtergä, anı töp udarnı Voronej rayonınnan Xarʼkov - Donbass aşa Rostovqa yasaw planı belän alıştırırğa» täqdim itä.",
        "Lost place name and OCR damage",
    ),
    2469: (
        464,
        "«İgençe» kolxozı çlennarı Oktyabrʼ aldı yarışına quşılıp, aşlıq suğunı 15 nçe oktäbrğa, däwlätkä aşlıq tapşıru planın 5 nçe oktäbrğa tögällärgä häm terlek abzarların 20 nçe oktäbrğa qadär tulısınça äzer xälgä kiterergä yöklämä alğannar ide.",
        "Broken syllable spacing",
    ),
    3408: (
        511,
        "Berniçä ay däwamında Qazan xalqı Ğaliäsğar Qamal isemendäge Tatar däwlät akademiä teatrınıñ yaña binası öçen iñ yaxşı proektqa arxitektorlarnıñ xalıqara konkursın küzätte.",
        "Corrupted climate clause",
    ),
    4517: (
        113,
        "Bu xaqta yazuçınıñ icatın öyränüçe ğalimä Lena Ğaynanova täfsilläp yazğan ide.",
        "Damaged given name",
    ),
}

# Exact substitutions only. No global updates to historical spellings.
SOURCE_FIXES = {
    2363: ("да да,", "да,", "da da,", "da,"),
    2650: ("мөселман мөселман", "мөселман", "möselman möselman", "möselman"),
    3058: ("атан чыгарылган", "атап чыгарылган", "atan çığarılğan", "atap çığarılğan"),
    3431: ("яшлек", "яшьлек", "yäşlek tantanasına", "yäşlek tantanasına"),
    3581: ("сина", "сиңа", "sina", "siña"),
    3678: ("кешенен", "кешенең", "keşenen", "keşeneñ"),
    3828: ("үзенне", "үзеңне", "üzenne", "üzeñne"),
    4093: ("этнен", "этнең", "etnen", "etneñ"),
    4160: ("сина", "сиңа", "sina", "siña"),
    4945: (
        "планеталар да да",
        "планеталарда да",
        "planetalar da da",
        "planetalarda da",
    ),
    719: ("каи", "кан", "qai", "qan"),
    950: (" ең ", " иң ", " yeñ ", " iñ "),
    4762: (" ө көн", " ә көн", " ö kön", " ä kön"),
    5206: ("фашистларнын", "фашистларның", "faşistlarnın", "faşistlarnıñ"),
    5368: ("са-ласың", "саласың", "sa-lasıñ", "salasıñ"),
}
LATIN_FIXES = [
    ([893], "zıyäfätenä", "zıyafätenä"),
    ([4635], "Daniärnı", "Daniarnı"),
    ([5244], "Qagäz", "Qağäz"),
    ([1110], "yennän", "ennän"),
    ([1270], "svoloç bulıp", "svoloçʼ bulıp"),
    ([1379], "trebovaniye", "trebovanie"),
    ([2189, 5535], "KAİ)", "QAİ)"),
    ([2227], "Qamışev", "Kamışev"),
    ([2509], "Yermaqnıñ", "Yermaknıñ"),
    ([2944], "Otdeleniye", "Otdelenie"),
    ([3020], "otdeleniye", "otdelenie"),
    ([3020, 3443, 3725], "vojatıye", "vojatıyı"),
    ([3056], "Kudaşev", "Qudaşev"),
    ([3379], "VS belän AQ", "BC belän AK"),
    ([4634], "LEBYODKA", "lebyodka"),
    ([4836], " s häm şç", " ts häm şç"),
    ([4861], "İzlojeniye", "İzlojenie"),
    ([4893], "uvedomleniye", "uvedomlenie"),
    ([5328], "asfalʼta", "asfalʼtta"),
    ([5561], "polojeniye", "polojenie"),
]


def replace_once(text, old, new):
    check(text.count(old) == 1, (text, old))
    return text.replace(old, new)


def finalize(i, pair, src, original, reserve):
    s, t = pair["cyrillic"], pair["zamanalif"]
    document = original["source_id"]
    if i in RESERVE:
        number, t, _ = RESERVE[i]
        selected = reserve[number - 1]
        check(all(src[key] == selected[key] for key in ("bucket", "category")), i)
        s, document = selected["sentence"], selected["source_id"]
    if i in SOURCE_FIXES:
        a, b, c, d = SOURCE_FIXES[i]
        s, t = replace_once(s, a, b), replace_once(t, c, d)
    if i == 4075:
        for a, b in [
            ("аны Шунда", "anı Şunda"),
            ("башлады Китапханәче", "başladı Kitapxanäçe"),
            ("иде Әйе", "ide Äye"),
        ]:
            s, t = (
                replace_once(s, a, a.replace(" ", ". ")),
                replace_once(t, b, b.replace(" ", ". ")),
            )
    if i == 4160:
        s, t = replace_once(s, " мина ", " миңа "), replace_once(t, " mina ", " miña ")
    if i == 3678:
        s, t = (
            replace_once(s, "Ник эле", "Ник әле"),
            replace_once(t, "Nik ele", "Nik äle"),
        )
        s, t = (
            replace_once(s, "дифицит", "дефицит"),
            replace_once(t, "difitsit", "defitsit"),
        )
    for slots, old, new in LATIN_FIXES:
        if i in slots:
            t = replace_once(t, old, new)
    return s, t, document


# Contextual origins are scoped to this batch. The spelling is stored separately.
LOAN_STEMS = tuple(
    """aleksandrovka andreyevka antonesku beryozovo byurokratiä dubyonka
elektromontyor engels fomiçov fyodorov garmoniya glinskaya gorbaçov graçov gumilyov
juravlyov kiselyov konovalovka korolyov kozlovka kyolʼnişe lavrenyov levaşovo luvr
manyovr maslov matveyevka mişka nefyodov nikolayevka ogaryov oktyabr oktäbr
osvobojdeniye potyomkin semyonov solovyovka suxaryov sıçovka tokaryov tolkaçov
tuganov vasilevskaya vasilʼyevka volodya xafizovka yalçik yelagino zuyevo
avia avtosisterna bombardirovşçik ferrosplav funksiä galereya geliosentrik gusarlar
gvardiya inyeksiä kartalarda komediya kompaniya kozıryogı kupesı lebyodka lingvist
markyor masterskoy obrazovanie operatsiä organ pozitsiä revanş tank tovar
tyurkologiya vagon venetsiä vintovka vsyo çernış çuk alfred alyona alyoşin breslau
budyonnıy dyomin kievqa leningradqa marya mixelʼson olau polojeniye poseleniye
pyotr rostovqa rusʼ sellyuloza slyot stalingradqa tatariya vasilʼyevağa
xruşçovqa yadrin kapitalistqa neandertales obraz-detal opolçenes sanepidstansiä
soldatqa spayannıye stakannar stilʼ xrestomatiya zavodqa çestʼ şaxtyor şlyomin""".split()
)
LOAN_FORMS = set("ak ab ac bc oc v g vil kama kap kuk kura kurt aktı s".split())


def reconcile():
    check(not list(read_jsonl(OUT / "groups.jsonl")), "Open review")
    snapshot = json.loads((OUT / "snapshot.json").read_text())
    for f, h in snapshot.items():
        path = Path(f)
        if path.parent == Path("data"):
            path = BEFORE / path.name
        check(digest(path) == h, f"Snapshot drift in {path}")
    privacy = json.loads((BASE / "privacy/manifest.json").read_text())
    for name in ("input.jsonl", "changes.jsonl"):
        check(digest(BASE / "privacy" / name) == privacy["files"][name], name)
    check(
        digest(BASE / "cleaned/selected.jsonl") == privacy["parent"]["selected.jsonl"],
        "Selection drift",
    )
    check(
        digest(BASE / "reserve.jsonl")
        == "0b116a4d4348737cff3b961437fa6d50703ac95ad56b3f68976100450951ff96",
        "Reserve drift",
    )
    report = json.loads((OUT / "report.json").read_text())
    check(
        digest(OUT / "drafts.jsonl") == report["outputs"]["drafts.jsonl"], "Draft drift"
    )
    policy = json.loads(META.read_text())["effective_policy"]
    reserve = list(read_jsonl(BASE / "reserve.jsonl"))
    edits = {r["id"]: r for r in read_jsonl(BASE / "privacy/changes.jsonl")}
    with closing(readonly(DB)) as db:
        resolver = CorpusResolver(DB, db, policy)
        rows = []
        for i, (pair, src, original) in enumerate(
            zip(
                read_jsonl(OUT / "drafts.jsonl"),
                read_jsonl(BASE / "privacy/input.jsonl"),
                read_jsonl(BASE / "cleaned/selected.jsonl"),
                strict=True,
            ),
            1,
        ):
            sid = f"sent_{40000 + i:06}"
            uid = pair["id"]
            check(uid == src["id"] == f"complement_{i:06}", uid)
            s, t, document = finalize(i, pair, src, edits.get(uid, original), reserve)
            low, high = map(int, src["bucket"].split("-"))
            check(low <= len(WORD.findall(s)) <= high, f"Length drift at {uid}")
            row = dict(
                id=uid,
                sample_id=sid,
                source_id=document,
                source=s,
                proposed_source=s,
                proposed_target=t,
                disposition="draft",
                words=[],
                decisions=[],
            )
            check(WORD.sub("@", s) == TARGET.sub("@", t), uid)
            for j, (x, y) in enumerate(
                zip(WORD.finditer(s), TARGET.findall(t), strict=True)
            ):
                w = x[0]
                key = normalize_word(w)
                resolution = resolver.resolutions.get(key)
                res = resolver.ordinary(w, "U", False)
                origin = res.origin
                if res.text != y:
                    latin = fold("zamanalif", y)
                    origin = (
                        "RL"
                        if latin in LOAN_FORMS or latin.startswith(LOAN_STEMS)
                        else "N"
                    )
                    validate_contextual_review(key, latin, origin)
                    resolver.context[OccurrenceKey(sid, j)] = ContextualReview(
                        sid, j, key, latin, origin
                    )
                    row["decisions"].append(
                        dict(
                            index=j,
                            source=w,
                            word=key,
                            reading=latin,
                            origin=origin,
                            previous=res.text,
                            reason=res.source,
                            target=y,
                        )
                    )
                row["words"].append(
                    dict(
                        index=j,
                        start=x.start(),
                        end=x.end(),
                        surface=w,
                        origin=origin,
                        resolution=resolution,
                        proposed=y,
                    )
                )
            tokens, issues = inspect(row, resolver)
            del row["words"], row["proposed_source"], row["disposition"]
            row.update(tokens=tokens, issues=issues)
            rows.append(row)
            if i % 1000 == 0:
                print("Checked", i, flush=True)
        check(len(rows) == 6159, "count")
        check(not any(r["issues"] for r in rows), "Production checks failed")
        write_jsonl(DEST / "checks.jsonl", rows)
        print(
            Counter(k for r in rows for k in r["issues"]),
            Counter(d["reason"] for r in rows for d in r["decisions"]),
        )


def stage(rows, folder):
    """Build a fresh isolated database and an independent expected export."""
    check(len(rows) == 6159 and not any(r["issues"] for r in rows), "Unresolved pairs")
    check(
        max(Counter(r["source_id"] for r in rows).values()) <= 20,
        "Source concentration",
    )
    manifest = json.loads(META.read_text())
    folder.mkdir(mode=0o700)
    path = folder / "zamanalif.sqlite"
    with closing(readonly(DB)) as live, closing(sqlite3.connect(path)) as db:
        live.backup(db)
        db.execute("pragma foreign_keys=on")
        with db:
            for i, r in enumerate(rows, 1):
                sid = r["sample_id"]
                check(sid == f"sent_{40000 + i:06}", sid)
                db.execute(
                    "insert into samples(id,source_id,text) values (?,?,?)",
                    (sid, r["source_id"], r["source"]),
                )
                db.execute(
                    """insert into preannotation_state(sample_id,status,tatar,tokens_json,updated_at)
                values (?, 'annotated',1,?,CURRENT_TIMESTAMP)""",
                    (sid, json.dumps(r["tokens"], ensure_ascii=False)),
                )
                db.executemany(
                    """insert into contextual_reviews(sample_id,token_index,normalized_word,zamanalif_dsl,origin,updated_at)
                values (?,?,?,?,?,CURRENT_TIMESTAMP)""",
                    [
                        (sid, d["index"], d["word"], d["reading"], d["origin"])
                        for d in r["decisions"]
                    ],
                )
        check(db.execute("pragma foreign_key_check").fetchone() is None, "foreign keys")
        check(db.execute("pragma integrity_check").fetchall() == [("ok",)], "integrity")
    with (folder / "expected.jsonl").open("xb") as f:
        f.write(LIVE.read_bytes())
        for r in rows:
            item = dict(
                id=r["sample_id"], cyrillic=r["source"], zamanalif=r["proposed_target"]
            )
            f.write(
                (
                    json.dumps(item, ensure_ascii=False, separators=(",", ":")) + "\n"
                ).encode()
            )
    for k in ("annotated_sentences", "tatar_sentences", "exported_sentences"):
        manifest["counts"][k] += len(rows)
    check(manifest["counts"]["exported_sentences"] == 45000, "Unexpected baseline")
    (folder / "expected.jsonl.manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    )


if __name__ == "__main__":
    reconcile()
