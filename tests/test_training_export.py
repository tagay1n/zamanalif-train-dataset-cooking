from __future__ import annotations

from contextlib import closing, redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from tatar_preannotator.cli import main
from tatar_preannotator.conflict_resolver import save_word_resolution
from tatar_preannotator.contextual_review import ContextualReview, OccurrenceKey, ensure_contextual_review_schema
from tatar_preannotator.conversion import PREFERRED_POLICY
from tatar_preannotator.spelling_validation import (
    OCCURRENCE_SPELLING_EXCEPTIONS,
    WORD_SPELLING_EXCEPTIONS,
    is_approved_spelling,
    spelling_matches,
)
from tatar_preannotator.training_export import (
    TrainingExportError,
    _validate_resolved_sentence,
    export_training_dataset,
    parse_policy_overrides,
    resolve_training_token,
)
from tatar_preannotator.word_export import load_reviewed_words, save_reviewed_word


class TrainingExportTests(unittest.TestCase):
    def test_reviewed_duplicate_requires_both_sources_and_equal_targets(self) -> None:
        from tatar_preannotator.reviewed_duplicates import reviewed_duplicate_ids, source_pair_digest

        review = ("preferred", "other", source_pair_digest("шахтер", "шахтёр"))
        with patch("tatar_preannotator.reviewed_duplicates._REVIEWED_PAIRS", (review,)):
            other = {("шахтёр", "şaxtyor"): "other"}
            self.assertEqual(reviewed_duplicate_ids(other), set())
            for source, target, sample_id in (
                ("шахтер", "şaxtyor", "unreviewed"),
                ("Шахтер", "şaxtyor", "preferred"),
                ("шахтер", "şaxter", "preferred"),
                ("шахтер", "şax tyor", "preferred"),
            ):
                with self.subTest(source=source, target=target, sample_id=sample_id):
                    self.assertEqual(reviewed_duplicate_ids({**other, (source, target): sample_id}), set())
            both = {**other, ("шахтер", "şaxtyor"): "preferred"}
            self.assertEqual(reviewed_duplicate_ids(both), {"other"})

    def test_spacing_exclusions_are_limited_to_reviewed_variants(self) -> None:
        from tatar_preannotator.reviewed_duplicates import reviewed_duplicate_ids, source_pair_digest

        reviews = (
            ("keep", "split", source_pair_digest("астында.", "ас тында.")),
            ("keep", "break", source_pair_digest("астында.", "ас\nтында.")),
        )
        variants = {
            ("ас тында.", "as tında."): "split",
            ("ас\nтында.", "as\ntında."): "break",
            ("аст ында.", "ast ında."): "unreviewed",
        }
        with patch("tatar_preannotator.reviewed_duplicates._REVIEWED_SPACING_PAIRS", reviews):
            self.assertEqual(reviewed_duplicate_ids(variants), set())
            for source, target in (
                ("астында.", "astında!"),
                ("астында.", "astinda."),
                ("Астында.", "astında."),
            ):
                with self.subTest(source=source, target=target):
                    self.assertEqual(reviewed_duplicate_ids({**variants, (source, target): "keep"}), set())
            complete = {**variants, ("астында.", "astında."): "keep"}
            self.assertEqual(reviewed_duplicate_ids(complete), {"split", "break"})

    def test_noisy_exemplar_requires_both_ids_and_all_four_strings(self) -> None:
        from tatar_preannotator.reviewed_duplicates import reviewed_duplicate_ids, variant_digest

        noisy = ("Жир.", "Jir.")
        clean = ("Җир.", "Cir.")
        decision = ("keep", "omit", variant_digest(noisy, clean))
        with patch("tatar_preannotator.reviewed_duplicates.REVIEWED_VARIANTS", (decision,)):
            self.assertEqual(reviewed_duplicate_ids({clean: "omit", noisy: "keep"}), {"omit"})
            for pairs in (
                {clean: "omit"},
                {noisy: "keep"},
                {clean: "omit", noisy: "other"},
                {clean: "other", noisy: "keep"},
                {clean: "omit", ("Жир!", "Jir."): "keep"},
                {clean: "omit", ("Жир.", "Cir."): "keep"},
                {("Җир!", "Cir."): "omit", noisy: "keep"},
                {("Җир.", "Jir."): "omit", noisy: "keep"},
            ):
                with self.subTest(pairs=pairs):
                    self.assertEqual(reviewed_duplicate_ids(pairs), set())

    def test_reviewed_exclusions_never_remove_a_preferred_id(self) -> None:
        from tatar_preannotator import reviewed_duplicates as rd

        rules = rd._REVIEWED_PAIRS + rd._REVIEWED_SPACING_PAIRS + rd.REVIEWED_VARIANTS
        preferred = {keep for keep, _, _ in rules}
        redundant = {omit for _, omit, _ in rules}
        self.assertTrue(preferred.isdisjoint(redundant))
        self.assertEqual(len(redundant), len(rules))

    def test_variant_export_keeps_noisy_text_and_distinct_numbers(self) -> None:
        from tatar_preannotator.reviewed_duplicates import variant_digest

        noisy = "XIX..."
        clean = "XIX…"
        distinct = "XX…"
        rule = ("c", "a", variant_digest((noisy, noisy), (clean, clean)))
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [
                {"id": "a", "text": clean},
                {"id": "b", "text": distinct},
                {"id": "c", "text": noisy},
            ])
            with patch("tatar_preannotator.reviewed_duplicates.REVIEWED_VARIANTS", (rule,)):
                summary = export_training_dataset(db, root / "train.jsonl")
            self.assertEqual(_read_jsonl(summary.output_path), [
                {"id": "b", "cyrillic": distinct, "zamanalif": distinct},
                {"id": "c", "cyrillic": noisy, "zamanalif": noisy},
            ])
            counts = json.loads(summary.manifest_path.read_text())["counts"]
            self.assertEqual(counts["excluded_reviewed_duplicates"], 1)
            self.assertEqual(counts["duplicate_pairs"], 0)

    def test_reviewed_duplicate_can_prefer_a_later_record_and_counts_separately(self) -> None:
        from tatar_preannotator.reviewed_duplicates import source_pair_digest

        mixed = "«ХІХ»–ХХІ; ІІ, ХХIХ!"
        latin = "«XIX»–XXI; II, XXIX!"
        review = ("c", "a", source_pair_digest(mixed, latin))
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [
                {"id": "a", "text": latin},
                {"id": "b", "text": "XV."},
                {"id": "c", "text": mixed},
                {"id": "d", "text": latin},
            ])
            with patch("tatar_preannotator.reviewed_duplicates._REVIEWED_PAIRS", (review,)):
                summary = export_training_dataset(db, root / "train.jsonl")
            self.assertEqual([r["id"] for r in _read_jsonl(summary.output_path)], ["b", "c"])
            self.assertEqual(summary.skipped_count, 1)
            manifest = json.loads(summary.manifest_path.read_text())
            self.assertEqual(manifest["counts"]["duplicate_pairs"], 1)
            self.assertEqual(manifest["counts"]["excluded_reviewed_duplicates"], 1)
            self.assertEqual(manifest["counts"]["skipped_not_ready_sentences"], 0)
            self.assertEqual(manifest["skipped_by_reason"], {"excluded_reviewed_duplicates": 1})
            with closing(sqlite3.connect(db)) as conn:
                self.assertEqual(conn.execute("select count(*) from samples").fetchone()[0], 4)

    def test_interleaved_columns_exclusion_is_specific_to_id_and_source(self) -> None:
        from tatar_preannotator.training_export import _excluded_source_layout, _SentenceRecord

        text = (
            "Төньяк-көнбатышның да туп кин, аркасын пич-фронтында, Карел муе- тергә куеп, "
            "кышкы сезон-нында фин ак гвардия- нан чаңгычыларның Спорт-челәренә каршы сугыш- "
            "чылар көнендәге парадта лар арасында дан каза- чыкканнарыннан соң, без-нан "
            "спортчылар, физкуль- нең спортчыларның күбесе тура-спорт эшен яхшыга тынычланып калды."
        )
        self.assertFalse(_excluded_source_layout(_SentenceRecord("other", text, True, [])))
        self.assertFalse(_excluded_source_layout(_SentenceRecord("sent_004861", "Мин.", True, [])))
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [
                {"id": "sent_004861", "text": text},
                {"id": "sent_004862", "text": "Мин.", "tokens": [{"text": "Мин", "label": "N"}]},
            ])
            summary = export_training_dataset(db, root / "train.jsonl")
            self.assertEqual([row["id"] for row in _read_jsonl(summary.output_path)], ["sent_004862"])
            self.assertEqual(summary.skipped_count, 1)
            manifest = json.loads(summary.manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["skipped_by_reason"], {"excluded_source_layout": 1})
            self.assertEqual(manifest["counts"]["skipped_not_ready_sentences"], 0)
            self.assertEqual(manifest["counts"]["excluded_source_layout"], 1)
            with closing(sqlite3.connect(db)) as conn:
                self.assertEqual(conn.execute(
                    "select text from samples where id='sent_004861'"
                ).fetchone(), (text,))

    def test_unrelated_articles_exclusion_requires_exact_source_and_id(self) -> None:
        from tatar_preannotator.training_export import _excluded_source_layout, _SentenceRecord

        text = (
            "Әмма алар котылгысыз сәбәпләр түгел: комбайнны бер культурадан икенчесенә көйләү "
            "технология нигезендә берничә сәгать белән генә исәпләнә торган эш һәм аны "
            "вакытнадерен белүчеләр таң яктысында башлап, башактан иртәнге чык кипкәндә "
            "төгәллиләр: яшьләргә махсус курслар оештырып, осталык\n"
            "«Татарский» ат заводы ындырыннан Куйбышев кабул итү пунктына ике көнгә "
            "9 рейс ясап, 162 тонна ашлык чыгарган."
        )
        self.assertTrue(_excluded_source_layout(_SentenceRecord("sent_008221", text, True, [])))
        self.assertFalse(_excluded_source_layout(_SentenceRecord("sent_004861", text, True, [])))
        corrected = text.replace("вакытнадерен", "вакыт кадерен")
        self.assertFalse(_excluded_source_layout(_SentenceRecord("sent_008221", corrected, True, [])))

    def test_interleaved_farm_reports_require_exact_source_and_id(self) -> None:
        from tatar_preannotator.training_export import _excluded_source_layout, _SentenceRecord

        text = (
            "Һәр көнне кыр-Шул ук номерда колхозның га 20-шәр центнер чәчү-1 кварталда "
            "дәүләткә 45 баш лек чыгаралар. дуңгыз симертей тапшыруы, Газета чәчү темпый "
            "көчәй-май аенда тапшыру өчен тагын түгэ комачаулык итүче кимче-25 баш дуңгыз "
            "спмертелүе ой-лекләрне күрсәткән һәм гаепле те-ләрне тәнкыйтьләгән. ло."
        )
        self.assertTrue(_excluded_source_layout(_SentenceRecord("sent_018695", text, True, [])))
        self.assertFalse(_excluded_source_layout(_SentenceRecord("other", text, True, [])))
        corrected = "Һәр көнне кырга 20-шәр центнер чәчүлек чыгаралар."
        self.assertFalse(_excluded_source_layout(_SentenceRecord("sent_018695", corrected, True, [])))

    def test_mixed_pay_resolution_requires_exact_source_and_id(self) -> None:
        from tatar_preannotator.training_export import _excluded_source_layout, _SentenceRecord

        text = (
            "Карарга үзгәрешләр кертү турында Покров-Урустамак авыл советы нче тоташу "
            "ноктасына кадәр уза муниципаль районнар 2017 елның 2 октябрендәге 48 номерлы "
            "карары «Шартлар турында аерым хезмәткәрләргә хезмәт хакы түләү ул мөшрикләр, "
            "һичнәрсәне таратмаслар Түләү буенча бердәм тариф челтәре бюджет өлкәсендә "
            "эшләүчеләрнең хезмәт хакы Покровский-Урыстамак авыл җирлеге Баулы муниципаль районы"
        )
        self.assertTrue(_excluded_source_layout(_SentenceRecord("sent_021013", text, True, [])))
        self.assertFalse(_excluded_source_layout(_SentenceRecord("other", text, True, [])))
        corrected = "Аерым хезмәткәрләргә хезмәт хакы түләү шартлары турында."
        self.assertFalse(_excluded_source_layout(_SentenceRecord("sent_021013", corrected, True, [])))

    def test_reviewed_spellings_are_limited_to_their_occurrences(self) -> None:
        for sample, index, source, target in (
            ("sent_016116", 15, "В", "B"),
            ("sent_016116", 17, "С", "C"),
            ("sent_000861", 27, "Феглер", "Fyogler"),
            ("sent_016457", 21, "Фомичевны", "Fomiçovnı"),
            ("sent_016681", 38, "саир", "saʼir"),
            ("sent_016900", 8, "Феглерга", "Fyoglerğa"),
            ("sent_020386", 7, "Алферов", "Alfyorov"),
            ("sent_015620", 22, "Золкарняева-урта", "Zolkarnyayeva-urta"),
            ("sent_015828", 29, "Якир", "Yakir"),
            ("sent_017103", 0, "Пуряев", "Puryayev"),
            ("sent_017734", 1, "Буракаева", "Buraqayeva"),
            ("sent_016396", 35, "мовафик", "mowafiq"),
            ("sent_017716", 18, "күәтләү", "qüätläw"),
            ("sent_022074", 41, "күәтле", "qüätle"),
            ("sent_024713", 36, "күәтен", "qüäten"),
            ("sent_025572", 14, "тәгдим", "täğdim"),
            ("sent_015661", 2, "еннән", "ennän"),
            ("sent_016579", 7, "Макасеевка", "Makaseyevqa"),
            ("sent_016579", 11, "Ошурковка", "Oşurkovqa"),
            ("sent_019967", 16, "11еннән", "11ennän"),
            ("sent_009259", 20, "пассивлашкан", "passivlaşqan"),
            ("sent_017580", 13, "акционерлашкан", "aksionerlaşqan"),
            ("sent_017774", 16, "октяберендә", "oktäberendä"),
            ("sent_019674", 19, "интенсиврак", "intensivraq"),
            ("sent_020218", 10, "акционерлашкан", "aksionerlaşqan"),
            ("sent_020320", 20, "октяберендә", "oktäberendä"),
            ("sent_022895", 30, "декаберендәге", "dekäberendäge"),
            ("sent_023309", 16, "октяберендәге", "oktäberendäge"),
            ("sent_023595", 40, "декаберенә", "dekäberenä"),
            ("sent_024043", 20, "декаберендә", "dekäberendä"),
            ("sent_025190", 37, "декаберндәге", "dekäberndäge"),
            ("sent_027640", 40, "декаберенә", "dekäberenä"),
            ("sent_027736", 35, "октяберенә", "oktäberenä"),
            ("sent_029419", 22, "механикалашкан", "mexanikalaşqan"),
            ("sent_029919", 40, "декаберенә", "dekäberenä"),
            ("sent_000656", 20, "Халик", "Xaliq"),
            ("sent_003308", 19, "Халик", "Xaliq"),
            ("sent_004609", 1, "Әнвәрович", "Änwäroviç"),
            ("sent_011801", 5, "Халик", "Xaliq"),
            ("sent_012060", 35, "Нигматзянов", "Niğmatzyanov"),
            ("sent_012522", 33, "Галлямовка", "Ğallyamovqa"),
            ("sent_010402", 1, "Хумәдәс-Сагиди", "Xumädäs-Sağidi"),
            ("sent_010852", 9, "Фрагиның", "Frağinıñ"),
            ("sent_014224", 28, "Багиров", "Bağirov"),
            ("sent_015397", 18, "Аккуль", "Aqkül"),
            ("sent_002352", 24, "Ядрин", "Yadrin"),
            ("sent_010700", 23, "Енорускино", "Yenoruskino"),
            ("sent_012654", 6, "Черемухово", "Çeryomuxovo"),
            ("sent_010889", 3, "Ваешур-Урустамак", "Wayeşur-Urustamaq"),
            ("sent_014145", 6, "Ильдеряк", "İlderäk"),
            ("sent_014145", 14, "Ильдеряк", "İlderäk"),
            ("sent_014145", 27, "Ильдеряк", "İlderäk"),
            ("sent_014848", 27, "Ядрин", "Yadrin"),
            ("sent_018963", 23, "Енорускино", "Yenoruskino"),
            ("sent_027811", 6, "Ильдеряк", "İlderäk"),
            ("sent_011051", 3, "Николаеску", "Nikolaesku"),
            ("sent_010433", 23, "Калачев", "Kalaçov"),
            ("sent_012172", 20, "Дернберг", "Dyornberg"),
            ("sent_004343", 12, "Савгачево", "Savgaçovo"),
            ("sent_007129", 10, "Савгачево", "Savgaçovo"),
            ("sent_002002", 1, "Усачевның", "Usaçovnıñ"),
            ("sent_020400", 15, "дыморефулер", "dımorefulyor"),
            ("sent_013658", 0, "Чернышевка", "Çernışovka"),
            ("sent_013658", 6, "Чернышевка", "Çernışovka"),
            ("sent_013658", 23, "Чернышевка", "Çernışovka"),
            ("sent_013865", 34, "Савгачево", "Savgaçovo"),
            ("sent_019564", 28, "Чернышевка", "Çernışovka"),
            ("sent_021831", 3, "Чернышевка", "Çernışovka"),
            ("sent_021831", 30, "Чернышевка", "Çernışovka"),
            ("sent_023508", 27, "Чернышевка", "Çernışovka"),
            ("sent_028862", 5, "Чернышевка", "Çernışovka"),
            ("sent_013557", 0, "Шахтинецлар", "Şaxtineslar"),
            ("sent_010565", 3, "Агинәйләр", "Ağinäylär"),
            ("sent_012328", 38, "фидәкарь", "fidäkär"),
            ("sent_000577", 27, "тәүфыйктан", "täwfıyqtan"),
            ("sent_000608", 15, "Тәүфикъ", "Täwfiq"),
            ("sent_002272", 30, "канаулар", "kanawlar"),
            ("sent_002401", 38, "Тәүфикъ", "Täwfiq"),
            ("sent_002617", 24, "тәүфыйклы", "täwfıyqlı"),
            ("sent_002981", 16, "канау-траншеялар", "kanaw-tranşeyalar"),
            ("sent_003301", 38, "тәүфыйкка", "täwfıyqqa"),
            ("sent_003432", 11, "тәүфыйксызлыкта", "täwfıyqsızlıqta"),
            ("sent_003432", 15, "тәүфыйк-һидият", "täwfıyq-hidiät"),
            ("sent_010110", 38, "тәүфикъка", "täwfiqqa"),
            ("sent_013353", 8, "тәүфикъ", "täwfiq"),
            ("sent_013543", 5, "тәүфыйк", "täwfıyq"),
            ("sent_013755", 19, "Тәүфикъ", "Täwfiq"),
            ("sent_014951", 12, "канауларны", "kanawlarnı"),
            ("sent_006345", 11, "һидаят", "hidayät"),
            ("sent_015545", 22, "Мотыйгия", "Motıyğiä"),
            ("sent_015661", 23, "тәүфикъ-һидаятькә", "täwfiq-hidayätkä"),
            ("sent_028795", 19, "һидаять", "hidayät"),
            ("sent_006450", 23, "гаид", "ğaʼid"),
            ("sent_019193", 31, "Гаид", "Ğaʼid"),
            ("sent_020084", 5, "Ваһановның", "Wahanovnıñ"),
            ("sent_026890", 16, "Ваһаповның", "Wahapovnıñ"),
            ("sent_006510", 9, "Елабуга", "Yelabuga"),
            ("sent_018306", 12, "Елабуга", "Yelabuga"),
            ("sent_028673", 7, "Елабуга", "Yelabuga"),
            ("sent_001573", 19, "Капаевның", "Qapayevnıñ"),
            ("sent_015995", 31, "Капаевның", "Qapayevnıñ"),
            ("sent_018728", 1, "Капаевның", "Qapayevnıñ"),
            ("sent_025771", 14, "Капаевның", "Qapayevnıñ"),
            ("sent_010823", 48, "Шәфикович", "Şäfiqoviç"),
            ("sent_018340", 16, "Сөндюк", "Söndyük"),
            ("sent_006325", 13, "Дәүлэтгильдиевләр", "Däwletgildievlär"),
            ("sent_006325", 32, "Дәүләтгильдиевләр", "Däwlätgildievlär"),
            ("sent_020279", 16, "Дәүләтгильдиевләр", "Däwlätgildievlär"),
            ("sent_016026", 3, "Тагиева", "Tağieva"),
            ("sent_016026", 41, "Тагиева", "Tağieva"),
            ("sent_016327", 16, "Г.Шәрәфетдинов", "Ğ.Şäräfetdinov"),
            ("sent_004224", 5, "С.Поварисовның", "S.Powarisovnıñ"),
            ("sent_016210", 23, "Девликамовлар", "Dewlikamovlar"),
            ("sent_017385", 30, "Василович", "Wasiloviç"),
            ("sent_018212", 13, "Девлекамова", "Dewlekamova"),
            ("sent_016720", 1, "Тәүфыйк", "Täwfıyq"),
            ("sent_018503", 32, "Тәүфыйк", "Täwfıyq"),
            ("sent_018846", 19, "Тәүфикъ", "Täwfiq"),
            ("sent_010753", 10, "Я", "YA"),
            ("sent_011680", 33, "я", "ya"),
            ("sent_012212", 31, "я", "ya"),
            ("sent_012212", 33, "е", "ye"),
            ("sent_017525", 40, "е", "ye"),
            ("sent_017525", 42, "я", "ya"),
            ("sent_023917", 37, "е", "ye"),
            ("sent_005526", 22, "Железновка", "Jeleznovqa"),
            ("sent_007454", 25, "Третьяковка", "Tretyakovqa"),
            ("sent_007888", 29, "Купка", "Kupqa"),
            ("sent_008053", 20, "МЕРЕЦКОВКА", "MERETSKOVQA"),
            ("sent_008167", 34, "швабка", "şvabqa"),
            ("sent_017828", 18, "МЕРЕЦКОВКА", "MERETSKOVQA"),
            ("sent_011563", 2, "Максимовичка", "Maksimoviçqa"),
            ("sent_012194", 28, "Осовецка", "Osovetsqa"),
            ("sent_015089", 34, "Кравцовка", "Kravtsovqa"),
            ("sent_013456", 26, "га", "ga"),
            ("sent_013456", 33, "га", "ga"),
            ("sent_015334", 15, "га", "ga"),
            ("sent_015334", 26, "га", "ga"),
            ("sent_015334", 37, "га", "ga"),
            ("sent_018738", 36, "га", "ga"),
            ("sent_022089", 12, "га", "ga"),
            ("sent_010402", 6, "гәләйһи", "ğäläyhi"),
            ("sent_010437", 48, "гәзабын", "ğäzabın"),
            ("sent_010455", 18, "бинаән", "binaʼän"),
            ("sent_011212", 1, "Рифаги", "Rifaği"),
            ("sent_011603", 12, "иглан", "iğlan"),
            ("sent_011757", 46, "иглан", "iğlan"),
            ("sent_012097", 9, "гәләйһиссәләм", "ğäläyhissäläm"),
            ("sent_012097", 13, "гәләйһиссәләм", "ğäläyhissäläm"),
            ("sent_013315", 10, "мәгьлүм", "mäğlüm"),
            ("sent_013337", 9, "иглан", "iğlan"),
            ("sent_013995", 7, "гәләйһи", "ğäläyhi"),
            ("sent_014256", 25, "мәглүмреченнән", "mäğlümreçennän"),
            ("sent_015103", 9, "иглан", "iğlan"),
            ("sent_015577", 22, "мәглүм", "mäğlüm"),
            ("sent_018305", 23, "иглан", "iğlan"),
            ("sent_023217", 16, "иглан", "iğlan"),
            ("sent_024529", 34, "иглан", "iğlan"),
            ("sent_026246", 16, "мәглүм", "mäğlüm"),
            ("sent_028115", 5, "иглан", "iğlan"),
            ("sent_028978", 0, "Иглан", "İğlan"),
            ("sent_013454", 25, "Заклга", "Zaklğa"),
            ("sent_006951", 37, "егласыннар", "yığlasınnar"),
            ("sent_011777", 30, "йөзеллык", "yözyıllıq"),
            ("sent_013975", 12, "дә\xadү\xadлә\xadти", "däwläti"),
            ("sent_013975", 29, "тү\xadлә\xadү\xadләр", "tüläwlär"),
            ("sent_013975", 40, "тү\xadлә\xadү\xadгә", "tüläwgä"),
            ("sent_014003", 39, "еглап", "yığlap"),
            ("sent_014053", 29, "Ауросоюз", "Awrosoyuz"),
            ("sent_014531", 32, "егларга", "yığlarğa"),
            ("sent_014531", 37, "еглый", "yığlıy"),
            ("sent_010485", 4, "куңел", "kuñel"),
            ("sent_010764", 2, "куреп", "kurep"),
            ("sent_010871", 20, "тобәкара", "tobäkara"),
            ("sent_011121", 8, "кузаллауларны", "kuzallawlarnı"),
            ("sent_011130", 33, "куңелдән", "kuñeldän"),
            ("sent_011236", 40, "куз", "kuz"),
            ("sent_012721", 29, "касы", "kası"),
            ("sent_013315", 31, "купкырлы", "kupqırlı"),
            ("sent_019402", 5, "куп", "kup"),
            ("sent_019946", 21, "куп", "kup"),
            ("sent_020848", 15, "курелгән", "kurelgän"),
            ("sent_022074", 21, "куп", "kup"),
            ("sent_028690", 23, "куздә", "kuzdä"),
            ("sent_010418", 0, "ерриторияләрне", "erritoriälärne"),
            ("sent_010537", 0, "езмәтләр", "ezmätlär"),
            ("sent_011421", 9, "бензоцистернасын", "benzosisternasın"),
            ("sent_012375", 15, "Октябрының", "Oktyabrınıñ"),
            ("sent_013373", 26, "ящигы", "yaşçigı"),
            ("sent_013627", 22, "печьләренә", "peçlärenä"),
            ("sent_013674", 38, "ерунда", "yerunda"),
            ("sent_014393", 0, "Я", "Yä"),
            ("sent_014978", 4, "енең", "eneñ"),
            ("sent_015454", 0, "Я", "Yä"),
            ("sent_018097", 0, "Я", "Yä"),
            ("sent_021282", 24, "Ящигы", "Yaşçigı"),
            ("sent_022725", 0, "Я", "Yä"),
            ("sent_010550", 27, "содержание", "soderjaniye"),
            ("sent_010667", 17, "развитие", "razvitiye"),
            ("sent_011379", 7, "управление", "upravleniye"),
            ("sent_012492", 33, "изъятием", "izyatiyem"),
            ("sent_012736", 22, "Развитие", "Razvitiye"),
            ("sent_012949", 36, "Причастие", "Priçastiye"),
            ("sent_013505", 22, "высказывание", "vıskazıvaniye"),
            ("sent_013875", 5, "кронирование", "kronirovaniye"),
            ("sent_014488", 38, "наслоение", "nasloyeniye"),
            ("sent_014681", 3, "уведомление", "uvedomleniye"),
            ("sent_015024", 7, "красноречие", "krasnoreçiye"),
            ("sent_015400", 22, "Развитие", "Razvitiye"),
            ("sent_029175", 12, "кронирование", "kronirovaniye"),
            ("sent_011292", 26, "представляющие", "predstavlyayuşçiye"),
            ("sent_012694", 31, "Челнинские", "Çelninskiye"),
            ("sent_013245", 14, "представившие", "predstavivşiye"),
            ("sent_013547", 14, "достигшие", "dostigşiye"),
            ("sent_013723", 13, "Казанские", "Kazanskiye"),
            ("sent_013902", 27, "Сельские", "Selʼskiye"),
            ("sent_014934", 8, "Обновленческие", "Obnovlençeskiye"),
            ("sent_016909", 16, "Русские", "Russkiye"),
            ("sent_018331", 2, "Большие", "Bolʼşiye"),
            ("sent_019633", 10, "Менделеевские", "Mendeleyevskiye"),
            ("sent_020551", 21, "обладающие", "obladayuşçiye"),
            ("sent_020949", 4, "Агрызские", "Agrızskiye"),
            ("sent_025989", 14, "Камские", "Kamskiye"),
            ("sent_026233", 9, "Сельские", "Selʼskiye"),
            ("sent_027056", 31, "Челнинские", "Çelninskiye"),
            ("sent_010703", 15, "хрестоматия", "xrestomatiya"),
            ("sent_011011", 18, "территория", "territoriya"),
            ("sent_011125", 33, "Россия", "Rossiya"),
            ("sent_011417", 9, "РОССИЯ", "ROSSİYA"),
            ("sent_011864", 10, "происхождения", "proisxojdeniya"),
            ("sent_012994", 37, "Армия", "Armiya"),
            ("sent_013021", 2, "Сетеваякомпания", "Setevayakompaniya"),
            ("sent_013021", 5, "Сетеваякомпания", "Setevayakompaniya"),
            ("sent_013040", 22, "ценностных", "sennostnıx"),
            ("sent_015106", 9, "революция", "revolyutsiya"),
            ("sent_022827", 9, "РОССИЯ", "ROSSİYA"),
            ("sent_024070", 11, "хрестоматия", "xrestomatiya"),
            ("sent_025031", 26, "Россия", "Rossiya"),
            ("sent_010885", 4, "Шакарим", "Şakarim"),
            ("sent_011377", 2, "Кульма", "Kulʼma"),
            ("sent_011414", 32, "Ярилова", "Yarilova"),
            ("sent_011447", 18, "Гайнетдиновадан", "Ğaynetdinovadan"),
            ("sent_011447", 24, "Гайнетдиновадан", "Ğaynetdinovadan"),
            ("sent_011933", 23, "Свияга", "Sviyaga"),
            ("sent_012097", 0, "Кайс", "Qays"),
            ("sent_012419", 26, "Гәбделбарне", "Ğäbdelbarne"),
            ("sent_013256", 23, "Таулы-Карабах", "Tawlı-Qarabax"),
            ("sent_014020", 37, "Янина", "Yanina"),
            ("sent_015367", 9, "Ершов", "Yerşov"),
            ("sent_020602", 20, "Ершов", "Yerşov"),
            ("sent_000219", 30, "Флера", "Flyora"),
            ("sent_000329", 6, "Флера", "Flyora"),
            ("sent_000429", 13, "Флера", "Flyora"),
            ("sent_001070", 22, "Флера", "Flyora"),
            ("sent_001773", 12, "Флера", "Flyora"),
            ("sent_003467", 28, "Флера", "Flyora"),
            ("sent_004002", 21, "Флера", "Flyora"),
            ("sent_007933", 19, "Флера", "Flyora"),
            ("sent_009978", 22, "Флера", "Flyora"),
            ("sent_010409", 22, "Рожнева", "Rojnyova"),
            ("sent_011080", 12, "Венев", "Venyov"),
            ("sent_011912", 7, "микрозаемнар", "mikrozayomnar"),
            ("sent_011912", 28, "микрозаемнар", "mikrozayomnar"),
            ("sent_012534", 13, "Лигачев", "Ligaçov"),
            ("sent_013358", 10, "Флера", "Flyora"),
            ("sent_014390", 20, "Ревовканы", "Ryovovkanı"),
            ("sent_014535", 20, "Флера", "Flyora"),
            ("sent_018048", 35, "Флера", "Flyora"),
            ("sent_020822", 32, "Флера", "Flyora"),
            ("sent_027923", 15, "Флера", "Flyora"),
            ("sent_036627", 3, "Флера", "Flyora"),
            ("sent_003896", 21, "асфальтта", "asfalʼta"),
            ("sent_005915", 27, "активрак", "aktivraq"),
            ("sent_007947", 7, "активлашкан", "aktivlaşqan"),
            ("sent_009351", 13, "активлаштырачак", "aktivlaştıraçaq"),
            ("sent_009650", 20, "инсульттан", "insulʼtan"),
            ("sent_015333", 27, "авиатранспортта", "aviatransporta"),
            ("sent_028323", 37, "активрак", "aktivraq"),
            ("sent_004226", 17, "ендә", "endä"),
            ("sent_008091", 5, "ен", "en"),
            ("sent_009507", 42, "ерлек", "erlek"),
            ("sent_009756", 15, "е", "e"),
            ("sent_009756", 31, "е", "e"),
            ("sent_012085", 44, "е", "e"),
            ("sent_012085", 47, "е", "e"),
            ("sent_012085", 50, "е", "e"),
            ("sent_012085", 53, "е", "e"),
            ("sent_028053", 7, "ендә", "endä"),
            ("sent_025847", 0, "ендә", "endä"),
            ("sent_026724", 0, "есторларның", "estorlarnıñ"),
            ("sent_027245", 0, "ектрон", "ektron"),
            ("sent_026951", 36, "ен", "yen"),
            ("sent_027138", 0, "Концепция", "Kontseptsiya"),
            ("sent_025711", 15, "С", "C"),
            ("sent_026362", 0, "ЯЖК", "YJK"),
            ("sent_029130", 0, "ГТТӨҖ", "ĞTTÖC"),
            ("sent_027696", 13, "бишеллык", "bişyıllıq"),
            ("sent_028444", 23, "мәгүлүматларны", "mäğülümatlarnı"),
            ("sent_007742", 13, "Сардария", "Sardariya"),
            ("sent_011541", 1, "Полония", "Poloniya"),
            ("sent_001148", 28, "Подстанция", "Podstantsiya"),
            ("sent_005606", 27, "Сардария", "Sardariya"),
            ("sent_006064", 22, "яш", "yäş"),
            ("sent_009496", 20, "яш", "yäş"),
            ("sent_009496", 34, "яш", "yäş"),
            ("sent_016141", 27, "Яш", "Yäş"),
            ("sent_016141", 35, "Яш", "Yäş"),
            ("sent_007534", 3, "меңъеллык", "meñyıllıq"),
            ("sent_011362", 17, "күпъеллык", "küpyıllıq"),
            ("sent_015525", 4, "күпеллык", "küpyıllıq"),
            ("sent_025042", 27, "өчъеллык", "öçyıllıq"),
            ("sent_005435", 36, "тапшыруяки", "tapşıruyäki"),
            ("sent_007987", 11, "бу\xadен\xadча", "buyınça"),
            ("sent_007987", 18, "бу\xadен\xadча", "buyınça"),
            ("sent_007987", 30, "бу\xadен\xadча", "buyınça"),
            ("sent_008129", 3, "әл-асляф", "äl-asläf"),
            ("sent_008129", 6, "әл-ахляф", "äl-axläf"),
            ("sent_020059", 8, "тудырсаяки", "tudırsayäki"),
            ("sent_007427", 43, "авбзацында", "avbzasında"),
            ("sent_010042", 10, "суперлига", "superliga"),
            ("sent_010264", 36, "нәкь", "näq"),
            ("sent_021201", 40, "авбзацында", "avbzasında"),
            ("sent_026289", 39, "авбзацында", "avbzasında"),
            ("sent_005368", 17, "Булуге-л-гарәб", "Buluğe-l-ğaräb"),
            ("sent_005599", 44, "мәгнәсе", "mäğnäse"),
            ("sent_006269", 9, "сагәт", "sağät"),
            ("sent_006269", 33, "сагәт", "sağät"),
            ("sent_006789", 8, "гәнһәә", "ğänhää"),
            ("sent_006789", 15, "гәнһү", "ğänhü"),
            ("sent_006789", 30, "гәнһү", "ğänhü"),
            ("sent_006789", 38, "гәнһү", "ğänhü"),
            ("sent_008279", 29, "гәләс-саләәһ", "ğäläs-salääh"),
            ("sent_008279", 38, "гәләл-фәләәһ", "ğäläl-fälääh"),
            ("sent_008515", 2, "Җамигь", "Camiğ"),
            ("sent_008569", 0, "Җәмагәт", "Cämağät"),
            ("sent_008569", 26, "җәмагәт", "cämağät"),
            ("sent_008569", 29, "җәмагәт", "cämağät"),
            ("sent_019598", 32, "гәләс-саләәһ", "ğäläs-salääh"),
            ("sent_019598", 44, "гәләл-фәләәһ", "ğäläl-fälääh"),
            ("sent_026231", 7, "сагәт", "sağät"),
            ("sent_006119", 26, "изъяснительные", "izyasnitelʼnıye"),
            ("sent_007189", 23, "Сортсемовощь", "Sortsemovoşç"),
            ("sent_007340", 21, "таифәләре", "taʼifäläre"),
            ("sent_007372", 18, "ләй-йүәххируллаһү", "läy-yüʼäxxirullahü"),
            ("sent_007372", 21, "җәә-ә", "cää-ʼä"),
            ("sent_007763", 32, "таэмин", "taʼmin"),
            ("sent_008363", 20, "кәбаир", "käbaʼir"),
            ("sent_009051", 43, "әл-Маидә", "äl-Maʼidä"),
            ("sent_018785", 52, "сволочь", "svoloç"),
            ("sent_006745", 35, "ИНСПЕКЦИЯ", "İNSPEKTSİYA"),
            ("sent_008358", 12, "дирекция", "direktsiya"),
            ("sent_008639", 29, "энциклопедия", "entsiklopediya"),
            ("sent_010466", 3, "Энциклопедия", "Entsiklopediya"),
            ("sent_010466", 23, "энциклопедия", "entsiklopediya"),
            ("sent_006018", 14, "Концепт", "Kontsept"),
            ("sent_007499", 31, "охраняемую", "oxranyayemuyu"),
            ("sent_000838", 8, "ОЛАУ", "OLAU"),
            ("sent_002638", 25, "Олау", "Olau"),
            ("sent_005570", 17, "ПИЛЛАУ", "PİLLAU"),
            ("sent_006938", 1, "Кокчетауда", "Kokçetawda"),
            ("sent_005684", 8, "Килдебәкавыл", "Kildebäkawıl"),
            ("sent_005684", 15, "Килдебәкавыл", "Kildebäkawıl"),
            ("sent_027146", 26, "Килдебәкавыл", "Kildebäkawıl"),
            ("sent_027146", 36, "Килдебәкавыл", "Kildebäkawıl"),
            ("sent_005690", 19, "ОХОЧАЕ", "OXOÇAYE"),
            ("sent_005690", 23, "ОХОЧАЕ", "OXOÇAYE"),
            ("sent_008001", 32, "Язкилдедән", "Yazkildedän"),
            ("sent_009960", 14, "Шлезвиг-Голштиниядә", "Şlezvig-Golştiniädä"),
            ("sent_003276", 14, "Ганҗәви", "Gancäwi"),
            ("sent_003851", 16, "Еубасс", "Yeubass"),
            ("sent_004766", 41, "Люьлюьә", "Luʼluʼa"),
            ("sent_000458", 13, "Еһошафат", "Yehoşafat"),
            ("sent_002231", 7, "Немец", "Nemets"),
            ("sent_002654", 30, "Дәргяһ", "Därgäh"),
            ("sent_001269", 3, "Тәүфыйкъ", "Täwfıyq"),
            ("sent_001278", 14, "әл-Кәмали", "äl-Qämali"),
            ("sent_003316", 49, "Кәмали", "Qämali"),
            ("sent_005494", 21, "әл-Кәмали", "äl-Qämali"),
            ("sent_019700", 14, "Кәмали", "Qämali"),
            ("sent_007030", 21, "Гиниятуллович", "Ğiniätulloviç"),
            ("sent_011026", 17, "Гиниятуллинга", "Ğiniätullinğa"),
            ("sent_007126", 3, "Гәбдрәхим", "Ğäbdräxim"),
            ("sent_003924", 37, "Нугаев", "Nuğayev"),
            ("sent_005560", 39, "Енукидзе", "Yenukidze"),
            ("sent_005608", 9, "Ястребилов", "Yastrebilov"),
            ("sent_006549", 12, "Ергобәкнең", "Yergobäkneñ"),
            ("sent_007226", 16, "Сюняев", "Syunyayev"),
            ("sent_007881", 30, "Ерлан", "Yerlan"),
            ("sent_008251", 26, "Саляева", "Salyayeva"),
            ("sent_008566", 7, "Нугаев", "Nuğayev"),
            ("sent_009032", 14, "Яндекс", "Yandeks"),
            ("sent_009410", 11, "Яшина", "Yaşina"),
            ("sent_009864", 28, "Сюняев", "Syunyayev"),
            ("sent_012027", 30, "Нугаев", "Nuğayev"),
            ("sent_018174", 29, "Нугаев", "Nuğayev"),
            ("sent_020651", 8, "Нугаев", "Nuğayev"),
            ("sent_003088", 32, "ХӘСИЯНОВ", "XÄSİANOV"),
            ("sent_003148", 12, "Фомичев", "Fomiçov"),
            ("sent_004682", 23, "Демин", "Dyomin"),
            ("sent_005120", 23, "маневрда", "manyovrda"),
            ("sent_005398", 8, "Лихачев", "Lixaçov"),
            ("sent_005624", 27, "Макаенок", "Makayonok"),
            ("sent_005909", 6, "Озерный", "Ozyornıy"),
            ("sent_006122", 17, "керлинг", "kyorling"),
            ("sent_006530", 6, "Юкачева", "Yukaçova"),
            ("sent_006877", 9, "Толкачев", "Tolkaçov"),
            ("sent_007133", 40, "Щербачев", "Şçerbaçov"),
            ("sent_007772", 8, "Буденный", "Budyonnıy"),
            ("sent_007986", 34, "Демин", "Dyomin"),
            ("sent_008003", 23, "Толкачев", "Tolkaçov"),
            ("sent_008580", 16, "Буденный", "Budyonnıy"),
            ("sent_008945", 8, "Глезденевка", "Glezdenyovqa"),
            ("sent_008953", 18, "Чекмарев", "Çekmaryov"),
            ("sent_009246", 0, "Буденный", "Budyonnıy"),
            ("sent_009843", 22, "Моченов", "Moçonov"),
            ("sent_011113", 14, "Буденный", "Budyonnıy"),
            ("sent_012021", 1, "Лихачев", "Lixaçov"),
            ("sent_014750", 16, "Буденный", "Budyonnıy"),
            ("sent_017669", 10, "Буденный", "Budyonnıy"),
            ("sent_019723", 0, "Буденный", "Budyonnıy"),
            ("sent_019901", 20, "Буденный", "Budyonnıy"),
            ("sent_020239", 4, "Глезденев", "Glezdenyov"),
            ("sent_021592", 16, "Буденный", "Budyonnıy"),
            ("sent_021812", 12, "Буденный", "Budyonnıy"),
            ("sent_022094", 40, "Буденный", "Budyonnıy"),
            ("sent_000188", 25, "талябиһа", "taläbiha"),
            ("sent_000844", 27, "ля", "lä"),
            ("sent_000859", 9, "ляихә", "läʼixä"),
            ("sent_001225", 10, "кауля", "qawlä"),
            ("sent_001836", 25, "ляихәләремез", "läʼixäläremez"),
            ("sent_005723", 28, "ляихәләрнең", "läʼixälärneñ"),
            ("sent_012332", 1, "ляихәләрнең", "läʼixälärneñ"),
            ("sent_000073", 21, "җәә-ә", "cää-ʼä"),
            ("sent_000944", 11, "гәләйһиссәләм", "ğäläyhissäläm"),
            ("sent_001042", 18, "сүү-ә", "süü-ʼä"),
            ("sent_001861", 38, "риязаттыр", "riyazattır"),
            ("sent_003615", 5, "кубравия", "kubrawiä"),
            ("sent_000066", 32, "саир", "saʼir"),
            ("sent_000288", 10, "таваифе", "tawaʼife"),
            ("sent_001355", 22, "гәһедләрен", "ğähedlären"),
            ("sent_002895", 36, "Гашик", "Ğaşiq"),
            ("sent_003604", 31, "гакаид", "ğaqaʼid"),
            ("sent_005007", 9, "бинаән²", "binaʼän²"),
            ("sent_000205", 18, "уксе", "uksyo"),
            ("sent_001334", 0, "ен", "en"),
            ("sent_001553", 0, "езнең", "ezneñ"),
            ("sent_002184", 7, "күәт", "qüät"),
            ("sent_004078", 5, "купьеллык", "kupyıllıq"),
            ("sent_004984", 11, "е", "e"),
            ("sent_002646", 12, "Ehoшафатның", "Yehoşafatnıñ"),
            ("sent_002646", 13, "Еһошафат", "Yehoşafat"),
            ("sent_004488", 36, "сарреШа", "cappella"),
            ("sent_001283", 8, "ОС", "OC"),
            ("sent_001283", 24, "ОС", "OC"),
            ("sent_001337", 39, "В", "B"),
            ("sent_001337", 46, "АВ", "AB"),
            ("sent_012275", 33, "В", "B"),
            ("sent_001348", 38, "Н", "H"),
            ("sent_006084", 33, "С", "C"),
            ("sent_006274", 43, "в", "b"),
            ("sent_006274", 45, "с", "c"),
            ("sent_007282", 1, "у", "y"),
            ("sent_007282", 13, "у", "y"),
            ("sent_007282", 19, "Оху", "Oxy"),
            ("sent_007282", 26, "у", "y"),
            ("sent_007493", 37, "сәг", "säğ"),
            ("sent_007893", 4, "с", "c"),
            ("sent_008577", 14, "сәг", "säğ"),
            ("sent_008708", 27, "рх", "px"),
            ("sent_008808", 38, "е", "e"),
            ("sent_009037", 8, "е", "e"),
            ("sent_009339", 24, "Н", "H"),
            ("sent_009808", 16, "у", "y"),
            ("sent_010288", 2, "сәг", "säğ"),
            ("sent_011936", 6, "у", "y"),
            ("sent_011936", 25, "у", "y"),
            ("sent_011936", 39, "у", "y"),
            ("sent_012789", 29, "у", "y"),
            ("sent_018241", 12, "сәг", "säğ"),
            ("sent_020764", 16, "у", "y"),
            ("sent_020764", 21, "у", "y"),
            ("sent_020764", 26, "у", "y"),
            ("sent_021042", 44, "сәг", "säğ"),
            ("sent_021265", 38, "сәг.тән", "säğ.tän"),
            ("sent_023105", 18, "сәг", "säğ"),
            ("sent_025388", 18, "сәг", "säğ"),
            ("sent_028412", 16, "е", "e"),
            ("sent_000342", 13, "Гайнан", "Ğaynan"),
            ("sent_001245", 16, "Гайнан", "Ğaynan"),
            ("sent_001849", 15, "Гайнанов", "Ğaynanov"),
            ("sent_002014", 1, "Авзалованың", "Awzalovanıñ"),
            ("sent_002395", 13, "Гайнан", "Ğaynan"),
            ("sent_002606", 10, "Гайнан", "Ğaynan"),
            ("sent_003632", 19, "Авзаловалардан", "Awzalovalardan"),
            ("sent_004563", 29, "Гайнан", "Ğaynan"),
            ("sent_005815", 0, "Гайнан", "Ğaynan"),
            ("sent_006277", 24, "Гайнан", "Ğaynan"),
            ("sent_009745", 0, "Гайнан", "Ğaynan"),
            ("sent_010206", 30, "Гайнанов", "Ğaynanov"),
            ("sent_010954", 14, "Гайнан", "Ğaynan"),
            ("sent_011782", 6, "Гайнан", "Ğaynan"),
            ("sent_015134", 31, "Гайнан", "Ğaynan"),
            ("sent_024519", 3, "Гайнанов", "Ğaynanov"),
            ("sent_025937", 14, "Гайнан", "Ğaynan"),
            ("sent_006113", 31, "Еланчик", "Yelançik"),
            ("sent_006506", 2, "Гай", "Ğay"),
            ("sent_007158", 41, "Форуги", "Foruği"),
            ("sent_009057", 26, "Карлыбаев", "Qarlıbayev"),
            ("sent_000511", 23, "Мәсгүдә", "Mäsğüdä"),
            ("sent_003370", 21, "Тукаев", "Tuqayev"),
            ("sent_005935", 19, "Тукаев", "Tuqayev"),
            ("sent_008530", 44, "Әбделхалик", "Äbdelxaliq"),
            ("sent_008724", 30, "Мәсгүдә", "Mäsğüdä"),
            ("sent_008778", 45, "Әл-Әләк", "Äl-Äläq"),
            ("sent_009352", 1, "Гүбәйдә", "Ğübäydä"),
            ("sent_016269", 23, "Мәсгүдә", "Mäsğüdä"),
            ("sent_003154", 21, "Гимадетдин", "Ğimadetdin"),
            ("sent_006729", 29, "Вафеева", "Wafeyeva"),
            ("sent_007289", 34, "Канкаев", "Qanqayev"),
            ("sent_009072", 29, "Гимадутдинов", "Ğimadutdinov"),
            ("sent_009086", 24, "Гайсовна", "Ğaysovna"),
            ("sent_006633", 5, "Хаммаршельдның", "Xammarşolʼdnıñ"),
            ("sent_007346", 5, "берзенцейтунг", "byorzentseytung"),
            ("sent_012675", 14, "Хаммаршельд", "Xammarşolʼd"),
            ("sent_008055", 10, "Алена", "Alyona"),
            ("sent_008055", 11, "Семкина", "Syomkina"),
            ("sent_015838", 38, "Нефедов", "Nefyodov"),
            ("sent_003426", 14, "планерчыларның", "planyorçılarnıñ"),
            ("sent_005846", 26, "планерны", "planyornı"),
            ("sent_007974", 3, "Верхне-Тепловский", "Verxne-Tyoplovskiy"),
            ("sent_008691", 7, "планер", "planyor"),
            ("sent_008989", 8, "Товкалевка", "Tovkalevqa"),
            ("sent_013075", 25, "планерчылар", "planyorçılar"),
            ("sent_009397", 15, "Березовские", "Beryozovskiye"),
            ("sent_000670", 24, "автоцистернасын", "avtosisternasın"),
            ("sent_001453", 35, "автоцистерналар", "avtosisternalar"),
            ("sent_003379", 17, "автоцистернаны", "avtosisternanı"),
            ("sent_003849", 20, "автоцистернасын", "avtosisternasın"),
            ("sent_006346", 15, "автоцистерналар", "avtosisternalar"),
            ("sent_007361", 28, "автоцистернасы", "avtosisternası"),
            ("sent_008971", 43, "крючогын", "kryuçogın"),
            ("sent_013489", 31, "автоцистерналар", "avtosisternalar"),
            ("sent_013528", 31, "автоцистерна", "avtosisterna"),
            ("sent_014516", 26, "автоцистернасын", "avtosisternasın"),
            ("sent_016939", 20, "автоцистернасын", "avtosisternasın"),
            ("sent_018779", 32, "автоцистерналар", "avtosisternalar"),
            ("sent_002517", 7, "гуяки", "guyäki"),
            ("sent_006337", 28, "гәмбәр", "ğämbär"),
            ("sent_006621", 9, "гуяки", "guyäki"),
            ("sent_007174", 36, "Таблиги-Җәмаат", "Tabliği-Cämaat"),
            ("sent_007897", 34, "тәкдим", "täqdim"),
            ("sent_008589", 11, "тәкдимнәре", "täqdimnäre"),
            ("sent_008891", 9, "гәвами", "ğäwami"),
            ("sent_008891", 19, "гәвами", "ğäwami"),
            ("sent_009062", 22, "мөгәллимә", "möğällimä"),
            ("sent_009074", 7, "гуяки", "guyäki"),
            ("sent_009233", 7, "шөгелләнә", "şöğellänä"),
            ("sent_009414", 1, "тәкдим", "täqdim"),
            ("sent_009527", 39, "гәед", "ğäyed"),
            ("sent_009590", 34, "факиһлар", "faqihlar"),
            ("sent_010050", 3, "шөгелләрдә", "şöğellärdä"),
            ("sent_012150", 34, "мөгәллимә", "möğällimä"),
            ("sent_012917", 10, "шөгелендә", "şöğelendä"),
            ("sent_012997", 9, "гуяки", "guyäki"),
            ("sent_014893", 7, "мөгәллимнәр", "möğällimnär"),
            ("sent_019322", 2, "Пәйгәмбәребезнең", "Päyğämbärebezneñ"),
            ("sent_028670", 48, "тәкдим", "täqdim"),
            ("sent_006459", 16, "гаскорләре", "ğaskorläre"),
            ("sent_009432", 5, "Ишекагабаш", "İşekağabaş"),
            ("sent_000033", 5, "билгелеүне", "bilgelewne"),
            ("sent_000033", 11, "билгелеү", "bilgelew"),
            ("sent_000033", 14, "исеплеү", "iseplew"),
            ("sent_000033", 16, "түлеү", "tülew"),
            ("sent_000033", 29, "деүлет", "dewlet"),
            ("sent_000033", 37, "билгелеү", "bilgelew"),
            ("sent_000033", 39, "түлеү", "tülew"),
            ("sent_000452", 5, "дөүлөт", "döwlöt"),
            ("sent_001623", 37, "түлеү", "tülew"),
            ("sent_001840", 2, "деүләткә", "dewlätkä"),
            ("sent_002799", 24, "билеүге", "bilewge"),
            ("sent_002799", 37, "беялеү", "beyälew"),
            ("sent_005405", 44, "Робагыять", "Robağıyät"),
            ("sent_005621", 28, "төгөллөүгө", "tögöllöwgö"),
            ("sent_006086", 19, "түлеү", "tülew"),
            ("sent_006194", 6, "дэүлэт", "dewlet"),
            ("sent_006711", 19, "Алияровның", "Aliarovnıñ"),
            ("sent_008900", 32, "үтэү", "ütew"),
            ("sent_009566", 4, "үтеү", "ütew"),
            ("sent_017715", 5, "яшеү", "yäşew"),
            ("sent_017715", 15, "түлеү", "tülew"),
            ("sent_017715", 18, "деүлет", "dewlet"),
            ("sent_017715", 26, "түлеү", "tülew"),
            ("sent_018521", 36, "үгэүдән", "ügewdän"),
            ("sent_020936", 35, "дөүлөтенең", "döwlöteneñ"),
            ("sent_022558", 34, "езерлеүне", "ezerlewne"),
            ("sent_025774", 20, "деүләт", "dewlät"),
            ("sent_027111", 1, "яшеү", "yäşew"),
            ("sent_027111", 9, "түлеү", "tülew"),
            ("sent_027111", 16, "яшеү", "yäşew"),
            ("sent_027111", 19, "яшеү", "yäşew"),
            ("sent_029899", 5, "билгелеү", "bilgelew"),
            ("sent_029899", 7, "исеплеү", "iseplew"),
            ("sent_029899", 17, "деүлет", "dewlet"),
            ("sent_029899", 25, "билгелеү", "bilgelew"),
            ("sent_029899", 27, "түлеүне", "tülewne"),
            ("sent_005037", 28, "риязият", "riyaziät"),
            ("sent_005325", 17, "нояберендә", "noyäberendä"),
            ("sent_005500", 3, "Я-а", "Ya-a"),
            ("sent_005544", 24, "хабярляре", "xabärläre"),
            ("sent_006589", 11, "муафәкыять", "muafäqıyät"),
            ("sent_006850", 10, "риязият", "riyaziät"),
            ("sent_009251", 0, "еге", "ege"),
            ("sent_011535", 19, "ноябере", "noyäbere"),
            ("sent_011743", 20, "нояберендә", "noyäberendä"),
            ("sent_012702", 0, "Риязат", "Riyazat"),
            ("sent_012702", 23, "риязат", "riyazat"),
            ("sent_012702", 38, "риязаттыр", "riyazattır"),
            ("sent_014745", 18, "нояберендә", "noyäberendä"),
            ("sent_017720", 12, "нояберндәге", "noyäberndäge"),
            ("sent_019997", 20, "нояберендәге", "noyäberendäge"),
            ("sent_025417", 32, "нояберендәге", "noyäberendäge"),
            ("sent_006257", 56, "гаип", "ğaʼip"),
            ("sent_007271", 14, "Тәнаих", "Tänaʼix"),
            ("sent_008106", 17, "халь", "xäl"),
            ("sent_009841", 30, "гаиб", "ğaʼib"),
            ("sent_006483", 11, "Р", "P"),
            ("sent_006483", 13, "Р2", "P2"),
            ("sent_005968", 5, "КИУ", "QİU"),
            ("sent_006659", 0, "Ү-зыян", "Y-zıyan"),
            ("sent_011164", 0, "Ү-зыян", "Y-zıyan"),
            ("sent_007148", 23, "КИУ", "QİU"),
            ("sent_007356", 9, "БМКӘКБ", "BMQÄKB"),
            ("sent_010060", 8, "КИУ", "QİU"),
            ("sent_008781", 0, "е", "e"),
            ("sent_014764", 0, "е", "e"),
            ("sent_016457", 0, "е", "e"),
            ("sent_026098", 0, "е", "e"),
            ("sent_029206", 0, "е", "e"),
            ("sent_005511", 5, "Шмарев", "Şmaryov"),
            ("sent_015477", 44, "Шмарев", "Şmaryov"),
            ("sent_008357", 34, "Тархановка", "Tarxanovqa"),
            ("sent_008357", 42, "Сәхаповка", "Säxapovqa"),
            ("sent_006700", 21, "Кузьмичева", "Kuzʼmiçova"),
            ("sent_008706", 7, "Рогачев", "Rogaçov"),
            ("sent_009103", 10, "Кузьмичева", "Kuzʼmiçova"),
            ("sent_009108", 6, "Сычев", "Sıçov"),
            ("sent_014183", 8, "Сычев", "Sıçov"),
            ("sent_017208", 30, "Кузьмичева", "Kuzʼmiçova"),
            ("sent_018549", 12, "Кузьмичева", "Kuzʼmiçova"),
            ("sent_023927", 11, "Кузьмичева", "Kuzʼmiçova"),
            ("sent_004907", 17, "В.Г.Тимирясов", "V.Ğ.Timiryasov"),
            ("sent_006065", 53, "ЯД", "YD"),
            ("sent_008382", 12, "Со", "Co"),
            ("sent_005447", 32, "я", "ya"),
            ("sent_008619", 40, "я", "ya"),
            ("sent_008810", 18, "я", "ya"),
            ("sent_013458", 19, "я", "ya"),
            ("sent_003493", 21, "л-өлкәгә", "n-ölkägä"),
            ("sent_004390", 3, "ж", "c"),
            ("sent_000377", 8, "Касаев", "Qasayev"),
            ("sent_000377", 10, "Касаев", "Qasayev"),
            ("sent_025652", 6, "Рябовка", "Ryabovqa"),
            ("sent_008553", 30, "Жуковка", "Jukovqa"),
            ("sent_028865", 32, "Жуковка", "Jukovqa"),
            ("sent_023432", 1, "Әюповның", "Äyüpovnıñ"),
        ):
            with self.subTest(sample=sample, source=source):
                self.assertTrue(is_approved_spelling(sample, index, source, target))
                self.assertFalse(is_approved_spelling(sample, index + 1, source, target))
                self.assertFalse(is_approved_spelling("other", index, source, target))
        self.assertFalse(is_approved_spelling("sent_003851", 16, "Еубасс", "Kuzbass"))
        self.assertFalse(is_approved_spelling("sent_000377", 8, "Касай", "Qasayev"))
        self.assertFalse(is_approved_spelling("sent_008989", 8, "Товкалевка", "Tovkalyovqa"))
        self.assertFalse(is_approved_spelling("sent_015661", 23, "тәүфикъ-һидаятькә", "täwfiq-hidayatkä"))

    def test_title_case_russian_pronoun_requires_its_occurrence_review(self) -> None:
        from tatar_preannotator.training_export import _SentenceRecord, _convert_sentence

        token = {"text": "Я", "label": "RL", "homonym": True}
        decisions = {"я": "contextual_homonym"}
        for sample_id, position in (("sent_000181", 16), ("sent_005806", 7), ("sent_008619", 36)):
            with self.subTest(sample=sample_id):
                tokens = [token] * (position + 2)
                record = _SentenceRecord(sample_id, " ".join(["Я"] * len(tokens)), True, tokens)
                reviews = {
                    OccurrenceKey(sample_id, i): ContextualReview(sample_id, i, "я", "Ya", "RL")
                    for i in (position, position + 1)
                }
                approved = _convert_sentence(record, {}, reviews, PREFERRED_POLICY, decisions)
                self.assertEqual(approved.text.split(), ["YÄ"] * position + ["Ya", "YÄ"])
                self.assertIsNone(approved.capitalization_error)
                unreviewed = _convert_sentence(record, {}, {}, PREFERRED_POLICY, decisions)
                self.assertEqual(unreviewed.text.split(), ["YÄ"] * len(tokens))

    def test_title_case_damaged_place_requires_its_occurrence_review(self) -> None:
        from tatar_preannotator.training_export import _SentenceRecord, _convert_sentence

        sample = "sent_005500"
        source = "Я-а"
        tokens = [{"text": source, "label": "N"}] * 5
        record = _SentenceRecord(sample, " ".join([source] * 5), True, tokens)
        reviews = {
            OccurrenceKey(sample, i): ContextualReview(sample, i, "я-а", "Ya-a", "N")
            for i in (3, 4)
        }
        result = _convert_sentence(record, {}, reviews, PREFERRED_POLICY, {})
        self.assertEqual(result.text.split(), ["YÄ-a"] * 3 + ["Ya-a", "YA-a"])
        self.assertIsNone(result.capitalization_error)
        original = _convert_sentence(record, {}, {}, PREFERRED_POLICY, {})
        self.assertEqual(original.text.split(), ["YÄ-a"] * 5)

    def test_reviewed_ocr_case_uses_the_projected_glyph_at_its_occurrence(self) -> None:
        from tatar_preannotator.training_export import _SentenceRecord, _convert_sentence

        source = "шул исәптәΗ комплекслы"
        tokens = [{"text": word, "label": "N"} for word in source.split()]
        reviews = {
            OccurrenceKey("ocr", index): ContextualReview("ocr", index, word, latin, "N")
            for index, (word, latin) in enumerate([
                ("шул", "şul"), ("исәптән", "isäptän"), ("комплекслы", "komplekslı"),
            ])
        }
        record = _SentenceRecord("ocr", source, True, tokens)
        without_approval = _convert_sentence(record, {}, reviews, PREFERRED_POLICY, {})
        self.assertIsNotNone(without_approval.capitalization_error)
        with patch.dict(OCCURRENCE_SPELLING_EXCEPTIONS, {("ocr", 1, "исәптәΗ"): {"isäptän"}}):
            approved = _convert_sentence(record, {}, reviews, PREFERRED_POLICY, {})
        self.assertEqual(approved.text, "şul isäptän komplekslı")
        self.assertIsNone(approved.capitalization_error)

    def test_single_letter_requires_its_own_approved_review(self) -> None:
        cases = [
            ("sent_002941", 45, "я", "ya", "yä"),
            ("sent_002580", 19, "у", "y", "u"),
        ]
        for sample_id, approved_index, source, reviewed, ordinary in cases:
            token = {"text": source, "label": "N"}
            for index, has_review, expected in [
                (approved_index, True, reviewed),
                (approved_index, False, ordinary),
                (approved_index + 1, True, ordinary),
            ]:
                with self.subTest(source=source, index=index, has_review=has_review):
                    reviews = {}
                    if has_review:
                        reviews[OccurrenceKey(sample_id, index)] = ContextualReview(
                            sample_id, index, source, reviewed, "N",
                        )
                    result = resolve_training_token(
                        sample_id, index, token, {}, reviews, PREFERRED_POLICY, {source: "contextual_homonym"},
                    )
                    self.assertEqual(result.text, expected)

    def test_projection_point_requires_matching_review_and_label(self) -> None:
        sample = "sent_006483"
        for index, source, expected in (
            (11, "Р", "P"), (13, "Р2", "P2"), (13, "Р3", "R3"), (14, "Р2", "R2"),
        ):
            with self.subTest(index=index, source=source):
                token = {"text": source, "label": "U"}
                reviews = {OccurrenceKey(sample, index): ContextualReview(sample, index, "р", "P", "RL")}
                for ctx, target in ((reviews, expected), ({}, source.replace("Р", "R"))):
                    result = resolve_training_token(
                        sample, index, token, {}, ctx, PREFERRED_POLICY, {"р": "contextual_homonym"},
                    )
                    self.assertEqual(result.text, target)

    def test_export_uses_one_snapshot_across_a_committed_correction(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "corpus.sqlite", [{
                "id": "sample", "text": "Мин.", "tokens": [{"text": "Мин", "label": "N"}],
            }])
            output = root / "train.jsonl"
            save_reviewed_word(db, "мин", "min", "N")
            with closing(sqlite3.connect(db)) as writer:
                writer.execute("pragma journal_mode = wal")

                def correct_after_dictionary_read(*args, **kwargs):
                    reviewed = load_reviewed_words(*args, **kwargs)
                    with writer:
                        writer.execute("update samples set text = 'Шат!' where id = 'sample'")
                        writer.execute(
                            "update preannotation_state set tokens_json = ? where sample_id = 'sample'",
                            (json.dumps([{"text": "Шат", "label": "N"}]),),
                        )
                        writer.execute(
                            "insert into contextual_reviews values ('sample', 0, 'шат', 'şat', 'N', 'now')"
                        )
                    return reviewed

                with patch("tatar_preannotator.training_export.load_reviewed_words", correct_after_dictionary_read):
                    export_training_dataset(db, output)
            self.assertEqual(_read_jsonl(output), [{"id": "sample", "cyrillic": "Мин.", "zamanalif": "Min."}])
            export_training_dataset(db, output)
            self.assertEqual(_read_jsonl(output), [{"id": "sample", "cyrillic": "Шат!", "zamanalif": "Şat!"}])

    def test_many_failures_report_the_total_and_first_ten_samples(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "corpus.sqlite", [
                {"id": f"row_{i:02}", "text": "Мин.", "tokens": [{"text": "юк", "label": "N"}]}
                for i in reversed(range(13))
            ])
            with self.assertRaises(TrainingExportError) as caught:
                export_training_dataset(db, root / "train.jsonl", allow_empty=True)
            self.assertEqual(str(caught.exception).splitlines(), [
                "Conversion failed for 13 sentence(s):",
                *(f"  row_{i:02}: token 0 is missing or out of order: 'юк'" for i in range(10)),
                "  … 3 more",
            ])

    def test_export_rejects_destinations_that_are_the_source_database(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            output = root / "train.jsonl"
            db = _write_db(root / "train.jsonl.manifest.json", [{
                "id": "sample", "text": "OK", "tokens": [],
            }])
            alias = root / "alias"
            alias.hardlink_to(db)
            for destination in (db, alias, output, root / "new" / ".." / db.name):
                with self.subTest(destination=destination):
                    with self.assertRaisesRegex(TrainingExportError, "source database"):
                        export_training_dataset(db, destination)
                    with closing(sqlite3.connect(db)) as conn:
                        self.assertEqual(conn.execute("select text from samples").fetchone(), ("OK",))
                    self.assertFalse(output.exists())

    def test_tex_fraction_braces_are_distinct_from_unresolved_dsl(self) -> None:
        formula = r"$$ \frac{OD_{540}}{(0,01 \times \text{reaktsiyä waqıtı})} $$"
        _validate_resolved_sentence("formula", formula)
        with self.assertRaisesRegex(TrainingExportError, "unresolved DSL"):
            _validate_resolved_sentence("formula", formula + " {{E_GLIDE|unresolved}}")
        with self.assertRaisesRegex(TrainingExportError, "unresolved DSL"):
            _validate_resolved_sentence("text", "Qazan}}")

    def test_molar_energy_literals_preserve_values_and_the_source_unit(self) -> None:
        source = "(-855,0 кДж/моль $H_2$) (919,5 кДж/моль Cu)"
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [{
                "id": "sent_003510", "text": source, "tokens": [],
            }])
            output = root / "train.jsonl"
            export_training_dataset(database, output)
            self.assertEqual(_read_jsonl(output), [{
                "id": "sent_003510", "cyrillic": source,
                "zamanalif": "(-855,0 kJ/mol $H_2$) (919,5 kJ/mol Cu)",
            }])

    def test_reviewed_parcel_reference_preserves_joined_number_and_unit(self) -> None:
        source = "16:16:320701:588 булган 6г. мәйданлы."
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [{
                "id": "sent_028862", "text": source, "tokens": [
                    {"text": "булган", "label": "N"},
                    {"text": "мәйданлы", "label": "N"},
                ],
            }])
            save_reviewed_word(database, "булган", "bulğan", "N")
            output = root / "train.jsonl"
            export_training_dataset(database, output)
            self.assertEqual(_read_jsonl(output), [{
                "id": "sent_028862", "cyrillic": source,
                "zamanalif": "16:16:320701:588 bulğan 6g. mäydanlı.",
            }])

    def test_reviewed_units_keep_source_case_and_separators(self) -> None:
        source = "кВт, кВт-с, кВт·с, кДж, мкТл, МкВ/сәг., pH."
        tokens = ("кВт", "кВт-с", "кВт", "с", "кДж", "мкТл", "МкВ", "сәг", "pH")
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [{
                "id": "units",
                "text": source,
                "tokens": [{"text": token, "label": "RL"} for token in tokens],
            }])
            for word, spelling in (
                ("квт", "kvt"),
                ("квт-с", "kvt-s"),
                ("кдж", "kJ"),
                ("мктл", "mktl"),
                ("мкв", "mkv"),
                ("сәг", "säg"),
            ):
                save_reviewed_word(database, word, spelling, "RL")
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "units",
                "cyrillic": source,
                "zamanalif": "kVt, kVt-s, kVt·s, kJ, mkTl, MkV/säg., pH.",
            }])

    def test_reviewed_legal_references_preserve_punctuation_and_token_alignment(self) -> None:
        cases = (
            ("order", "№ ЯК-7-8/393@ боерыгы", "№ YAK-7-8/393@ boyırığı", "боерыгы"),
            ("notary", "п.б.РФ НК 333.24", "p.b.RF NK 333.24", "НК"),
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [
                {"id": sample_id, "text": source, "tokens": [{"text": token, "label": "RL"}]}
                for sample_id, source, _, token in cases
            ])
            save_reviewed_word(database, "боерыгы", "boyırığı", "N")
            save_reviewed_word(database, "нк", "nk", "RL")
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [
                {"id": sample_id, "cyrillic": source, "zamanalif": target}
                for sample_id, source, target, _ in sorted(cases)
            ])

    def test_reviewed_yacheyka_stem_keeps_suffix_and_compound_validation(self) -> None:
        self.assertTrue(spelling_matches("ячейкасы", "yaçeykası", PREFERRED_POLICY))
        self.assertTrue(spelling_matches("ячей-каларына", "yaçey-kalarına", PREFERRED_POLICY))
        self.assertTrue(spelling_matches("ячейкалы-дискалы", "yaçeykalı-diskalı", PREFERRED_POLICY))
        self.assertFalse(spelling_matches("ячейкасы", "yaçeyka", PREFERRED_POLICY))
        self.assertFalse(spelling_matches("ячейкалы-дискалы", "yaçeykalı-disk", PREFERRED_POLICY))

    def test_reviewed_gayep_stem_keeps_suffix_validation(self) -> None:
        self.assertTrue(spelling_matches("гаебе", "ğayebe", PREFERRED_POLICY))
        self.assertTrue(spelling_matches("гаеплеләрнең", "ğayeplelärneñ", PREFERRED_POLICY))
        self.assertFalse(spelling_matches("гаеплеләрнең", "ğayeplelär", PREFERRED_POLICY))

    def test_dotted_names_and_reviewed_sentences_keep_their_case(self) -> None:
        cases = (
            ("Ф.Ә.Ганиева", "ф.ә.ганиева", "f.ä.ğanieva", "F.Ä.Ğanieva"),
            ("Х.Бәди-гый", "х.бәди-гый", "x.bädi-ğıy", "X.Bädi-ğıy"),
            ("галәмин.Уәссаләтү", "галәмин.уәссаләтү", "ğalämin.uässalätü", "ğalämin.Uässalätü"),
            ("әҗмәгыйн.Бөтен", "әҗмәгыйн.бөтен", "äcmäğıyn.böten", "äcmäğıyn.Böten"),
            ("иде.Сөекле", "иде.сөекле", "ide.söyekle", "ide.Söyekle"),
            ("ДамирГарифуллиншигырьләре", "дамиргарифуллиншигырьләре", "damirğarifullinşiğırläre", "DamirĞarifullinşiğırläre"),
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": str(i), "text": source, "tokens": [{"text": source, "label": "N"}]}
                for i, (source, _, _, _) in enumerate(cases)
            ])
            for _, word, spelling, _ in cases:
                save_reviewed_word(db_path, word, spelling, "N")
            output = root / "training.jsonl"

            export_training_dataset(db_path, output)

            self.assertEqual(_read_jsonl(output), [
                {"id": str(i), "cyrillic": source, "zamanalif": target}
                for i, (source, _, _, target) in enumerate(cases)
            ])

    def test_paper_spelling_exports_with_reviewed_and_automatic_variants(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [{
                "id": "paper", "text": "Қәгазь, кагәздә.",
                "tokens": [{"text": word, "label": "N"} for word in ("Қәгазь", "кагәздә")],
            }])
            save_reviewed_word(db_path, "кәгазь", "qäğaz", "N")
            output = root / "training.jsonl"

            export_training_dataset(db_path, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "paper", "cyrillic": "Қәгазь, кагәздә.", "zamanalif": "Qäğaz, qağäzdä.",
            }])

    def test_reviewed_qa_spellings_keep_the_source_and_word_reading(self) -> None:
        forms = (("Қызыл", "Qızıl"), ("чықыб", "çıqıb"), ("Қантка", "Kantqa"), ("лиқа", "liqa"))
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            source = ", ".join(word for word, _ in forms) + "."
            database = _write_db(root / "db.sqlite", [{
                "id": "qa", "text": source,
                "tokens": [{"text": word, "label": "N"} for word, _ in forms],
            }])
            with closing(sqlite3.connect(database)) as conn, conn:
                save_word_resolution(conn, "кызыл", "contextual_homonym")
            output = root / "training.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "qa", "cyrillic": source,
                "zamanalif": ", ".join(target for _, target in forms) + ".",
            }])

    def test_reviewed_kanil_soft_sign_keeps_the_source_qa(self) -> None:
        source = "Инженер Исхаков, стахановчы Қанильский."
        forms = (
            ("Инженер", "инженер", "injener"),
            ("Исхаков", "исхаков", "isxakov"),
            ("стахановчы", "стахановчы", "staxanovçı"),
            ("Қанильский", "канильский", "kanilʼskiy"),
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [{
                "id": "sent_012498",
                "text": source,
                "tokens": [{"text": word, "label": "RL"} for word, _, _ in forms],
            }])
            for _, word, spelling in forms:
                save_reviewed_word(database, word, spelling, "RL")
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "sent_012498",
                "cyrillic": source,
                "zamanalif": "İnjener İsxakov, staxanovçı Kanilʼskiy.",
            }])

    def test_reviewed_k_variants_in_abbreviations_keep_source_and_suffixes(self) -> None:
        forms = (
            ("АҚШ", "AQŞ"),
            ("АҚШта", "AQŞta"),
            ("АҚШтан", "AQŞtan"),
            ("АКШтан", "AQŞtan"),
            ("БҮБҚ", "BÜBK"),
            ("БҮБҚның", "BÜBKnıñ"),
            ("ҮҚ", "ÜK"),
            ("ҮҚның", "ÜKnıñ"),
            ("ҮҜның", "ÜKnıñ"),
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            source = ", ".join(word for word, _ in forms) + "."
            db_path = _write_db(root / "zamanalif.sqlite", [{
                "id": "abbreviations",
                "text": source,
                "tokens": [{"text": word, "label": "N"} for word, _ in forms],
            }])
            for word, spelling in (("акш", "aqş"), ("акшта", "aqşta"), ("акштан", "aqştan")):
                save_reviewed_word(db_path, word, spelling, "N")
            output = root / "training.jsonl"

            export_training_dataset(db_path, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "abbreviations",
                "cyrillic": source,
                "zamanalif": ", ".join(target for _, target in forms) + ".",
            }])

    def test_reviewed_native_roots_export_with_exact_cinayat_exception(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            cases = (
                ("тоемчанлыгының", "toyımçanlığınıñ"),
                ("җинаятьләренә", "cinayätlärenä"),
            )
            db = _write_db(root / "db.sqlite", [
                {"id": source, "text": source + ".", "tokens": [{"text": source, "label": "N"}]}
                for source, _ in cases
            ])
            for source, target in cases:
                save_reviewed_word(db, source, target, "N")
            output = root / "training.jsonl"
            export_training_dataset(db, output)
            self.assertEqual(
                {(row["cyrillic"], row["zamanalif"]) for row in _read_jsonl(output)},
                {(source + ".", target + ".") for source, target in cases},
            )
            with closing(sqlite3.connect(db)) as connection, connection:
                for source, _ in cases:
                    row = connection.execute(
                        "select s.text, p.tokens_json from samples s join preannotation_state p "
                        "on s.id=p.sample_id where s.id=?", (source,),
                    ).fetchone()
                    self.assertEqual(row[0], source + ".")
                    self.assertEqual(json.loads(row[1]), [{"text": source, "label": "N"}])
        self.assertTrue(is_approved_spelling("any", 0, "җинаятьләренә", "cinayätlärenä"))
        self.assertFalse(is_approved_spelling("any", 0, "җинаятьләренә", "cinayätlärendä"))
        self.assertFalse(is_approved_spelling("any", 0, "җинаятьләрендә", "cinayätlärendä"))

    def test_reviewed_shihapova_occurrence_retains_source_and_has_exact_scope(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            tokens = [{"text": "эш", "label": "N"} for _ in range(21)]
            tokens.append({"text": "Шићапова", "label": "N"})
            text = "эш " * 21 + "Шићапова."
            db = _write_db(root / "db.sqlite", [{
                "id": "sent_006932", "text": text, "tokens": tokens,
            }])
            with closing(sqlite3.connect(db)) as connection, connection:
                ensure_contextual_review_schema(connection)
                connection.execute(
                    "insert into contextual_reviews values (?, ?, ?, ?, ?, ?)",
                    ("sent_006932", 21, "шићапова", "şihapova", "N", "now"),
                )
            output = root / "training.jsonl"
            export_training_dataset(db, output)
            row = _read_jsonl(output)[0]
            self.assertEqual((row["cyrillic"], row["zamanalif"]), (text, "eş " * 21 + "Şihapova."))
            with closing(sqlite3.connect(db)) as connection, connection:
                self.assertEqual(connection.execute("select text from samples").fetchone()[0], text)
                self.assertEqual(json.loads(connection.execute(
                    "select tokens_json from preannotation_state"
                ).fetchone()[0]), tokens)
            for sample, index, source, target in (
                ("other", 21, "Шићапова", "Şihapova"),
                ("sent_006932", 20, "Шићапова", "Şihapova"),
                ("sent_006932", 21, "Шиһапова", "Şihapova"),
                ("sent_006932", 21, "Шићапова", "Şiapova"),
            ):
                self.assertFalse(is_approved_spelling(sample, index, source, target))

    def test_reviewed_kamaz_family_keeps_source_and_lowercase_endings(self) -> None:
        cases = [
            ("КамАЗ", "kamaz", "KamAZ"),
            ("КамАЗның", "kamaznıñ", "KamAZnıñ"),
            ("КамАЗлар", "kamazlar", "KamAZlar"),
            ("КамАЗны", "kamaznı", "KamAZnı"),
            ("КамАЗ-Капитал", "kamaz-kapital", "KamAZ-Kapital"),
            ("«КамАЗ»", "kamaz", "«KamAZ»"),
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [
                {"id": source, "text": source + ".", "tokens": [{"text": source, "label": "RL"}]}
                for source, _, _ in cases
            ])
            for source, review, _ in cases:
                save_reviewed_word(db, source.strip("«»").lower(), review, "RL")
            with closing(sqlite3.connect(db)) as conn, conn:
                before = {table: conn.execute(f"select * from {table} order by 1").fetchall()
                          for table in ("samples", "preannotation_state", "reviewed_words")}
            export_training_dataset(db, root / "train.jsonl")
            self.assertEqual(
                {row["id"]: (row["cyrillic"], row["zamanalif"]) for row in _read_jsonl(root / "train.jsonl")},
                {source: (source + ".", expected + ".") for source, _, expected in cases},
            )
            with closing(sqlite3.connect(db)) as conn, conn:
                for table, rows in before.items():
                    self.assertEqual(conn.execute(f"select * from {table} order by 1").fetchall(), rows)

    def test_kamaz_casing_does_not_change_other_source_cases_or_letters(self) -> None:
        from tatar_preannotator.training_export import _apply_source_case

        for source, target, expected in (
            ("Камаз", "kamaz", "Kamaz"),
            ("КАМАЗ", "kamaz", "KAMAZ"),
            ("камаз", "kamaz", "kamaz"),
            ("МосКамАЗ", "moskamaz", "moskamaz"),
            ("КамАЗ", "qamaz", "qamaz"),
            ("КамАЗ", "KamAZ", "KamAZ"),
            ("КамАЗов", "kamazov", "KamAZov"),
        ):
            with self.subTest(source=source, target=target):
                self.assertEqual(_apply_source_case(source, target), expected)

    def test_uppercase_stems_keep_lowercase_suffixes_and_reviewed_letters(self) -> None:
        cases = [
            ("АКШның", "aqşnıñ", "N", "AQŞnıñ"),
            ("СССРның", "sssrnıñ", "RL", "SSSRnıñ"),
            ("КПССның", "kpssnıñ", "RL", "KPSSnıñ"),
            ("РСФСРның", "rsfsrnıñ", "RL", "RSFSRnıñ"),
            ("ВЛКСМның", "vlksmnıñ", "RL", "VLKSMnıñ"),
            ("ДНКасында", "dnkasında", "RL", "DNKasında"),
            ("МИДның", "midnıñ", "RL", "MİDnıñ"),
            ("ГКның", "ğqnıñ", "N", "ĞQnıñ"),
            ("АКШның-СССРның", "aqşnıñ-sssrnıñ", "N", "AQŞnıñ-SSSRnıñ"),
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [
                {"id": source, "text": source + ".", "tokens": [{"text": source, "label": origin}]}
                for source, _, origin, _ in cases
            ])
            for source, review, origin, _ in cases:
                save_reviewed_word(db, source.lower(), review, origin)
            with closing(sqlite3.connect(db)) as conn, conn:
                before = {table: conn.execute(f"select * from {table} order by 1").fetchall()
                          for table in ("samples", "preannotation_state", "reviewed_words")}
            export_training_dataset(db, root / "train.jsonl")
            self.assertEqual(
                {row["id"]: (row["cyrillic"], row["zamanalif"]) for row in _read_jsonl(root / "train.jsonl")},
                {source: (source + ".", expected + ".") for source, _, _, expected in cases},
            )
            with closing(sqlite3.connect(db)) as conn, conn:
                for table, rows in before.items():
                    self.assertEqual(conn.execute(f"select * from {table} order by 1").fetchall(), rows)

    def test_uppercase_prefix_case_stays_within_the_reviewed_scope(self) -> None:
        from tatar_preannotator.training_export import _apply_source_case

        for source, target in (
            ("ИнтелСет", "intelset"), ("ЕГРЮЛның", "yegryulnıñ"),
            ("ЦКның", "tsknıñ"), ("АКШның", "abşnıñ"),
        ):
            with self.subTest(source=source):
                self.assertEqual(_apply_source_case(source, target), target)
        self.assertEqual(_apply_source_case("АКШның", "AQŞnıñ"), "AQŞnıñ")
        self.assertEqual(_apply_source_case("Акшның", "aqşnıñ"), "Aqşnıñ")
        self.assertEqual(_apply_source_case("Ц20", "ts20"), "Ts20")

    def test_reviewed_model_identifier_case_preserves_digits_and_source(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            text = "Ц20, «Ц20»; (Ц20), Ц201 — Ц-20; ц20, ЦИРК."
            words = ("Ц20", "«Ц20»", "(Ц20)", "Ц201", "Ц-20", "ц20", "ЦИРК")
            db = _write_db(root / "db.sqlite", [{
                "id": "models", "text": text,
                "tokens": [{"text": word, "label": "RL"} for word in words],
            }])
            export_training_dataset(db, root / "train.jsonl")
            self.assertEqual(_read_jsonl(root / "train.jsonl"), [{
                "id": "models", "cyrillic": text,
                "zamanalif": "Ts20, «Ts20»; (Ts20), TS201 — TS-20; ts20, SİRK.",
            }])
            with closing(sqlite3.connect(db)) as conn, conn:
                self.assertEqual(conn.execute("select text from samples").fetchone()[0], text)
                self.assertEqual(
                    [token["text"] for token in json.loads(conn.execute(
                        "select tokens_json from preannotation_state"
                    ).fetchone()[0])], list(words),
                )

    def test_model_casing_gate_accepts_only_the_approved_case(self) -> None:
        from tatar_preannotator.training_export import _capitalization_matches

        self.assertTrue(_capitalization_matches("Ц20", "Ts20", "RL"))
        self.assertTrue(_capitalization_matches("«Ц20»", "«Ts20»", "RL"))
        for target in ("TS20", "ts20", "tS20"):
            with self.subTest(target=target):
                self.assertFalse(_capitalization_matches("Ц20", target, "RL"))
        self.assertTrue(_capitalization_matches("Ц201", "TS201", "RL"))
        self.assertFalse(_capitalization_matches("Ц201", "Ts201", "RL"))

    def test_celsius_export_matches_across_annotation_boundaries_and_source_scripts(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            text = "37 °С; 140°С; 37 °C. С."
            db = _write_db(root / "db.sqlite", [
                {"id": "whole", "text": text, "tokens": [
                    {"text": word, "label": "U"}
                    for word in ("°С", "140°С", "°C", "С")
                ]},
                {"id": "split", "text": text, "tokens": [
                    {"text": word, "label": "U"}
                    for word in ("С", "С", "С")
                ]},
                {"id": "gaps", "text": text, "tokens": [{"text": "С.", "label": "N"}]},
            ])
            with closing(sqlite3.connect(db)) as conn, conn:
                before = conn.execute("select * from samples order by id").fetchall()
                before_tokens = conn.execute(
                    "select sample_id, tokens_json from preannotation_state order by sample_id"
                ).fetchall()
            summary = export_training_dataset(db, root / "train.jsonl")
            rows = _read_jsonl(root / "train.jsonl")
            self.assertEqual(summary.exported_count, 1)
            self.assertEqual(json.loads(summary.manifest_path.read_text())["counts"]["duplicate_pairs"], 2)
            self.assertEqual({row["cyrillic"] for row in rows}, {text})
            self.assertEqual({row["zamanalif"] for row in rows}, {"37 °C; 140°C; 37 °C. S."})
            with closing(sqlite3.connect(db)) as conn, conn:
                self.assertEqual(conn.execute("select * from samples order by id").fetchall(), before)
                self.assertEqual(conn.execute(
                    "select sample_id, tokens_json from preannotation_state order by sample_id"
                ).fetchall(), before_tokens)

    def test_celsius_projection_uses_full_source_context_for_partial_tokens(self) -> None:
        from tatar_preannotator.training_export import _SentenceRecord, _convert_sentence

        for text in ("55°С.Ш.", "°Сүз"):
            with self.subTest(text=text):
                value = _convert_sentence(
                    _SentenceRecord("not_celsius", text, True, [{"text": "°С", "label": "N"}]),
                    {}, {}, {}, {},
                )
                self.assertEqual(value.text, text.replace("°С", "°S"))

    def test_target_validation_rejects_cyrillic_outside_the_tatar_alphabet(self) -> None:
        for char in ("Қ", "қ", "І", "і", "ғ", "ҡ", "ѵ", "ћ", "ӊ", "\u0483", "\ua640"):
            with self.subTest(char=char):
                with self.assertRaisesRegex(TrainingExportError, "unresolved Cyrillic"):
                    _validate_resolved_sentence("foreign", f"latin {char} target")

    def test_unicode_validation_retains_latin_math_and_standalone_sign_references(self) -> None:
        _validate_resolved_sentence("valid", "Ğälim, İIıi ñşçöü; α + β = Ω²; (ъ), (ь).")
        for value in ("aь", "ъa", "ь_", "ъ1", "ть"):
            with self.subTest(value=value):
                with self.assertRaisesRegex(TrainingExportError, "unresolved Cyrillic"):
                    _validate_resolved_sentence("not_reference", value)

    def test_foreign_cyrillic_rejection_preserves_existing_export_and_source(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [{
                "id": "foreign", "text": "Қ", "tokens": [],
            }])
            output = root / "train.jsonl"
            manifest = Path(str(output) + ".manifest.json")
            output.write_text("previous dataset\n", encoding="utf-8")
            manifest.write_text("previous manifest\n", encoding="utf-8")
            with self.assertRaisesRegex(TrainingExportError, "unresolved Cyrillic"):
                export_training_dataset(db, output)
            self.assertEqual(output.read_text(encoding="utf-8"), "previous dataset\n")
            self.assertEqual(manifest.read_text(encoding="utf-8"), "previous manifest\n")
            with closing(sqlite3.connect(db)) as conn, conn:
                self.assertEqual(conn.execute("select text from samples").fetchone()[0], "Қ")

    def test_isolated_i_literals_are_distinct_from_phonetic_tatar_i(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            text = "І һәм И; «ІІ1/2»лы."
            db = _write_db(root / "db.sqlite", [
                {"id": "tokens", "text": text, "tokens": [
                    {"text": "І", "label": "U"},
                    {"text": "һәм", "label": "N"},
                    {"text": "И", "label": "N"},
                    {"text": "ІІ1/2", "label": "U"},
                    {"text": "лы", "label": "N"},
                ]},
                {"id": "gaps", "text": text, "tokens": [
                    {"text": "һәм", "label": "N"},
                    {"text": "И", "label": "N"},
                    {"text": "лы", "label": "N"},
                ]},
                {"id": "attached", "text": "«ІІ1/2»лы.", "tokens": [
                    {"text": "«ІІ1/2»лы", "label": "N"},
                ]},
            ])
            summary = export_training_dataset(db, root / "train.jsonl")
            rows = {row["id"]: row for row in _read_jsonl(root / "train.jsonl")}
            self.assertEqual(summary.exported_count, 2)
            self.assertEqual(json.loads(summary.manifest_path.read_text())["counts"]["duplicate_pairs"], 1)
            self.assertEqual(rows["gaps"]["cyrillic"], text)
            self.assertEqual(rows["gaps"]["zamanalif"], "I häm İ; «II1/2»lı.")
            self.assertEqual(rows["attached"]["zamanalif"], "«II1/2»lı.")

    def test_roman_literals_export_identically_across_annotation_boundaries(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            text = "«ХІХ»–ХХІ; ІІ, ХХIХ!"
            db = _write_db(root / "db.sqlite", [
                {"id": "whole", "text": text, "tokens": [
                    {"text": word, "label": "U"}
                    for word in ("ХІХ", "ХХІ", "ІІ", "ХХIХ")
                ]},
                {"id": "split", "text": text, "tokens": [
                    {"text": word, "label": "U"}
                    for word in ("Х", "І", "Х", "ХХІ", "ІІ", "ХХIХ")
                ]},
                {"id": "gaps", "text": text, "tokens": []},
            ])
            with closing(sqlite3.connect(db)) as conn, conn:
                before = conn.execute("select * from samples order by id").fetchall()
                before_tokens = conn.execute(
                    "select sample_id, tokens_json from preannotation_state order by sample_id"
                ).fetchall()
            summary = export_training_dataset(db, root / "train.jsonl")
            rows = _read_jsonl(root / "train.jsonl")
            self.assertEqual(summary.exported_count, 1)
            self.assertEqual(json.loads(summary.manifest_path.read_text())["counts"]["duplicate_pairs"], 2)
            self.assertEqual({row["cyrillic"] for row in rows}, {text})
            self.assertEqual({row["zamanalif"] for row in rows}, {"«XIX»–XXI; II, XXIX!"})
            with closing(sqlite3.connect(db)) as conn, conn:
                self.assertEqual(conn.execute("select * from samples order by id").fetchall(), before)
                self.assertEqual(conn.execute(
                    "select sample_id, tokens_json from preannotation_state order by sample_id"
                ).fetchall(), before_tokens)

    def test_roman_suffix_in_reviewed_name_preserves_lexical_review(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [{
                "id": "name", "text": "Горки-ІІ.",
                "tokens": [{"text": "Горки-ІІ", "label": "RL"}],
            }])
            save_reviewed_word(db, "горки", "gorki", "RL")
            export_training_dataset(db, root / "train.jsonl")
            self.assertEqual(_read_jsonl(root / "train.jsonl")[0]["zamanalif"], "Gorki-II.")

    def test_roman_projection_does_not_approve_an_unreviewed_word(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [{
                "id": "pending", "text": "ХІХ мәгълүмат.", "tokens": [
                    {"text": "ХІХ", "label": "U"},
                    {"text": "мәгълүмат", "label": "N"},
                ],
            }])
            summary = export_training_dataset(db, root / "train.jsonl", allow_empty=True)
            self.assertEqual(summary.exported_count, 0)
            self.assertEqual(summary.skipped_count, 1)

    @patch.dict(WORD_SPELLING_EXCEPTIONS, {"сәгать": {"säğät"}})
    def test_existing_mixed_vowel_review_keeps_approved_vowels(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [{
                "id": "reviewed", "text": "Сәгать.",
                "tokens": [{"text": "Сәгать", "label": "N"}],
            }])
            save_reviewed_word(db, "сәгать", "säğät", "N")
            summary = export_training_dataset(db, root / "train.jsonl")
            self.assertEqual(summary.exported_count, 1)
            self.assertEqual(_read_jsonl(root / "train.jsonl")[0]["zamanalif"], "Säğät.")

    @patch.dict(WORD_SPELLING_EXCEPTIONS, {"идарә": {"idärä"}})
    def test_native_mixed_harmony_auto_converts_only_when_origin_independent(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "automatic",
                        "text": "Елның тарихи ҮЗАРА.",
                        "tokens": [
                            {"text": "Елның", "label": "N"},
                            {"text": "тарихи", "label": "N"},
                            {"text": "ҮЗАРА", "label": "N"},
                        ],
                    },
                    {
                        "id": "blocked",
                        "text": "Тарихи мәгълүмат.",
                        "tokens": [
                            {"text": "Тарихи", "label": "N"},
                            {"text": "мәгълүмат", "label": "N"},
                        ],
                    },
                    {
                        "id": "reviewed",
                        "text": "Идарә.",
                        "tokens": [{"text": "Идарә", "label": "N"}],
                    },
                ],
            )
            save_reviewed_word(db_path, "идарә", "idarä", "N")
            with closing(sqlite3.connect(db_path)) as conn, conn:
                conn.execute(
                    """
                    insert into reviewed_word_variants(
                        normalized_word, position, zamanalif, policies_json, updated_at
                    ) values ('идарә', 0, 'idärä', '[{}]', 'now')
                    """
                )
            summary = export_training_dataset(db_path, root / "train.jsonl")
            rows = _read_jsonl(root / "train.jsonl")
            manifest = json.loads(summary.manifest_path.read_text(encoding="utf-8"))

        self.assertEqual(
            [(row["id"], row["zamanalif"]) for row in rows],
            [("automatic", "Yılnıñ tarixi ÜZARA."), ("reviewed", "İdärä.")],
        )
        self.assertEqual(manifest["skipped_by_reason"], {"mixed_harmony_word": 1})
        self.assertEqual(summary.exported_count, 2)
        self.assertEqual(summary.skipped_count, 1)

    def test_unreviewed_origin_independent_hamza_exports_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [{"id": "hamza", "text": "Тәэсирендә мәсьәлә.", "tokens": [
                    {"text": "Тәэсирендә", "label": "N"},
                    {"text": "мәсьәлә", "label": "N"},
                ]}],
            )
            summary = export_training_dataset(db_path, root / "train.jsonl")
            self.assertEqual(summary.exported_count, 1)
            self.assertEqual(_read_jsonl(root / "train.jsonl")[0]["zamanalif"], "Täʼsirendä mäsʼälä.")

    def test_exports_reviewed_literal_cyrillic_sign_references(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [{"id": "signs", "text": "(ь) һәм (ъ).", "tokens": [
                    {"text": "ь", "label": "N"},
                    {"text": "һәм", "label": "N"},
                    {"text": "ъ", "label": "N"},
                ]}],
            )
            save_reviewed_word(db_path, "ь", "ь", "N")
            save_reviewed_word(db_path, "ъ", "ъ", "N")
            summary = export_training_dataset(db_path, root / "train.jsonl")
            self.assertEqual(summary.exported_count, 1)
            self.assertEqual(_read_jsonl(root / "train.jsonl")[0]["zamanalif"], "(ь) häm (ъ).")

    def test_internal_quotes_are_preserved_after_shared_word_conversion(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "clean",
                        "text": "Турындагы.",
                        "tokens": [{"text": "Турындагы", "label": "N"}],
                    },
                    {
                        "id": "curly",
                        "text": "Турында”гы.",
                        "tokens": [{"text": "Турында”гы", "label": "N"}],
                    },
                    {
                        "id": "guillemet",
                        "text": "Турында»гы.",
                        "tokens": [{"text": "Турында»гы", "label": "N"}],
                    },
                    {
                        "id": "reviewed_loanword",
                        "text": "Крайова»ның.",
                        "tokens": [{"text": "Крайова»ның", "label": "RL"}],
                    },
                    {
                        "id": "reviewed_stem",
                        "text": "«Тасфире әфкяр»дә.",
                        "tokens": [
                            {"text": "Тасфире", "label": "N"},
                            {"text": "әфкяр»дә", "label": "U"},
                        ],
                    },
                ],
            )
            save_reviewed_word(db_path, "крайованың", "krayovanıñ", "RL")
            save_reviewed_word(db_path, "әфкярдә", "äfqärdä", "U")

            summary = export_training_dataset(db_path, root / "train.jsonl")
            rows = _read_jsonl(root / "train.jsonl")

        self.assertEqual(summary.exported_count, 5)
        self.assertEqual(
            [row["zamanalif"] for row in rows],
            ["Turındağı.", "Turında”ğı.", "Turında»ğı.", "Krayova»nıñ.", "«Tasfire äfqär»dä."],
        )

    def test_reviewed_editorial_marks_are_restored_at_letter_boundaries(self) -> None:
        cases = (
            ("bracket", "гүаһла[р]", "güahla[r]", "N"),
            ("quote", "«җәһел»-ләре", "«cähel»-läre", "N"),
            ("word_formation", "гидрация+ләү", "gidratsiä+läw", "U"),
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [
                {"id": sample_id, "text": source, "tokens": [{"text": source, "label": origin}]}
                for sample_id, source, _, origin in cases
            ])
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [
                {"id": sample_id, "cyrillic": source, "zamanalif": target}
                for sample_id, source, target, _ in cases
            ])

    def test_reviewed_apostrophes_in_loanwords_use_the_hard_sign_spelling(self) -> None:
        source = "«об'ектларын», об'ектларны, об'ектларына, об’ектларын, об'единениесе."
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [{
                "id": "loanwords",
                "text": source,
                "tokens": [
                    {"text": token, "label": "RL"}
                    for token in ("об'ектларын", "об'ектларны", "об'ектларына", "об’ектларын", "об'единениесе")
                ],
            }])
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "loanwords",
                "cyrillic": source,
                "zamanalif": "«obyektların», obyektlarnı, obyektlarına, obyektların, obyedineniese.",
            }])

    def test_reviewed_name_preserves_written_apostrophe_and_uses_artanyan(self) -> None:
        source = "д'Артаньян, д'Артаньянның."
        forms = (
            ("д'Артаньян", "dʼartanʼyan"),
            ("д'Артаньянның", "dʼartanʼyannıñ"),
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [{
                "id": "name",
                "text": source,
                "tokens": [{"text": word, "label": "RL"} for word, _ in forms],
            }])
            for word, dsl in forms:
                save_reviewed_word(database, word.lower(), dsl, "RL")
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "name",
                "cyrillic": source,
                "zamanalif": "d'Artanyan, d'Artanyannıñ.",
            }])

    def test_reviewed_names_preserve_glides_and_marked_softness(self) -> None:
        forms = (
            ("Илья", "ilʼya", "İlʼya"),
            ("пгтВасильево", "pgtvasilʼyevo", "pgtVasilʼyevo"),
            ("ВАСИЛЬЕВСКАЯны", "vasilʼyevskayanı", "VASİLʼYEVSKAYAnı"),
            ("УЛЬЯНОВның", "ulʼyanovnıñ", "ULʼYANOVnıñ"),
            ("Массильи", "massilyi", "Massilyi"),
            ("Тассиньи", "tassinyi", "Tassinyi"),
            ("Мундиньо", "mundinʼo", "Mundinʼo"),
            ("Мурильоның", "murilʼonıñ", "Murilʼonıñ"),
            ("Ольга", "olʼga", "Olʼga"),
            ("Польша", "polʼşa", "Polʼşa"),
            ("Харьков", "xarʼkov", "Xarʼkov"),
            ("Севастопольдә", "sevastopolʼdä", "Sevastopolʼdä"),
            ("Нью-Йорк", "nyu-york", "Nyu-York"),
        )
        source = ", ".join(word for word, _, _ in forms) + "."
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [{
                "id": "names",
                "text": source,
                "tokens": [{"text": word, "label": "RL"} for word, _, _ in forms],
            }])
            for word, spelling, _ in forms:
                save_reviewed_word(database, word.lower(), spelling, "RL")
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "names",
                "cyrillic": source,
                "zamanalif": ", ".join(target for _, _, target in forms) + ".",
            }])

    def test_reviewed_transcriptions_use_spelling_apostrophes(self) -> None:
        source = "«уз'ым», «Хәй’йә»."
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [{
                "id": "transcriptions",
                "text": source,
                "tokens": [{"text": word, "label": "N"} for word in ("уз'ым", "Хәй’йә")],
            }])
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "transcriptions",
                "cyrillic": source,
                "zamanalif": "«uzʼım», «Xäyʼyä».",
            }])

    def test_reviewed_initialisms_keep_stem_case_and_suffixes(self) -> None:
        forms = (
            ("ЕГИССОга", "YEGİSSOğa"),
            ("ЮХИДИ", "YuXİDİ"),
            ("ЕГРИП", "YEGRİP"),
            ("ЕГРИПка", "YEGRİPqa"),
            ("ЕГРИПКА", "YEGRİPQA"),
            ("ЕГРП-да", "YEGRP-da"),
            ("ЕГРЮЛГА", "YEGRYULĞA"),
            ("ЕГРЮЛдан", "YEGRYULdan"),
            ("ЕПГУда", "YEPGUda"),
            ("ЕГИСТа", "YEGİSTa"),
            ("ЕДВ", "YEDV"),
            ("ЕДДС", "YEDDS"),
            ("Елазстрой", "Yelazstroy"),
            ("ЕлАЗ", "YelAZ"),
            ("ЕлАЗның", "YelAZnıñ"),
            ("ЮНЕСКО", "YuNESKO"),
            ("ЮНЕСКОның", "YuNESKOnıñ"),
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            source = ", ".join(word for word, _ in forms) + "."
            database = _write_db(root / "db.sqlite", [{
                "id": "initialisms",
                "text": source,
                "tokens": [{"text": word, "label": "RL"} for word, _ in forms],
            }])
            for word, spelling in (
                ("егиссога", "YEGİSSOğa"),
                ("юхиди", "YuXİDİ"),
                ("егрип", "YEGRİP"),
                ("егрипка", "YEGRİPqa"),
                ("егрп-да", "YEGRP-da"),
                ("егрюлга", "YEGRYULğa"),
                ("егрюлдан", "YEGRYULdan"),
                ("епгуда", "YEPGUda"),
                ("егиста", "YEGİSTa"),
                ("едв", "YEDV"),
                ("еддс", "YEDDS"),
                ("елазстрой", "yelazstroy"),
                ("елаз", "yelaz"),
                ("елазның", "yelaznıñ"),
                ("юнеско", "YuNESKO"),
                ("юнесконың", "YuNESKOnıñ"),
            ):
                save_reviewed_word(database, word, spelling, "RL")
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "initialisms",
                "cyrillic": source,
                "zamanalif": ", ".join(rendered for _, rendered in forms) + ".",
            }])

    def test_default_policy_exports_plain_jsonl_and_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_000001",
                        "text": "Проект һәм ШӘҺӘР.",
                        "tokens": [
                            {"text": "Проект", "label": "RL"},
                            {"text": "һәм", "label": "N"},
                            {"text": "ШӘҺӘР", "label": "N"},
                        ],
                    }
                ],
            )
            save_reviewed_word(
                db_path,
                "проект",
                "pro{{E_GLIDE|plain=e|glide=ye}}kt",
                "RL",
            )
            output = root / "train.jsonl"

            summary = export_training_dataset(db_path, output)
            rows = _read_jsonl(output)
            manifest = json.loads(summary.manifest_path.read_text(encoding="utf-8"))

        self.assertEqual(
            rows,
            [
                {
                    "id": "sent_000001",
                    "cyrillic": "Проект һәм ШӘҺӘР.",
                    "zamanalif": "Proekt häm ŞÄHÄR.",
                }
            ],
        )
        self.assertNotIn("{{", rows[0]["zamanalif"])
        self.assertEqual(manifest["effective_policy"], dict(PREFERRED_POLICY))
        self.assertEqual(manifest["overrides"], {})
        self.assertEqual(manifest["counts"]["exported_sentences"], 1)

    def test_cli_choice_override_selects_plain_e(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Проект.",
                        "tokens": [{"text": "Проект", "label": "RL"}],
                    }
                ],
            )
            save_reviewed_word(
                db_path,
                "проект",
                "pro{{E_GLIDE|plain=e|glide=ye}}kt",
                "RL",
            )
            output = root / "compact.jsonl"
            stdout = StringIO()

            with redirect_stdout(stdout):
                exit_code = main(
                    [
                        "training-export",
                        "--db",
                        str(db_path),
                        "--output",
                        str(output),
                        "--choice",
                        "E_GLIDE=plain",
                    ]
                )
            row = _read_jsonl(output)[0]
            manifest = json.loads(
                Path(str(output) + ".manifest.json").read_text(encoding="utf-8")
            )

        self.assertEqual(exit_code, 0)
        self.assertEqual(row["zamanalif"], "Proekt.")
        self.assertEqual(manifest["overrides"], {"E_GLIDE": "plain"})
        self.assertIn("training export complete", stdout.getvalue())

    @patch.dict(WORD_SPELLING_EXCEPTIONS, {"проект": {"pruyekt", "pruekt"}})
    def test_reviewed_variant_corrections_follow_policy(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Проект.",
                        "tokens": [{"text": "Проект", "label": "RL"}],
                    }
                ],
            )
            save_reviewed_word(
                db_path,
                "проект",
                "pro{{E_GLIDE|plain=e|glide=ye}}kt",
                "RL",
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                conn.executemany(
                    """
                    insert into reviewed_word_variants(
                        normalized_word, position, zamanalif,
                        policies_json, updated_at
                    ) values ('проект', ?, ?, ?, 'now')
                    """,
                    [
                        (0, "pruyekt", '[{"E_GLIDE":"glide"}]'),
                        (1, "pruekt", '[{"E_GLIDE":"plain"}]'),
                    ],
                )

            export_training_dataset(db_path, root / "preferred.jsonl")
            export_training_dataset(
                db_path,
                root / "compact.jsonl",
                choice_overrides=["E_GLIDE=plain"],
            )
            preferred = _read_jsonl(root / "preferred.jsonl")
            compact = _read_jsonl(root / "compact.jsonl")

        self.assertEqual(preferred[0]["zamanalif"], "Pruyekt.")
        self.assertEqual(compact[0]["zamanalif"], "Pruekt.")

    def test_single_reviewed_variant_overrides_every_global_policy(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Проект.",
                        "tokens": [{"text": "Проект", "label": "RL"}],
                    }
                ],
            )
            save_reviewed_word(db_path, "проект", "proyekt", "RL")
            with closing(sqlite3.connect(db_path)) as conn, conn:
                conn.execute(
                    """
                    insert into reviewed_word_variants(
                        normalized_word, position, zamanalif,
                        policies_json, updated_at
                    ) values ('проект', 0, 'proyekt',
                              '[{"E_GLIDE":"glide"}]', 'now')
                    """
                )

            export_training_dataset(db_path, root / "preferred.jsonl")
            export_training_dataset(
                db_path,
                root / "plain.jsonl",
                choice_overrides=["E_GLIDE=plain"],
            )
            preferred = _read_jsonl(root / "preferred.jsonl")
            plain = _read_jsonl(root / "plain.jsonl")

        self.assertEqual(preferred[0]["zamanalif"], "Proekt.")
        self.assertEqual(plain[0]["zamanalif"], "Proekt.")

    def test_skips_unreviewed_homonym_and_mixed_harmony_sentences(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Мин вакыт беләм.",
                        "tokens": [
                            {"text": "Мин", "label": "N"},
                            {"text": "вакыт", "label": "N"},
                            {"text": "беләм", "label": "N"},
                        ],
                    },
                    {
                        "id": "sent_2",
                        "text": "Акты калды.",
                        "tokens": [
                            {"text": "Акты", "label": "RL", "homonym": True},
                            {"text": "калды", "label": "N"},
                        ],
                    },
                    {
                        "id": "sent_3",
                        "text": "Гадел килде.",
                        "tokens": [
                            {"text": "Гадел", "label": "N"},
                            {"text": "килде", "label": "N"},
                        ],
                    },
                    {
                        "id": "sent_4",
                        "text": "МИН шат.",
                        "tokens": [
                            {"text": "МИН", "label": "N"},
                            {"text": "шат", "label": "N"},
                        ],
                    },
                ],
            )
            output = root / "train.jsonl"

            summary = export_training_dataset(db_path, output)
            rows = _read_jsonl(output)
            manifest = json.loads(summary.manifest_path.read_text(encoding="utf-8"))

        self.assertEqual([row["id"] for row in rows], ["sent_4"])
        self.assertEqual(rows[0]["zamanalif"], "MİN şat.")
        self.assertEqual(
            manifest["skipped_by_reason"],
            {
                "contextual_homonym": 1,
                "mixed_harmony_word": 1,
                "unreviewed_word": 1,
            },
        )
        self.assertEqual(summary.skipped_count, 3)

    def test_origin_independent_homonym_needs_no_contextual_review(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Сер.",
                        "tokens": [
                            {"text": "Сер", "label": "RL"},
                        ],
                    }
                ],
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                save_word_resolution(conn, "сер", "contextual_homonym")

            summary = export_training_dataset(db_path, root / "train.jsonl")
            rows = _read_jsonl(root / "train.jsonl")

        self.assertEqual(summary.exported_count, 1)
        self.assertEqual(rows[0]["zamanalif"], "Ser.")

    def test_non_tatar_sentences_are_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Русский текст.",
                        "tatar": False,
                        "tokens": [],
                    }
                ],
            )
            output = root / "train.jsonl"

            summary = export_training_dataset(db_path, output, allow_empty=True)
            manifest = json.loads(summary.manifest_path.read_text(encoding="utf-8"))

            self.assertEqual(output.read_text(encoding="utf-8"), "")
            self.assertEqual(manifest["counts"]["non_tatar_sentences_ignored"], 1)

    def test_origin_independent_conditional_words_need_no_review(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Бу юл.",
                        "tokens": [
                            {"text": "Бу", "label": "U"},
                            {"text": "юл", "label": "U"},
                        ],
                    }
                ],
            )
            output = root / "train.jsonl"

            export_training_dataset(db_path, output)
            rows = _read_jsonl(output)

        self.assertEqual(rows[0]["zamanalif"], "Bu yul.")

    def test_word_resolution_clears_bad_homonym_for_origin_independent_word(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Һәм килде.",
                        "tokens": [
                            {"text": "Һәм", "label": "RL", "homonym": True},
                            {"text": "килде", "label": "N"},
                        ],
                    }
                ],
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                save_word_resolution(conn, "һәм", "N")
            output = root / "train.jsonl"

            export_training_dataset(db_path, output)
            rows = _read_jsonl(output)

        self.assertEqual(rows[0]["zamanalif"], "Häm kilde.")

    def test_word_resolution_does_not_approve_origin_dependent_conversion(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Авыл килде.",
                        "tokens": [{"text": "Авыл", "label": "RL", "homonym": True}],
                    }
                ],
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                save_word_resolution(conn, "авыл", "N")
            output = root / "train.jsonl"

            with self.assertRaisesRegex(TrainingExportError, r"zero usable pairs \(1 awaiting review\)"):
                export_training_dataset(db_path, output)
            self.assertFalse(output.exists())
            self.assertFalse(Path(str(output) + ".manifest.json").exists())

            summary = export_training_dataset(db_path, output, allow_empty=True)
            manifest = json.loads(summary.manifest_path.read_text(encoding="utf-8"))
            output_text = output.read_text(encoding="utf-8")

        self.assertEqual(output_text, "")
        self.assertEqual(manifest["skipped_by_reason"], {"unreviewed_word": 1})

    def test_exact_contextual_review_releases_only_reviewed_occurrence(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Акты.",
                        "tokens": [{"text": "Акты", "label": "RL", "homonym": True}],
                    },
                    {
                        "id": "sent_2",
                        "text": "Акты.",
                        "tokens": [{"text": "Акты", "label": "RL", "homonym": True}],
                    },
                ],
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                save_word_resolution(conn, "акты", "contextual_homonym")
                ensure_contextual_review_schema(conn)
                conn.execute(
                    """
                    insert into contextual_reviews(
                        sample_id, token_index, normalized_word,
                        zamanalif_dsl, origin, updated_at
                    ) values ('sent_1', 0, 'акты', 'aqtı', 'N', 'now')
                    """
                )

            summary = export_training_dataset(db_path, root / "train.jsonl")
            records = _read_jsonl(root / "train.jsonl")

        self.assertEqual(summary.exported_count, 1)
        self.assertEqual(summary.skipped_count, 1)
        self.assertEqual(records[0]["id"], "sent_1")
        self.assertEqual(records[0]["zamanalif"], "Aqtı.")

    def test_malformed_reviewed_dsl_preserves_existing_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [])
            with closing(sqlite3.connect(db_path)) as conn, conn:
                conn.execute(
                    """
                    insert into reviewed_words(normalized_word, zamanalif_dsl, origin, updated_at)
                    values ('орфография', 'x{{BROKEN}}', 'RL', 'now')
                    """
                )
            output = root / "train.jsonl"
            output.write_text("existing\n", encoding="utf-8")

            with self.assertRaisesRegex(TrainingExportError, "орфография"):
                export_training_dataset(db_path, output)

            self.assertEqual(output.read_text(encoding="utf-8"), "existing\n")
            self.assertFalse(Path(str(output) + ".manifest.json").exists())

    def test_token_alignment_error_fails_without_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Мин шат.",
                        "tokens": [{"text": "юк", "label": "N"}],
                    }
                ],
            )
            output = root / "train.jsonl"

            with self.assertRaisesRegex(TrainingExportError, "missing or out of order"):
                export_training_dataset(db_path, output)

        self.assertFalse(output.exists())
        self.assertFalse(Path(str(output) + ".manifest.json").exists())

    def test_quality_checks_report_added_and_dropped_words_and_invalid_targets(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": "clean", "text": "Һәм — һ.б.", "tokens": [
                    {"text": "Һәм", "label": "N"}, {"text": "һ.б.", "label": "N"},
                ]},
                {"id": "extra", "text": "Мин Ш.", "tokens": [{"text": "Мин", "label": "N"}]},
                {"id": "missing", "text": "Шат.", "tokens": [{"text": "Шат", "label": "N"}]},
            ])
            save_reviewed_word(db_path, "мин", "min min", "N")
            save_reviewed_word(db_path, "шат", "-", "N")
            save_reviewed_word(db_path, "һ.б", "h.b", "N")
            output = root / "training.jsonl"
            manifest = root / "training.jsonl.manifest.json"
            output.write_text("previous dataset\n", encoding="utf-8")
            manifest.write_text("previous manifest\n", encoding="utf-8")
            stdout = StringIO()

            with redirect_stdout(stdout):
                exit_code = main(["training-export", "--db", str(db_path), "--output", str(output)])

            self.assertEqual(exit_code, 1)
            message = stdout.getvalue()
            self.assertIn("Word alignment failed for 2 sentence(s)", message)
            self.assertIn("extra: word alignment mismatch (Cyrillic=2, Zamanalif=3)", message)
            self.assertIn("missing: word alignment mismatch (Cyrillic=1, Zamanalif=0)", message)
            self.assertIn("Punctuation and whitespace failed for 2 sentence(s)", message)
            self.assertIn("extra: punctuation or whitespace mismatch", message)
            self.assertIn("missing: punctuation or whitespace mismatch", message)
            self.assertIn("Character validation failed for 2 sentence(s)", message)
            self.assertIn("Capitalization failed for 1 sentence(s)", message)
            self.assertIn("extra: unresolved Cyrillic", message)
            self.assertNotIn("clean:", message)
            self.assertEqual(output.read_text(encoding="utf-8"), "previous dataset\n")
            self.assertEqual(manifest.read_text(encoding="utf-8"), "previous manifest\n")
            self.assertFalse(list(root.glob("*.tmp")))

    def test_added_word_cannot_offset_dropped_word_in_same_sentence(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [{
                "id": "balanced", "text": "Мин шат.", "tokens": [
                    {"text": "Мин", "label": "N"}, {"text": "шат", "label": "N"},
                ],
            }])
            save_reviewed_word(db_path, "мин", "min min", "N")
            save_reviewed_word(db_path, "шат", "-", "N")
            output = root / "training.jsonl"

            with self.assertRaises(TrainingExportError) as failure:
                export_training_dataset(db_path, output)

            message = str(failure.exception)
            self.assertIn("balanced: word alignment mismatch (Cyrillic=2, Zamanalif=2)", message)
            self.assertIn("token 0 'Мин' -> 'Min min' (Cyrillic=1, Zamanalif=2)", message)
            self.assertIn("token 1 'шат' -> '-' (Cyrillic=1, Zamanalif=0)", message)
            self.assertFalse(output.exists())
            self.assertFalse((root / "training.jsonl.manifest.json").exists())

    def test_punctuation_gate_preserves_exact_whitespace_across_transliteration(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            text = "\t«Цирк»,\xa0  мәсьәлә!\r\n37°C — e\u0301  "
            db_path = _write_db(root / "zamanalif.sqlite", [{
                "id": "exact", "text": text, "tokens": [
                    {"text": "Цирк", "label": "N"}, {"text": "мәсьәлә", "label": "N"},
                ],
            }])
            output = root / "training.jsonl"

            export_training_dataset(db_path, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "exact", "cyrillic": text,
                "zamanalif": "\t«Sirk»,\xa0  mäsʼälä!\r\n37°C — e\u0301  ",
            }])

    def test_punctuation_gate_accepts_omitted_soft_hyphens_inside_words(self) -> None:
        tokens = ["ка\u00adдәр\u00adге", "һәр\u00adвакыт"]
        text = f"{tokens[0]}, {tokens[1]}."
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [{
                "id": "soft-hyphens", "text": text,
                "tokens": [{"text": token, "label": "N"} for token in tokens],
            }])
            save_reviewed_word(db_path, tokens[0], "qadärge", "N")
            save_reviewed_word(db_path, tokens[1], "härwaqıt", "N")
            output = root / "training.jsonl"

            export_training_dataset(db_path, output)

            self.assertEqual(_read_jsonl(output), [{
                "id": "soft-hyphens", "cyrillic": text,
                "zamanalif": "qadärge, härwaqıt.",
            }])

    def test_punctuation_gate_rejects_lost_added_replaced_and_moved_marks(self) -> None:
        cases = {
            "lost_period": ("т.п.", None),
            "added_hyphen": ("миң", "mi-ñ"),
            "replaced_slash": ("ай/көн", "ay-kön"),
            "shifted_hyphen": ("кил-мә", "ki-lmä"),
            "shifted_space": ("мин- син", "min -sin"),
            "replaced_space": ("мин\xa0син", "min sin"),
            "lost_space": ("мин  син", "min sin"),
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": sample_id, "text": text, "tokens": [{"text": text, "label": "N"}]}
                for sample_id, (text, _) in cases.items()
            ])
            for text, target in cases.values():
                if target is not None:
                    save_reviewed_word(db_path, text, target, "N")
            output = root / "training.jsonl"

            with self.assertRaises(TrainingExportError) as failure:
                export_training_dataset(db_path, output)

            message = str(failure.exception)
            self.assertIn(f"Punctuation and whitespace failed for {len(cases)} sentence(s)", message)
            for sample_id in cases:
                self.assertIn(f"{sample_id}: punctuation or whitespace mismatch at token 0", message)
            self.assertNotIn("Word alignment failed", message)
            self.assertFalse(output.exists())
            self.assertFalse((root / "training.jsonl.manifest.json").exists())

    def test_character_count_accepts_both_ya_lengths_and_known_exceptions(self) -> None:
        cases = [
            ("Цирк", "N", None, "Sirk"),
            ("отчёт", "RL", None, "otçot"),
            ("счётка", "RL", "sçotqa", "sçotqa"),
            ("зачет-ларга", "RL", "zaçot-larğa", "zaçot-larğa"),
            ("Як", "N", "yaq", "Yaq"),
            ("Ял", "N", "al", "Al"),
            ("Ерзя", "RL", "erz{{YA|ya=ya|ya_front=yä|a=a|ae=ä}}", "Erzä"),
            ("Игълан", "N", "iğlan", "İğlan"),
            ("Герцог", "RL", "gersog", "Gersog"),
            ("Гафиятов", "N", "ğafiätov", "Ğafiätov"),
            ("Гафиятовка", "RL", "ğafiätovqa", "Ğafiätovqa"),
            ("Гафиятуллин", "N", "ğafiätullin", "Ğafiätullin"),
            ("Гафиятуллинга", "RL", "ğafiätullinğa", "Ğafiätullinğa"),
            ("Гыйниятовның", "N", "ğıyniätovnıñ", "Ğıyniätovnıñ"),
            ("Эльмира", "RL", "elmira", "Elmira"),
            ("Актер", "RL", "aktyor", "Aktyor"),
            ("ВН-5507-МР", "RL", "vn-5507-mr", "VN-5507-MR"),
            ("Г", "N", "ğ", "Ğ"),
            ("Ю.", "RL", "y", "Y."),
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": text, "text": text, "tokens": [{"text": text, "label": origin}]}
                for text, origin, _, _ in cases
            ])
            for text, origin, reviewed, _ in cases:
                if reviewed is not None:
                    save_reviewed_word(db_path, text.rstrip(".").lower(), reviewed, origin)
            output = root / "training.jsonl"

            export_training_dataset(db_path, output, choice_overrides=["YA=ae"])

            self.assertEqual(
                {row["id"]: row["zamanalif"] for row in _read_jsonl(output)},
                {text: expected for text, _, _, expected in cases},
            )

    def test_separating_hard_sign_before_yu_in_reviewed_loans(self) -> None:
        for word, target in (
            ("адъюнкты", "adyunktı"),
            ("генерал-адъютантлар", "general-adyutantlar"),
            ("конъюнктур", "konyunktur"),
            ("конъюнктураны", "konyunkturanı"),
        ):
            with self.subTest(word=word):
                self.assertTrue(spelling_matches(word, target, PREFERRED_POLICY))
                self.assertFalse(spelling_matches(word, target.replace("yu", "ʼyu"), PREFERRED_POLICY))

    def test_spelling_match_accepts_either_complete_branch_and_documented_sequences(self) -> None:
        accepted = (
            ("вакыт", "waqıt"), ("вакыт", "vakıt"), ("Ял", "Yal"), ("Ял", "Al"),
            ("пицца", "pitsa"), ("Нуриев", "Nuriev"), ("Игълан", "İğlan"),
            ("мәсьәлә", "mäsʼälä"), ("металл", "metall"), ("37°C", "37°C"),
            ("аяк-яшь", "ayaq-äş"),
            ("реставрацияләүгә", "restavratsiäläwgä"),
            ("аккредитацияләве", "akkreditatsiäläwe"),
        )
        rejected = (
            ("вакыт", "wakıt"), ("Китап", "Kipat"), ("Китап", "Kıtap"),
            ("яшь", "yäşa"), ("пицца", "pitstsa"), ("металл", "metal"),
            ("реставрацияләүгә", "restavratsiäläügä"),
            ("аккредитацияләве", "akkreditatsiäläve"),
        )
        for source, target in accepted:
            with self.subTest(source=source, target=target):
                self.assertTrue(spelling_matches(source, target, PREFERRED_POLICY))
        for source, target in rejected:
            with self.subTest(source=source, target=target):
                self.assertFalse(spelling_matches(source, target, PREFERRED_POLICY))
        self.assertTrue(spelling_matches("проект", "proekt", PREFERRED_POLICY))
        self.assertFalse(spelling_matches("проект", "proyekt", PREFERRED_POLICY, legacy_e_glides=1))

    def test_reviewed_russian_final_iya_is_specific_to_the_reviewed_occurrence(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            database = _write_db(root / "db.sqlite", [
                {"id": key, "text": source, "tokens": [{"text": "ПОМЕЩЕНИЯ", "label": "RL"}]}
                for key, source in (("reviewed", "«ПОМЕЩЕНИЯ» 1"), ("automatic", "«ПОМЕЩЕНИЯ» 2"))
            ])
            with closing(sqlite3.connect(database)) as conn, conn:
                ensure_contextual_review_schema(conn)
                conn.execute(
                    "insert into contextual_reviews values (?, ?, ?, ?, ?, ?)",
                    ("reviewed", 0, "помещения", "pomeşçeniya", "RL", "2026-11-26"),
                )
            output = root / "train.jsonl"

            export_training_dataset(database, output)

            self.assertEqual({row["id"]: row["zamanalif"] for row in _read_jsonl(output)}, {
                "reviewed": "«POMEŞÇENİYA» 1", "automatic": "«POMEŞÇENİÄ» 2",
            })
            self.assertFalse(spelling_matches("помещения", "pomeşçeniya", PREFERRED_POLICY))
            self.assertFalse(spelling_matches(
                "помещения", "pomeççeniya", PREFERRED_POLICY, reviewed_russian_final=True,
            ))

    def test_reviewed_name_can_render_tts_as_one_affricate(self) -> None:
        self.assertTrue(spelling_matches(
            "Хюнтцигер", "Xyuntsiger", PREFERRED_POLICY, reviewed_russian_final=True,
        ))
        self.assertFalse(spelling_matches("Хюнтцигер", "Xyuntsiger", PREFERRED_POLICY))
        self.assertFalse(spelling_matches(
            "НТЦ", "NTS", PREFERRED_POLICY, reviewed_russian_final=True,
        ))

    def test_reviewed_russian_adjective_endings_preserve_the_whole_stem(self) -> None:
        cases = {
            "Царское": ("tsarskoye", "Tsarskoye"),
            "Национальные": ("natsionalʼnıye", "Natsionalʼnıye"),
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [
                {"id": source, "text": source, "tokens": [{"text": source, "label": "RL"}]}
                for source in cases
            ])
            for source, (spelling, _) in cases.items():
                save_reviewed_word(db, source.lower(), spelling, "RL")
            output = root / "training.jsonl"
            export_training_dataset(db, output)

            self.assertEqual(
                {row["id"]: row["zamanalif"] for row in _read_jsonl(output)},
                {source: expected for source, (_, expected) in cases.items()},
            )
        self.assertFalse(spelling_matches("Царское", "Tsarskoye", PREFERRED_POLICY))
        self.assertFalse(spelling_matches(
            "Царское", "Sarskoye", PREFERRED_POLICY, reviewed_russian_final=True,
        ))

    def test_reviewed_russian_principles_title_retains_ts(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "db.sqlite", [
                {"id": sample_id, "text": source, "tokens": [{"text": "Принципы", "label": "RL"}]}
                for sample_id, source in (("title", "«Принципы» 1"), ("ordinary", "«Принципы» 2"))
            ])
            with closing(sqlite3.connect(db)) as conn, conn:
                ensure_contextual_review_schema(conn)
                conn.execute(
                    "insert into contextual_reviews values (?, ?, ?, ?, ?, ?)",
                    ("title", 0, "принципы", "printsipı", "RL", "2026-11-27"),
                )
            output = root / "training.jsonl"
            occurrence = ("sent_005164", 21, "Принципы")
            with patch.dict(OCCURRENCE_SPELLING_EXCEPTIONS, {
                ("title", 0, "Принципы"): OCCURRENCE_SPELLING_EXCEPTIONS[occurrence],
            }):
                export_training_dataset(db, output)

            self.assertEqual({row["id"]: row["zamanalif"] for row in _read_jsonl(output)}, {
                "title": "«Printsipı» 1", "ordinary": "«Prinsipı» 2",
            })

    def test_character_gate_accepts_reviewed_dictionary_spellings_across_occurrences(self) -> None:
        forms = (
            ("ниһаять", "nihayät", "N"),
            ("Ниһаять", "Nihayät", "N"),
            ("Берьюлы", "Beryulı", "N"),
            ("Камага", "Kamağa", "N"),
            ("Камадагы", "Kamadağı", "N"),
            ("Сәгыйровның", "Säğıyrovnıñ", "N"),
            ("Минегазизович", "Mineğazizoviç", "RL"),
            ("әсʻәлүкә", "äsʼälükä", "N"),
            ("җәләʻә", "cäläʼä", "N"),
            ("культура-агарту", "kulʼtura-ağartu", "U"),
            ("проекцион", "proeksion", "RL"),
            ("проектируемых", "proektiruyemıx", "RL"),
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "zamanalif.sqlite", [
                {"id": f"{index:02d}", "text": source + ".", "tokens": [{"text": source, "label": origin}]}
                for index, (source, _, origin) in enumerate(forms)
            ])
            for source, target, origin in forms:
                save_reviewed_word(db, source.lower(), target.lower(), origin)

            output = root / "training.jsonl"
            export_training_dataset(db, output)

            self.assertEqual(_read_jsonl(output), [
                {"id": f"{index:02d}", "cyrillic": source + ".", "zamanalif": target + "."}
                for index, (source, target, _) in enumerate(forms)
            ])

    def test_legacy_stem_choices_export_with_reviewed_spellings_under_both_policies(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            source = "Иҗтимагый мөстәкыйльлек."
            db = _write_db(root / "db.sqlite", [{
                "id": "s1",
                "text": source,
                "tokens": [
                    {"text": "Иҗтимагый", "label": "N"},
                    {"text": "мөстәкыйльлек", "label": "N"},
                ],
            }])
            save_reviewed_word(db, "иҗтимагый", "{{IJTIMAGIY_STEM|antat=ictimağıy|pdf=ictimaği}}", "N")
            save_reviewed_word(db, "мөстәкыйльлек", "möstä{{MOSTAQIL|pdf=qil|antat=qıylʼ}}lek", "N")

            output = root / "training.jsonl"
            for choices in ([], ["IJTIMAGIY_STEM=pdf", "MOSTAQIL=pdf"]):
                with self.subTest(choices=choices):
                    export_training_dataset(db, output, choice_overrides=choices)
                    self.assertEqual(_read_jsonl(output), [{
                        "id": "s1", "cyrillic": source, "zamanalif": "İctimağıy möstäqıyllek.",
                    }])

    def test_character_gate_blocks_unlisted_spelling_and_keeps_other_gates(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db = _write_db(root / "zamanalif.sqlite", [
                {"id": "approved", "text": "Китап.", "tokens": [{"text": "Китап", "label": "N"}]},
                {"id": "unapproved", "text": "Китап.", "tokens": [{"text": "Китап", "label": "N"}]},
                {"id": "punctuation", "text": "Мин.", "tokens": [{"text": "Мин", "label": "N"}]},
            ])
            save_reviewed_word(db, "китап", "kipat", "N")
            save_reviewed_word(db, "мин", "mi-n", "N")
            output = root / "training.jsonl"
            manifest = root / "training.jsonl.manifest.json"
            output.write_text("previous dataset", encoding="utf-8")
            manifest.write_text("previous manifest", encoding="utf-8")

            with patch.dict(OCCURRENCE_SPELLING_EXCEPTIONS, {
                ("approved", 0, "Китап"): {"kipat"},
                ("punctuation", 0, "Мин"): {"min"},
            }), self.assertRaises(TrainingExportError) as error:
                export_training_dataset(db, output)

            message = str(error.exception)
            self.assertIn("Character validation failed for 1 sentence(s)", message)
            self.assertIn("unapproved: letter correspondence mismatch at token 0 'Китап' -> 'Kipat'", message)
            self.assertIn("punctuation: punctuation or whitespace mismatch", message)
            self.assertEqual(output.read_text(encoding="utf-8"), "previous dataset")
            self.assertEqual(manifest.read_text(encoding="utf-8"), "previous manifest")

    def test_character_count_rejects_changes_that_preserve_words_and_punctuation(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": "balanced", "text": "Мин шат.", "tokens": [
                    {"text": "Мин", "label": "N"}, {"text": "шат", "label": "N"},
                ]},
                {"id": "digits", "text": "мин144шат", "tokens": [{"text": "мин144шат", "label": "N"}]},
                {"id": "overlong", "text": "Ял", "tokens": [{"text": "Ял", "label": "N"}]},
                {"id": "short_review", "text": "Эльмира", "tokens": [{"text": "Эльмира", "label": "RL"}]},
            ])
            save_reviewed_word(db_path, "мин", "mi", "N")
            save_reviewed_word(db_path, "шат", "şaat", "N")
            save_reviewed_word(db_path, "ял", "yaal", "N")
            save_reviewed_word(db_path, "эльмира", "emira", "RL")
            output = root / "training.jsonl"

            with self.assertRaises(TrainingExportError) as failure:
                export_training_dataset(db_path, output)

            message = str(failure.exception)
            self.assertIn("Character validation failed for 4 sentence(s)", message)
            self.assertIn("'Мин' -> 'Mi' (expected 3, got 2)", message)
            self.assertIn("'мин144шат' -> 'minşat' (expected 9, got 6)", message)
            self.assertIn("'Ял' -> 'Yaal' (expected 2, 3, got 4)", message)
            self.assertIn("'Эльмира' -> 'Emira' (expected 6, 7, got 5)", message)
            self.assertNotIn("Word alignment failed", message)
            self.assertNotIn("Punctuation and whitespace failed", message)
            self.assertFalse(output.exists())
            self.assertFalse((root / "training.jsonl.manifest.json").exists())

    def test_capitalization_gate_accepts_title_all_caps_and_mixed_case(self) -> None:
        cases = [
            ("Цирк", None, "Sirk"),
            ("ЦИРК", None, "SİRK"),
            ("таЦа", "taTsa", "taTsa"),
            ("цяМ", "tsyaM", "tsyaM"),
            ("аЯта", "aAta", "aAta"),
            ("аЦФта", "aTSFta", "aTSFta"),
            ("Ил-ЦИРК", "il-sirk", "İl-SİRK"),
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": text, "text": text, "tokens": [{"text": text, "label": "N"}]}
                for text, _, _ in cases
            ])
            for text, reviewed, _ in cases:
                if reviewed is not None:
                    save_reviewed_word(db_path, text.lower(), reviewed, "N")
            output = root / "training.jsonl"

            export_training_dataset(db_path, output)

            self.assertEqual(
                {row["id"]: row["zamanalif"] for row in _read_jsonl(output)},
                {text: expected for text, _, expected in cases},
            )

    def test_capitalization_gate_rejects_lost_shifted_and_extra_capitals(self) -> None:
        cases = {
            "lost_middle": ("таЦа", None, "tatsa"),
            "shifted_middle": ("саЦа", "sAtsa", "sAtsa"),
            "overcapitalized_middle": ("баЦа", "baTSa", "baTSa"),
            "overcapitalized_title": ("Царь", "tSarʼ", "TSarʼ"),
            "extra_capital": ("тарихи", "Tarixi", "Tarixi"),
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": sample_id, "text": text, "tokens": [{"text": text, "label": "N"}]}
                for sample_id, (text, _, _) in cases.items()
            ])
            for text, reviewed, _ in cases.values():
                if reviewed is not None:
                    save_reviewed_word(db_path, text.lower(), reviewed, "N")
            output = root / "training.jsonl"

            with self.assertRaises(TrainingExportError) as failure:
                export_training_dataset(db_path, output)

            message = str(failure.exception)
            self.assertIn(f"Capitalization failed for {len(cases)} sentence(s)", message)
            for sample_id, (text, _, rendered) in cases.items():
                self.assertIn(
                    f"{sample_id}: capitalization mismatch at token 0 {text!r} -> {rendered!r}",
                    message,
                )
            self.assertNotIn("Character validation failed", message)
            self.assertFalse(output.exists())
            self.assertFalse((root / "training.jsonl.manifest.json").exists())

    def test_deduplicates_exact_pairs_after_validation_and_preserves_digit_runs(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            text = "вн-005507-мр (٢٣)."
            ids = ["third", "first", "second"]
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": sample_id, "text": text, "tokens": [{"text": "вн-005507-мр", "label": "N"}]}
                for sample_id in ids
            ])
            save_reviewed_word(db_path, "вн-005507-мр", "wn-005507-mr", "N")
            output = root / "training.jsonl"

            summary = export_training_dataset(db_path, output)

            self.assertEqual(_read_jsonl(output), [
                {"id": "first", "cyrillic": text, "zamanalif": "wn-005507-mr (٢٣)."},
            ])
            counts = json.loads(summary.manifest_path.read_text(encoding="utf-8"))["counts"]
            self.assertEqual(counts["exported_sentences"], 1)
            self.assertEqual(counts["duplicate_pairs"], 2)
            self.assertEqual(summary.skipped_count, 0)
            with closing(sqlite3.connect(db_path)) as conn, conn:
                self.assertEqual(conn.execute("select count(*) from samples").fetchone()[0], 3)
                self.assertEqual(conn.execute("select count(*) from preannotation_state").fetchone()[0], 3)

    def test_new_gates_report_failures_together_and_preserve_existing_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [
                {"id": "changed", "text": "вн-005507-мр", "tokens": [{"text": "вн-005507-мр", "label": "N"}]},
                {"id": "earlier", "text": "ми12н шат", "tokens": [{"text": "ми12н шат", "label": "N"}]},
                {"id": "moved", "text": "ми12н шат", "tokens": [
                    {"text": "ми12н", "label": "N"}, {"text": "шат", "label": "N"},
                ]},
                {"id": "blank", "text": " \t", "tokens": []},
                {"id": "punctuation_only", "text": "…", "tokens": []},
                *[
                    {"id": sample_id, "text": "Акты.", "tokens": [
                        {"text": "Акты", "label": "RL", "homonym": True},
                    ]}
                    for sample_id in ("left", "right")
                ],
            ])
            save_reviewed_word(db_path, "вн-005507-мр", "wn-005501-mr", "N")
            save_reviewed_word(db_path, "ми12н шат", "min 12şat", "N")
            save_reviewed_word(db_path, "шат", "12şat", "N")
            with closing(sqlite3.connect(db_path)) as conn, conn:
                save_word_resolution(conn, "акты", "contextual_homonym")
                ensure_contextual_review_schema(conn)
                conn.executemany(
                    """
                    insert into contextual_reviews(
                        sample_id, token_index, normalized_word, zamanalif_dsl, origin, updated_at
                    ) values (?, 0, 'акты', ?, ?, 'now')
                    """,
                    [("left", "aqtı", "N"), ("right", "aktı", "RL")],
                )
            output = root / "training.jsonl"
            manifest = root / "training.jsonl.manifest.json"
            output.write_text("previous dataset\n", encoding="utf-8")
            manifest.write_text("previous manifest\n", encoding="utf-8")

            with self.assertRaises(TrainingExportError) as failure:
                export_training_dataset(db_path, output, allow_empty=True)

            message = str(failure.exception)
            self.assertIn("Digit preservation failed for 2 sentence(s)", message)
            self.assertIn("changed: token 0: digit runs differ (Cyrillic=['005507'], Zamanalif=['005501'])", message)
            self.assertIn("moved: token 0: digit runs differ (Cyrillic=['12'], Zamanalif=[])", message)
            self.assertIn("Conflicting duplicates failed for 1 source group(s)", message)
            self.assertIn("left -> 'Aqtı.', right -> 'Aktı.'", message)
            self.assertIn("Usable output failed for 2 sentence(s)", message)
            self.assertIn("blank: each side needs a word or number", message)
            self.assertIn("punctuation_only: each side needs a word or number", message)
            self.assertEqual(output.read_text(encoding="utf-8"), "previous dataset\n")
            self.assertEqual(manifest.read_text(encoding="utf-8"), "previous manifest\n")
            self.assertFalse(list(root.glob("*.tmp")))

    def test_cli_allows_empty_export_only_with_explicit_override(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(root / "zamanalif.sqlite", [])
            output = root / "training.jsonl"
            manifest = root / "training.jsonl.manifest.json"
            args = ["training-export", "--db", str(db_path), "--output", str(output)]
            stdout = StringIO()

            with redirect_stdout(stdout):
                self.assertEqual(main(args), 1)
                self.assertFalse(output.exists())
                self.assertFalse(manifest.exists())
                self.assertEqual(main([*args, "--allow-empty"]), 0)

            self.assertIn("zero usable pairs", stdout.getvalue())
            self.assertEqual(output.read_text(encoding="utf-8"), "")
            counts = json.loads(manifest.read_text(encoding="utf-8"))["counts"]
            self.assertEqual(counts["exported_sentences"], 0)

    def test_reviewed_abbreviation_restores_trailing_parenthesis_and_case(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "ВКП(б) тарихы.",
                        "tokens": [
                            {"text": "ВКП(б)", "label": "RL"},
                            {"text": "тарихы", "label": "N"},
                        ],
                    }
                ],
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                conn.execute(
                    """
                    insert into reviewed_words(
                        normalized_word, zamanalif_dsl, origin, updated_at
                    ) values ('вкп(б', 'vkp(b', 'RL', 'now')
                    """
                )
                conn.execute(
                    """
                    insert into reviewed_words(
                        normalized_word, zamanalif_dsl, origin, updated_at
                    ) values ('тарихы', 'tarixı', 'N', 'now')
                    """
                )

            export_training_dataset(db_path, root / "train.jsonl")
            records = _read_jsonl(root / "train.jsonl")

        self.assertEqual(records[0]["zamanalif"], "VKP(b) tarixı.")

    def test_omitted_cyrillic_token_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "text": "Мин шат.",
                        "tokens": [{"text": "Мин", "label": "N"}],
                    }
                ],
            )

            with self.assertRaisesRegex(TrainingExportError, "unresolved Cyrillic"):
                export_training_dataset(db_path, root / "train.jsonl")

    def test_policy_override_validation(self) -> None:
        effective, overrides = parse_policy_overrides(["E_GLIDE=plain"])
        self.assertEqual(effective, {**dict(PREFERRED_POLICY), "E_GLIDE": "plain"})
        self.assertEqual(overrides, {"E_GLIDE": "plain"})

        with self.assertRaisesRegex(TrainingExportError, "duplicate"):
            parse_policy_overrides(["E_GLIDE=plain", "E_GLIDE=glide"])
        with self.assertRaisesRegex(TrainingExportError, "unknown DSL rule"):
            parse_policy_overrides(["OTHER=value"])
        with self.assertRaisesRegex(TrainingExportError, "unknown option"):
            parse_policy_overrides(["E_GLIDE=other"])
        with self.assertRaisesRegex(TrainingExportError, "RULE=OPTION"):
            parse_policy_overrides(["E_GLIDE"])


def _write_db(path: Path, rows: list[dict]) -> Path:
    with closing(sqlite3.connect(path)) as conn, conn:
        conn.execute(
            """
            create table samples (
                id text primary key,
                source_id text,
                text text not null
            )
            """
        )
        conn.execute(
            """
            create table preannotation_state (
                sample_id text primary key references samples(id),
                status text not null,
                tatar integer,
                tokens_json text,
                attempts integer not null default 0,
                last_error text,
                updated_at text not null
            )
            """
        )
        conn.execute(
            """
            create table reviewed_words (
                normalized_word text primary key,
                zamanalif_dsl text not null,
                origin text not null check(origin in ('N', 'RL', 'U')),
                updated_at text not null
            )
            """
        )
        for row in rows:
            sample_id = row["id"]
            conn.execute(
                "insert into samples(id, source_id, text) values (?, 'src', ?)",
                (sample_id, row["text"]),
            )
            conn.execute(
                """
                insert into preannotation_state(
                    sample_id, status, tatar, tokens_json, updated_at
                ) values (?, 'annotated', ?, ?, 'now')
                """,
                (
                    sample_id,
                    1 if row.get("tatar", True) else 0,
                    json.dumps(row.get("tokens", []), ensure_ascii=False),
                ),
            )
    return path


def _read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


if __name__ == "__main__":
    unittest.main()
