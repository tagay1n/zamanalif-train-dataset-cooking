from __future__ import annotations

from contextlib import closing, redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from tests.morphology_fakes import FakeMorphologyAnalyzer
from tatar_preannotator.cli import main
from tatar_preannotator.conflict_resolver import save_word_resolution
from tatar_preannotator.contextual_review import export_contextual_tasks_from_db
from tatar_preannotator.conversion import DslError, parse_dsl, resolve_dsl
from tatar_preannotator.word_export import (
    AnnotationExportError,
    annotation_suggestion,
    classify_project,
    contains_conditional_letter,
    contains_rl_review_letter,
    conversion_branches,
    convert_for_annotation,
    convert_for_annotation_dsl,
    dictionary_project_keys,
    export_labelstudio_project_tasks_from_db,
    export_labelstudio_tasks_from_db,
    is_compatible_family_member,
    is_safe_family_member,
    load_reviewed_words,
    normalize_word,
    save_reviewed_word,
    validate_export_result,
    validate_split_export_result,
    vowel_harmony_class,
    write_split_outputs,
)


class PreannotatorWordExportTests(unittest.TestCase):
    def test_removed_workflows_use_deterministic_catchall_output(self) -> None:
        self.assertEqual(convert_for_annotation("иэтиляф", "N"), "iʼtiläf")
        self.assertEqual(annotation_suggestion("америка-һинд", "U"), "amerika-hind")
        self.assertEqual(classify_project("америка-һинд", "U")["key"], "catchall")
        self.assertNotIn("hamza", dictionary_project_keys())
        self.assertNotIn("unknown_origin", dictionary_project_keys())
    def setUp(self) -> None:
        self.analyzer = FakeMorphologyAnalyzer()
        patchers = (
            patch(
                "tatar_preannotator.word_export.default_morphology_analyzer",
                return_value=self.analyzer,
            ),
            patch(
                "tatar_preannotator.labelstudio_import.default_morphology_analyzer",
                return_value=self.analyzer,
            ),
            patch(
                "tatar_preannotator.cli.default_morphology_analyzer",
                return_value=self.analyzer,
            ),
        )
        for patcher in patchers:
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_normalize_word_strips_punctuation_and_lowercases(self) -> None:
        self.assertEqual(normalize_word("«Вакытында!»"), "вакытында")
        self.assertEqual(normalize_word("..."), "")
        self.assertEqual(normalize_word("сүз-сүз"), "сүз-сүз")
        self.assertEqual(normalize_word("Шофёр"), "шофёр")

    def test_normalize_word_removes_closing_quote_before_tatar_suffix(self) -> None:
        cases = {
            "турында”гы": "турындагы",
            "турында»гы": "турындагы",
            "Крайова»ның": "крайованың",
            "гыйшык»тагы": "гыйшыктагы",
            'бию"е': "биюе",
            'Тәкъва"лыкка': "тәкъвалыкка",
        }
        for source, expected in cases.items():
            with self.subTest(source=source):
                self.assertEqual(normalize_word(source), expected)

    def test_normalize_word_preserves_apostrophe_and_quarantines_word_join(self) -> None:
        self.assertEqual(normalize_word("д'Артаньян"), "д'артаньян")
        self.assertEqual(
            normalize_word("об’ектларын"),
            "об’ектларын",
        )
        self.assertEqual(
            normalize_word("Республикасы«Лениногорск"),
            "",
        )

    def test_export_merges_quote_suffix_variants_with_clean_word(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "Крайованың", "label": "RL"},
                            {"text": "Крайова”ның", "label": "RL"},
                            {"text": "Крайова»ның", "label": "RL"},
                        ],
                    }
                ],
            )

            result = export_labelstudio_tasks_from_db(db_path)

        self.assertEqual(result.exported_words, ["крайованың"])
        self.assertEqual(result.frequencies, (3,))
        self.assertEqual(
            result.tasks[0]["data"]["cyrl_word"],
            "крайованың",
        )

    def test_cleaned_turyndagy_no_longer_requires_dictionary_review(self) -> None:
        branches = conversion_branches("турындагы")

        self.assertEqual(branches.state, "origin_independent")
        self.assertEqual(branches.native_dsl, "turındağı")

    def test_conditional_letter_detection(self) -> None:
        self.assertTrue(contains_conditional_letter("вакыт"))
        self.assertTrue(contains_conditional_letter("позиция"))
        self.assertFalse(contains_conditional_letter("шәһәр"))
        self.assertFalse(contains_conditional_letter("сыр"))
        self.assertFalse(contains_rl_review_letter("сыр"))
        self.assertTrue(contains_rl_review_letter("роль"))
        self.assertTrue(contains_rl_review_letter("шофёр"))

    def test_vowel_harmony_classification(self) -> None:
        self.assertEqual(vowel_harmony_class("күрә"), "front_only")
        self.assertEqual(vowel_harmony_class("бара"), "back_only")
        self.assertEqual(vowel_harmony_class("гадел"), "mixed_front_back")

    def test_deterministic_native_mixed_harmony_forms_are_not_review_blockers(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [{
                    "id": "mixed",
                    "tatar": True,
                    "tokens": [
                        {"text": word, "label": "N"}
                        for word in ("елның", "тарихи", "үзара", "буенча", "кадәр")
                    ],
                }],
            )
            result = export_labelstudio_tasks_from_db(db_path)
            split = export_labelstudio_project_tasks_from_db(db_path)

        self.assertEqual(result.exported_words, ["буенча", "кадәр"])
        self.assertEqual(result.report["origin_independent_word_count"], 3)
        self.assertEqual(result.report["mixed_harmony_n_word_skipped_count"], 0)
        self.assertEqual(set(split.exported_words), {"буенча", "кадәр"})
        self.assertEqual(set(split.projects), {"catchall"})
        self.assertEqual(split.report["base_report"]["mixed_harmony_n_word_skipped_count"], 0)

    def test_approved_stems_convert_without_dictionary_review(self) -> None:
        words = ["иҗтимагый", "мөстәкыйль"]
        with tempfile.TemporaryDirectory() as tmpdir:
            db = _write_annotation_db(Path(tmpdir) / "db.sqlite", [{
                "id": "mixed", "tatar": True,
                "tokens": [{"text": word, "label": "N"} for word in words],
            }])
            result = export_labelstudio_project_tasks_from_db(
                db, morphology_analyzer=FakeMorphologyAnalyzer(),
            )
            validate_split_export_result(result)
        self.assertEqual(result.projects, {})
        self.assertEqual(result.exported_words, [])
        self.assertEqual(result.report["base_report"]["origin_independent_word_count"], len(words))

    def test_unresolved_conditional_letter_exports_blank_instead_of_truncated_word(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db = _write_annotation_db(Path(tmpdir) / "db.sqlite", [{
                "id": "fragment", "tatar": True,
                "tokens": [{"text": "к-көнбатыш", "label": "N"}],
            }])
            result = export_labelstudio_project_tasks_from_db(
                db, morphology_analyzer=FakeMorphologyAnalyzer(),
            )
            validate_split_export_result(result)
        self.assertEqual(convert_for_annotation("к-көнбатыш", "N"), "")
        self.assertEqual(result.projects["catchall"].tasks[0]["data"]["auto_zamanalif"], "")

    def test_initial_e_and_hyphen_components_do_not_lose_letters(self) -> None:
        cases = {
            "елмаеп": "yılmayıp", "егетсымак": "yegetsımaq",
            "егет-кызлар": "yeget-qızlar", "елга-елга": "yılğa-yılğa",
            "игътибар-юл": "iğtibar-yul", "шифаханә-ял": "şifaxanä-yal",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)

    def test_export_filters_deduplicates_and_generates_decisions(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "Мин", "label": "N"},
                            {"text": "вакытында", "label": "N"},
                            {"text": "Вакытында", "label": "N"},
                            {"text": "яңа", "label": "N"},
                            {"text": "поезд", "label": "RL"},
                            {"text": "турында", "label": "N"},
                            {"text": "әйттем", "label": "N"},
                        ],
                    },
                    {
                        "id": "sent_2",
                        "tatar": True,
                        "tokens": [
                            {"text": "Гадел", "label": "N"},
                            {"text": "сүз", "label": "U"},
                            {"text": "торак", "label": "U"},
                            {"text": "сер", "label": "N"},
                        ],
                    },
                    {
                        "id": "sent_3",
                        "tatar": True,
                        "tokens": [
                            {"text": "позиция", "label": "RL"},
                            {"text": "дөрес", "label": "N"},
                        ],
                    },
                    {
                        "id": "sent_4",
                        "tatar": False,
                        "tokens": [{"text": "вакыт", "label": "N"}],
                    },
                ],
            )

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")

        words = [task["data"]["cyrl_word"] for task in result.tasks]
        self.assertEqual(
            words,
            ["вакытында", "гадел", "поезд", "торак"],
        )
        self.assertEqual(result.tasks[0]["data"]["auto_zamanalif"], "waqıtında")
        self.assertEqual(
            result.tasks[2]["data"]["auto_zamanalif"],
            "poyezd",
        )
        self.assertEqual(result.tasks[3]["data"]["auto_zamanalif"], "torak")
        self.assertEqual(result.tasks[2]["data"]["gemini_origin"], "RL")
        self.assertEqual(result.report["mixed_harmony_n_word_skipped_count"], 0)
        self.assertEqual(result.report["u_exported_word_count"], 1)
        self.assertGreater(result.report["origin_independent_word_count"], 0)
        self.assertGreater(result.report["origin_dependent_word_count"], 0)

        html = result.tasks[0]["data"]["hints_html"]
        self.assertNotIn("<b>в</b> ->", html)
        self.assertNotIn("<b>к</b> ->", html)
        self.assertIn("Gemini's origin prediction: <b>native</b>", html)
        self.assertNotIn("Frequency for", html)

    def test_catchall_hints_show_first_three_distinct_excerpts(self) -> None:
        def context_row(sample_id: str, marker: str) -> dict:
            token_texts = (
                [f"left{i}" for i in range(14)]
                + [marker, "вакыт"]
                + [f"right{i}" for i in range(14)]
            )
            return {
                "id": sample_id,
                "text": " ".join(token_texts),
                "tatar": True,
                "tokens": [
                    {
                        "text": text,
                        "label": "N" if text == "вакыт" else "U",
                    }
                    for text in token_texts
                ],
            }

        rows = [
            context_row("1", "context-one"),
            context_row("2", "context-one"),
            context_row("3", "context-two"),
            context_row("4", "context-three"),
            context_row("5", "context-four"),
        ]
        rows[1]["text"] = rows[0]["text"]
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(Path(tmpdir) / "zamanalif.sqlite", rows)

            result = export_labelstudio_project_tasks_from_db(
                db_path,
                sort_by="word",
            )

        task = next(
            task
            for task in result.projects["catchall"].tasks
            if task["data"]["cyrl_word"] == "вакыт"
        )
        html = task["data"]["hints_html"]
        self.assertIn("<p><b>Examples in context:</b></p>", html)
        self.assertEqual(html.count("<mark>вакыт</mark>"), 3)
        self.assertIn("… left3", html)
        self.assertIn("right11 …", html)
        self.assertIn("context-one", html)
        self.assertIn("context-two", html)
        self.assertIn("context-three", html)
        self.assertNotIn("context-four", html)

    def test_unalignable_context_is_skipped_without_failing_export(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "1",
                        "text": "Sentence does not contain the token",
                        "tatar": True,
                        "tokens": [{"text": "авыл", "label": "N"}],
                    }
                ],
            )

            result = export_labelstudio_project_tasks_from_db(db_path)

        html = result.projects["catchall"].tasks[0]["data"]["hints_html"]
        self.assertNotIn("Examples in context", html)

    def test_mixed_harmony_rl_is_kept_and_rl_without_conditional_is_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "поезд", "label": "RL"},
                            {"text": "банк", "label": "RL"},
                            {"text": "спорт", "label": "RL"},
                        ],
                    },
                ],
            )

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")

        self.assertEqual([task["data"]["cyrl_word"] for task in result.tasks], ["банк", "поезд"])
        self.assertEqual(
            result.tasks[1]["data"]["auto_zamanalif"],
            "poyezd",
        )

    def test_russian_loanword_review_letters_are_exported_for_rl_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "сыр", "label": "RL"},
                            {"text": "роль", "label": "RL"},
                            {"text": "шофёр", "label": "RL"},
                            {"text": "тын", "label": "N"},
                            {"text": "щетка", "label": "RL"},
                        ],
                    },
                ],
            )

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")

        words = [task["data"]["cyrl_word"] for task in result.tasks]
        self.assertEqual(words, ["роль", "щетка"])
        by_word = {task["data"]["cyrl_word"]: task["data"] for task in result.tasks}
        self.assertEqual(
            by_word["роль"]["auto_zamanalif"],
            "rolʼ",
        )
        self.assertEqual(by_word["щетка"]["auto_zamanalif"], "şçetka")
        self.assertNotIn("<b>ь</b> ->", by_word["роль"]["hints_html"])

    def test_branch_analysis_only_reviews_origin_dependent_conversion(self) -> None:
        independent = conversion_branches("белән")
        dependent = conversion_branches("авыл")
        unavailable = conversion_branches("к")

        self.assertEqual(independent.state, "origin_independent")
        self.assertEqual(independent.native_dsl, "belän")
        self.assertEqual(independent.loanword_dsl, "belän")
        self.assertEqual(dependent.state, "origin_dependent")
        self.assertEqual(dependent.native_dsl, "awıl")
        self.assertEqual(dependent.loanword_dsl, "avıl")
        self.assertEqual(unavailable.state, "unconvertible")
        self.assertEqual(unavailable.native_dsl, "")
        self.assertEqual(unavailable.loanword_dsl, "k")

    def test_include_unknown_and_include_rl_flags(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "сүз", "label": "U"},
                            {"text": "проект", "label": "RL"},
                        ],
                    },
                ],
            )

            result = export_labelstudio_tasks_from_db(
                db_path,
                include_unknown=False,
                include_rl=False,
            )

        self.assertEqual(result.tasks, [])

    def test_converter_integration_and_clean_zamanalif_letters(self) -> None:
        self.assertEqual(convert_for_annotation("шәһәр", "N"), "şähär")
        self.assertEqual(convert_for_annotation("проект", "RL"), "proekt")
        self.assertEqual(convert_for_annotation("яңа", "N"), "yaña")
        self.assertEqual(convert_for_annotation("канат", " RL"), "kanat")
        self.assertEqual(convert_for_annotation("саескан", "N"), "sayısqan")
        self.assertEqual(convert_for_annotation("тавышкиметкеч", "N"), "tawışkimetkeç")
        self.assertEqual(convert_for_annotation("бакырелан", "N"), "baqırelan")
        self.assertEqual(convert_for_annotation("ю", "N"), "yü")
        self.assertEqual(
            convert_for_annotation_dsl("фамилия", "N"),
            "familiä",
        )

    def test_homonym_word_is_deferred_even_if_another_occurrence_is_unmarked(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [{"text": "сер", "label": "RL", "homonym": True}],
                    },
                    {
                        "id": "sent_2",
                        "tatar": True,
                        "tokens": [
                            {"text": "сер", "label": "N"},
                            {"text": "вакыт", "label": "N"},
                        ],
                    },
                ],
            )

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")

        self.assertEqual([task["data"]["cyrl_word"] for task in result.tasks], ["вакыт"])
        self.assertEqual(result.report["homonym_words_deferred_count"], 1)
        self.assertEqual(result.report["homonym_occurrences_skipped_count"], 2)

    def test_word_resolution_clears_bad_homonym_and_sets_effective_origin(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "һәм", "label": "N"},
                            {"text": "авыл", "label": "RL", "homonym": True},
                        ],
                    },
                    {
                        "id": "sent_2",
                        "tatar": True,
                        "tokens": [
                            {"text": "авыл", "label": "N"},
                        ],
                    },
                ],
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                save_word_resolution(conn, "авыл", "N")

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")

        self.assertEqual([task["data"]["cyrl_word"] for task in result.tasks], ["авыл"])
        self.assertEqual(result.tasks[0]["data"]["gemini_origin"], "N")
        self.assertEqual(result.report["homonym_words_deferred_count"], 0)

    def test_contextual_homonym_resolution_remains_deferred(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "сер", "label": "RL", "homonym": True},
                            {"text": "вакыт", "label": "N"},
                        ],
                    },
                ],
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                save_word_resolution(conn, "сер", "contextual_homonym")

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")

        self.assertEqual([task["data"]["cyrl_word"] for task in result.tasks], ["вакыт"])

    def test_reviewed_word_dictionary_persists_dsl_and_origin(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = Path(tmpdir) / "zamanalif.sqlite"

            save_reviewed_word(
                db_path,
                "проект",
                "pro{{E_GLIDE|plain=e|glide=ye}}kt",
                "RL",
            )
            reviewed = load_reviewed_words(db_path)

        self.assertEqual(reviewed["проект"].origin, "RL")
        self.assertEqual(
            reviewed["проект"].zamanalif_dsl,
            "pro{{E_GLIDE|plain=e|glide=ye}}kt",
        )

    def test_reviewed_word_never_reappears_after_import(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [{"text": "авыл", "label": "N"}],
                    }
                ],
            )
            save_reviewed_word(db_path, "авыл", "awıl", "N")

            result = export_labelstudio_tasks_from_db(db_path)

        self.assertEqual(result.tasks, [])
        self.assertEqual(result.report["reviewed_words_skipped_count"], 1)

    def test_ya_conversion_context_rules(self) -> None:
        self.assertEqual(convert_for_annotation("әдәбият", "N"), "ädäbiyat")
        self.assertEqual(convert_for_annotation("позиция", "RL"), "pozitsiä")
        self.assertEqual(convert_for_annotation("фамилия", "N"), "familiä")
        self.assertEqual(convert_for_annotation("як", "N"), "yaq")
        self.assertEqual(convert_for_annotation("ял", "N"), "yal")
        self.assertEqual(convert_for_annotation("ян", "N"), "yan")
        self.assertEqual(convert_for_annotation("яр", "N"), "yar")
        self.assertEqual(convert_for_annotation("ят", "N"), "yat")
        self.assertEqual(convert_for_annotation("ящик", "RL"), "yaşçik")
        self.assertEqual(convert_for_annotation("я", "N"), "yä")
        self.assertEqual(convert_for_annotation("яңалиф", "N"), "yañalif")
        self.assertEqual(convert_for_annotation("яшь", "N"), "yäş")
        self.assertEqual(convert_for_annotation("ярдәм", "N"), "yärdäm")
        self.assertEqual(convert_for_annotation("яшел", "N"), "yäşel")
        self.assertEqual(convert_for_annotation("яки", "RL"), "yäki")
        self.assertEqual(convert_for_annotation("дөнья", "N"), "dönya")
        self.assertEqual(convert_for_annotation("көньяк", "N"), "könyaq")
        self.assertEqual(convert_for_annotation("һәръяклап", "N"), "häryaqlap")
        self.assertEqual(
            convert_for_annotation_dsl("ладья", "RL"),
            "ladʼya",
        )

    def test_e_conversion_uses_pdf_context_rules(self) -> None:
        self.assertEqual(convert_for_annotation("электр", "RL"), "elektr")
        self.assertEqual(convert_for_annotation("телефон", "RL"), "telefon")
        self.assertEqual(convert_for_annotation("билет", "RL"), "bilet")
        self.assertEqual(convert_for_annotation("поездан", "RL"), "poyezdan")
        self.assertEqual(convert_for_annotation("проекты", "RL"), "proektı")
        self.assertEqual(convert_for_annotation("крае", "RL"), "krayı")
        self.assertEqual(convert_for_annotation("бодуен", "RL"), "boduen")
        self.assertEqual(convert_for_annotation("нуриев", "RL"), "nuriev")
        self.assertEqual(convert_for_annotation("объект", "RL"), "obyekt")
        self.assertEqual(convert_for_annotation("съезда", "N"), "syezda")
        self.assertEqual(convert_for_annotation("йөзьеллык", "N"), "yözyıllıq")
        self.assertEqual(convert_for_annotation("меңьеллык", "N"), "meñyıllıq")
        self.assertEqual(convert_for_annotation("гәрәев", "RL"), "gäräyev")
        self.assertEqual(convert_for_annotation("егет", "N"), "yeget")
        self.assertEqual(convert_for_annotation("ел", "N"), "yıl")
        self.assertEqual(convert_for_annotation("ерак", "N"), "yıraq")
        self.assertEqual(convert_for_annotation("еш", "N"), "yış")
        self.assertEqual(convert_for_annotation("европа", "RL"), "yevropa")
        self.assertEqual(convert_for_annotation("европалы", "RL"), "yevropalı")
        self.assertEqual(convert_for_annotation("евразияле", "N"), "yewraziäle")
        self.assertEqual(convert_for_annotation("епископ", "RL"), "yepiskop")
        self.assertEqual(convert_for_annotation_dsl("епископаль", "RL"), "yepiskopalʼ")
        self.assertEqual(convert_for_annotation("ефәксыман", "N"), "yefäksıman")
        self.assertEqual(convert_for_annotation("е", "N"), "yı")
        self.assertEqual(convert_for_annotation("килүе", "N"), "kilüe")
        self.assertEqual(convert_for_annotation("пьеса", "N"), "pyesa")

    def test_ie_is_compact_in_new_conversion(self) -> None:
        cases = [
            ("тиеш", "N", "tieş"), ("тиен", "N", "tien"),
            ("мие", "N", "mie"), ("задание", "RL", "zadanie"),
            ("имение", "RL", "imenie"), ("приемник", "RL", "priemnik"),
            ("ориенталистика", "RL", "orientalistika"),
            ("Дмитриевка", "RL", "Dmitrievka"),
            ("ПРОЕКТ", "RL", "PROEKT"), ("Тиеш", "N", "Tieş"),
            ("иение", "RL", "ienie"), ("бийе", "N", "biye"),
            ("Вәлиев", "RL", "Wäliev"), ("Вәлиевнең", "N", "Wälievneñ"),
            ("Галиевләр", "RL", "Galievlär"),
        ]

        for word, label, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, label)
                self.assertEqual(dsl, expected)
                self.assertNotIn("E_GLIDE", dsl)

    def test_iya_stems_use_deterministic_compact_spelling(self) -> None:
        cases = [
            ("әдәбият", "ädäbiyat"),
            ("әүлия", "äwliä"),
            ("әүлиялек", "äwliälek"),
            ("риялы", "riälı"),
            ("риясыз", "riäsız"),
            ("риялану", "riälanu"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "N")
                self.assertEqual(dsl, expected)
                self.assertNotIn("{{", dsl)

    def test_reviewed_loan_stems_use_plain_e(self) -> None:
        cases = [
            ("проект", "proekt"), ("проекты", "proektı"),
            ("проектын", "proektın"), ("проектының", "proektınıñ"),
            ("проект-эзләнү", "proekt-ezlänü"), ("видеопроектор", "videoproektor"),
            ("Стройпроектнадзор", "Stroyproektnadzor"),
            ("проекциясе", "proeksiäse"), ("траекториясен", "traektoriäsen"),
            ("траекторияләренә", "traektoriälärenä"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(dsl, expected)
                classification = classify_project(word, "RL")
                self.assertEqual(classification["key"], "catchall")
                self.assertEqual(classification["dsl_rules"], [])

    def test_no_new_e_glide_project_or_dsl_metadata_is_generated(self) -> None:
        words = ["проект", "тиеш", "задание"]
        for word in words:
            with self.subTest(word=word):
                self.assertEqual(classify_project(word, "RL" if word != "тиеш" else "N"), {
                    "key": "catchall",
                    "title": "Catchall word review",
                    "dsl_rules": [],
                })

    def test_cyrillic_yery_is_deterministic_short_i(self) -> None:
        cases = [
            ("музыка", "muzıka", "muzıka"),
            (
                "музыкаль",
                "muzıkalʼ",
                "muzıkalʼ",
            ),
            ("музыкасын", "muzıkasın", "muzıkasın"),
            ("музыкасына", "muzıkasına", "muzıkasına"),
            ("сыр", "sır", "sır"),
            ("посылка", "posılka", "posılka"),
            ("вышка", "vışka", "vışka"),
        ]

        for word, expected_dsl, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(dsl, expected_dsl)
                self.assertEqual(resolve_dsl(dsl), expected)

    def test_mostaqil_keeps_approved_stem_before_suffixes(self) -> None:
        cases = [
            ("мөстәкыйль", "möstäqıyl"),
            ("мөстәкыйльлеге", "möstäqıyllege"),
            ("мөстәкыйльлек", "möstäqıyllek"),
        ]

        for word, expected in cases:
            for origin in ("N", "RL"):
                with self.subTest(word=word, origin=origin):
                    dsl = convert_for_annotation_dsl(word, origin)
                    self.assertEqual(dsl, expected)
                    self.assertEqual(resolve_dsl(dsl, {"MOSTAQIL": "pdf"}), expected)

    def test_reviewed_loan_boundaries_and_overlapping_suffix_corrections(self) -> None:
        for word, expected in (
            ("факттагы", "faktağı"),
            ("Ташкенттагы", "Taşkentağı"),
            ("Фонтейнның", "Fonteynıñ"),
            ("пуктта", "pukta"),
            ("фронттагыларның", "frontağılarnıñ"),
            ("дизайн-проекттан", "dizayn-proektan"),
            ("мартта", "martta"),
            ("марттан", "marttan"),
            ("марттагы", "marttağı"),
            ("августта", "avgustta"),
            ("августтан", "avgusttan"),
            ("августтагы", "avgusttağı"),
            ("посттравматик", "posttravmatik"),
            ("спектакльләр", "spektaklʼlär"),
        ):
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)

    def test_reviewed_january_source_variants(self) -> None:
        for word, label, expected in (
            ("январендагыча", "RL", "yanvarendağıça"),
            ("гинварында", "RL", "ğinwarında"),
            ("гыйнврыннан", "N", "ğinwrınnan"),
        ):
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, label), expected)

    def test_metal_family_keeps_written_l(self) -> None:
        cases = [
            ("метал", "metal"),
            ("металл", "metall"),
            ("металлга", "metallğa"),
            ("металлар", "metallar"),
            ("металллы", "metallı"),
            ("металлургия", "metallurgiä"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "N")
                self.assertEqual(dsl, expected)
                self.assertEqual(resolve_dsl(dsl), expected)

    def test_native_vowel_before_e_uses_y_glide_vowel_harmony(self) -> None:
        self.assertEqual(convert_for_annotation("аерым", "N"), "ayırım")
        self.assertEqual(convert_for_annotation("оешма", "N"), "oyışma")
        self.assertEqual(convert_for_annotation("куеп", "N"), "quyıp")
        self.assertEqual(convert_for_annotation("буенча", "N"), "buyınça")
        self.assertEqual(convert_for_annotation("кыен", "N"), "qıyın")
        self.assertEqual(convert_for_annotation("сыеп", "N"), "sıyıp")
        self.assertEqual(convert_for_annotation("җыенам", "N"), "cıyınam")
        self.assertEqual(convert_for_annotation("гәет", "N"), "gäyet")
        self.assertEqual(convert_for_annotation("бөек", "N"), "böyek")
        self.assertEqual(convert_for_annotation("төен-төйнә", "N"), "töyen-töynä")

    def test_awwal_family_preserves_written_ue(self) -> None:
        for origin in ("N", "RL"):
            self.assertEqual(convert_for_annotation("Әүвәлгеләрнең", origin), "Äüwälgelärneñ")
        self.assertEqual(convert_for_annotation("әввәлге", "N"), "äwwälge")
        self.assertEqual(convert_for_annotation("рабигыльәүвәл", "N"), "rabiğıläüwäl")
        self.assertEqual(convert_for_annotation("рабигыль-әүвәл", "N"), "rabiğıl-äüwäl")

    def test_reviewed_name_stems_and_endings_in_both_origins(self) -> None:
        for word, expected in {
            "Голльның": "Gollʼnıñ",
            "Эйзенхауэрның": "Eyzenxauernıñ",
            "Бьярмияне": "Byarmiäne",
            "Бьярмланд": "Byarmland",
            "Елаур": "Yelaur",
            "даниялеләрне": "daniälelärne",
        }.items():
            for label in ("N", "RL"):
                with self.subTest(word=word, label=label):
                    self.assertEqual(convert_for_annotation(word, label), expected)

    def test_surname_v_endings_are_converted_as_v(self) -> None:
        self.assertEqual(convert_for_annotation("гыймадиева", "RL"), "ğıymadieva")
        self.assertEqual(convert_for_annotation("гыймадиевна", "RL"), "ğıymadievna")
        self.assertEqual(convert_for_annotation("Гыйльмиев", "RL"), "Ğıylmiev")
        self.assertEqual(convert_for_annotation("гыйльмиевнең", "N"), "ğıylmievneñ")
        self.assertEqual(convert_for_annotation("Дәүләтгильдиевләр", "RL"), "Däwlätğildievlär")
        self.assertEqual(convert_for_annotation("Дәүлэтгильдиевләр", "RL"), "Däwletğildievlär")
        self.assertEqual(convert_for_annotation("Мингалиев", "RL"), "Minğaliev")
        self.assertEqual(convert_for_annotation("Габделвәлиев", "RL"), "Ğabdelwäliev")
        self.assertEqual(convert_for_annotation("Шәвәлиев", "RL"), "Şäwäliev")
        self.assertEqual(convert_for_annotation("Ризванов", "RL"), "Rizwanov")
        self.assertEqual(convert_for_annotation("Ризванованың", "N"), "Rizwanovanıñ")
        self.assertEqual(convert_for_annotation("Ризвановка", "RL"), "Rizwanovqa")
        self.assertEqual(convert_for_annotation("Яушевларның", "N"), "Yauşevlarnıñ")
        self.assertEqual(convert_for_annotation("Яушевләрнең", "RL"), "Yauşevlärneñ")
        self.assertEqual(convert_for_annotation("Гилязов", "N"), "Gilyazov")
        self.assertEqual(convert_for_annotation("Гилязовага", "N"), "Gilyazovağa")
        self.assertEqual(convert_for_annotation("миңнегалиевага", "N"), "miñneğalievağa")
        self.assertEqual(convert_for_annotation("Корбангалиев", "RL"), "Qorbanğaliev")
        self.assertEqual(convert_for_annotation("корбангалиевне", "N"), "qorbanğalievne")
        self.assertEqual(convert_for_annotation("мәһдиев", "N"), "mähdiev")
        self.assertEqual(convert_for_annotation("әлмиев", "N"), "älmiev")
        self.assertEqual(convert_for_annotation("Нуриев", "RL"), "Nuriev")
        self.assertEqual(convert_for_annotation("әлмиевкә", "N"), "älmiewkä")
        self.assertEqual(convert_for_annotation("сәлимев", "N"), "sälimev")
        self.assertEqual(convert_for_annotation("юлдашев", "N"), "yuldaşev")
        self.assertEqual(convert_for_annotation("юлдашева", "N"), "yuldaşeva")
        self.assertEqual(convert_for_annotation("булатов", "N"), "bulatov")
        self.assertEqual(convert_for_annotation("булатова", "N"), "bulatova")
        self.assertEqual(convert_for_annotation("вакыт", "N"), "waqıt")
        self.assertEqual(convert_for_annotation("актив", "RL"), "aktiv")

    def test_loanword_yerı_uses_short_i_by_default(self) -> None:
        self.assertEqual(convert_for_annotation("алфавиты", "RL"), "alfavitı")
        self.assertEqual(convert_for_annotation("классы", "RL"), "klassı")
        self.assertEqual(convert_for_annotation("руханый", "RL"), "ruxanıy")
        self.assertEqual(convert_for_annotation("сыйр", "RL"), "sıyr")
        self.assertEqual(convert_for_annotation("сыр", "RL"), "sır")
        self.assertEqual(convert_for_annotation("музыка", "RL"), "muzıka")
        self.assertEqual(convert_for_annotation("посылка", "RL"), "posılka")
        self.assertEqual(convert_for_annotation("вышка", "RL"), "vışka")

    def test_loanword_tatar_law_suffix_is_deterministic(self) -> None:
        cases = [
            ("граверлау", "RL", "graverlaw"),
            ("консервлау", "RL", "konservlaw"),
            ("страховкалау", "RL", "straxovkalaw"),
            ("боулинг", "RL", "bowling"),
            ("культура", "RL", "kulʼtura"),
        ]

        for word, label, expected in cases:
            with self.subTest(word=word, label=label):
                self.assertEqual(convert_for_annotation(word, label), expected)
                self.assertEqual(resolve_dsl(convert_for_annotation_dsl(word, label)), expected)

    def test_loanword_stem_final_ts_and_s_are_deterministic(self) -> None:
        cases = [
            ("индеец", "RL", "indeyes"),
            ("леденец", "RL", "ledenets"),
            ("новобранец", "RL", "novobranets"),
            ("полководец", "RL", "polkovodes"),
            ("ранец", "RL", "ranes"),
        ]

        for word, label, expected in cases:
            with self.subTest(word=word, label=label):
                self.assertEqual(convert_for_annotation(word, label), expected)
                self.assertEqual(convert_for_annotation_dsl(word, label), expected)

    def test_native_k_g_use_local_vowel_context(self) -> None:
        self.assertEqual(convert_for_annotation("китап", "N"), "kitap")
        self.assertEqual(convert_for_annotation("мәктәп", "N"), "mäktäp")
        self.assertEqual(convert_for_annotation("икмәк", "N"), "ikmäk")
        self.assertEqual(convert_for_annotation("икмәге", "N"), "ikmäge")
        self.assertEqual(convert_for_annotation("актүш", "N"), "aqtüş")
        self.assertEqual(convert_for_annotation("бакыр", "N"), "baqır")
        self.assertEqual(convert_for_annotation("гасыр", "N"), "ğasır")
        self.assertEqual(convert_for_annotation("гөл", "N"), "göl")

    def test_native_k_g_use_kich_suffix_context(self) -> None:
        self.assertEqual(convert_for_annotation("ерткыч", "N"), "yırtqıç")
        self.assertEqual(convert_for_annotation("ачкыч", "N"), "açqıç")
        self.assertEqual(convert_for_annotation("күрсәткеч", "N"), "kürsätkeç")
        self.assertEqual(convert_for_annotation("хәлиткеч", "N"), "xälitkeç")

    def test_native_exlaq_stem_keeps_q_in_derivatives(self) -> None:
        cases = [
            ("әхлак", "äxlaq"),
            ("әхлаки", "äxlaqi"),
            ("әхлаксыз", "äxlaqsız"),
            ("әхлаксызлык", "äxlaqsızlıq"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_native_surname_stems_keep_origin_stem_and_surname_v(self) -> None:
        cases = [
            ("гилемханов", "ğilemxanov"),
            ("гилмиев", "ğilmiev"),
            ("гәлимов", "ğälimov"),
            ("мөбарәков", "möbaräkov"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_azerbaijani_and_uzbek_surnames_keep_reviewed_stems(self) -> None:
        cases = [
            ("Азертюрк", "Azertürk"),
            ("Азертюркнең", "Azertürkneñ"),
            ("Алявия", "Aläviya"),
            ("Алявиянең", "Aläviyaneñ"),
        ]
        for word, expected in cases:
            for origin in ("N", "RL"):
                with self.subTest(word=word, origin=origin):
                    self.assertEqual(convert_for_annotation_dsl(word, origin), expected)

    def test_khiva_uses_uzbek_stem_before_tatar_suffixes(self) -> None:
        for word, expected in (("Хива", "Xiva"), ("хивалы", "xivalı"), ("Хиваның", "Xivanıñ")):
            for origin in ("N", "RL"):
                with self.subTest(word=word, origin=origin):
                    self.assertEqual(convert_for_annotation_dsl(word, origin), expected)

    def test_rkail_keeps_published_given_name_before_tatar_suffixes(self) -> None:
        for word, expected in (("Ркаил", "Rkail"), ("Ркаилнең", "Rkailneñ")):
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)
                self.assertEqual(annotation_suggestion(word, "U"), expected)

    def test_native_garep_stem_uses_arabic_origin_g(self) -> None:
        self.assertEqual(
            convert_for_annotation("гәрәпчә-татарча", "N"),
            "ğäräpçä-tatarça",
        )
        self.assertEqual(
            convert_for_annotation_dsl("гәрәпчә-татарча", "N"),
            "ğäräpçä-tatarça",
        )

    def test_loanword_g_stems_use_plain_g(self) -> None:
        self.assertEqual(convert_for_annotation("гараж", "RL"), "garaj")
        self.assertEqual(convert_for_annotation("газет", "RL"), "gazet")
        self.assertEqual(convert_for_annotation("график", "RL"), "grafik")
        self.assertEqual(convert_for_annotation("дифтонг", "RL"), "diftong")
        self.assertEqual(convert_for_annotation("джунгли", "RL"), "djungli")
        self.assertEqual(convert_for_annotation("географик", "RL"), "geografik")
        self.assertEqual(convert_for_annotation("интрига", "RL"), "intriga")

    def test_loanword_stems_with_tatar_suffixes_use_suffix_gk(self) -> None:
        cases = [
            ("пландагыдан", "plandağıdan"),
            ("формалаштырганда", "formalaştırğanda"),
            ("пропаганда", "propaganda"),
            ("метрга", "metrğa"),
            ("газга", "gazğa"),
            ("рига", "riga"),
            ("министрлыгының", "ministrlığınıñ"),
            ("агентлыгына", "agentlığına"),
            ("полыгы", "polıgı"),
            ("тревога", "trevoga"),
            ("мониторингын", "monitoringın"),
            ("табиб-стоматологын", "tabib-stomatologın"),
            ("авторлыгын", "avtorlığın"),
            ("комплектлылыгы", "komplektlılığı"),
            ("графлык", "graflıq"),
            ("коллективтагы", "kollektivtağı"),
            ("маскировкаланмаган", "maskirovkalanmağan"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_loanword_stems_with_native_mixed_suffixes(self) -> None:
        cases = [
            ("закон", "zakon"),
            ("законсыз", "zakonsız"),
            ("закончалыклар", "zakonçalıqlar"),
            ("закончалыклары", "zakonçalıqları"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_hyphenated_loanwords_guess_native_tatar_parts(self) -> None:
        cases = [
            ("уку-консультация", "uqu-konsulʼtatsiä"),
            ("заездлар-чыгу", "zayezdlar-çığu"),
            ("рәсем-иллюстрацияләре", "räsem-illyustratsiäläre"),
            ("активның-партия", "aktivnıñ-partiä"),
            ("мәгълүмати-телекоммуникацияләр", "mäğlümati-telekommunikatsiälär"),
            ("радио-телевидениедә", "radio-televideniedä"),
            ("бизнес-фестивальләр", "biznes-festivalʼlär"),
            ("социал-демократиянең", "sotsial-demokratiäneñ"),
            ("социал-демократларның", "sotsial-demokratlarnıñ"),
            ("киловатт-сәгәт", "kilovatt-säğät"),
            ("киловатт-сәгать", "kilovatt-säğat"),
            ("декоратив-сәнгать", "dekorativ-sänğat"),
            ("фәнни-публицистик", "fänni-publitsistik"),
            ("күн-галантерея", "kün-galantereya"),
            ("прогресс-тәрәкъкыят", "progress-täräqqıyät"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)
                self.assertEqual(resolve_dsl(convert_for_annotation_dsl(word, "RL")), expected)

    def test_loanword_final_ka_is_not_policy_dsl(self) -> None:
        cases = [
            ("кубка", "kubka"),
            ("булавка", "bulavka"),
            ("палатка", "palatka"),
            ("форсунка", "forsunka"),
            (
                "фотоплёнка",
                "fotoplyonka",
            ),
        ]

        for word, expected_dsl in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(dsl, expected_dsl)
                self.assertNotIn("RL_FINAL_KA", dsl)

        self.assertEqual(classify_project("булавка", "RL")["key"], "catchall")
        self.assertEqual(
            classify_project("фотоплёнка", "RL")["key"],
            "catchall",
        )

    def test_conflicting_arabic_initial_ga_uses_plain_preferred_form(self) -> None:
        cases = [
            ("гади", "ğadi"),
            ("гадиләштерергә", "ğadiläşterergä"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "N")
                self.assertEqual(dsl, expected)
                self.assertEqual(resolve_dsl(dsl), expected)

    def test_initial_ga_respects_mixed_word_vowels(self) -> None:
        cases = [
            ("гадәт", "ğadät"),
            ("гаеп", "ğayıp"),
            ("гаярь", "ğäyär"),
            ("гаять", "ğäyät"),
            ("гаскәр", "ğaskär"),
            ("гамәлдә", "ğamäldä"),
            ("гарип", "ğarip"),
            ("гасыр", "ğasır"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_giy_compaction_respects_mixed_word_vowels(self) -> None:
        cases = [
            ("гыйбадәт", "ğıybadät"),
            ("гыйбадәтханә", "ğıybadätxanä"),
            ("гыйбарә", "ğıybarä"),
            ("гыйльми", "ğıylmi"),
            ("зәгыйфь", "zäğıyf"),
            ("шагыйрь", "şağıyr"),
            ("шагыйрьнең", "şağıyrneñ"),
            ("шагыйрә", "şağıyrä"),
            ("шагыйрь-шагыйрәләр", "şağıyr-şağıyrälär"),
            ("Шагыйрьҗан", "Şağıyrcan"),
            ("кагыйдә", "qağıydä"),
            ("табигый", "tabiğıy"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_non_compacting_giy_words_stay_plain(self) -> None:
        self.assertEqual(convert_for_annotation_dsl("гыйбрәтле", "N"), "ğıybrätle")
        self.assertEqual(convert_for_annotation_dsl("гыйсъян", "N"), "ğıysyan")
        self.assertEqual(convert_for_annotation_dsl("гыйшык", "N"), "ğıyşıq")

    def test_final_at_respects_mixed_word_vowels(self) -> None:
        cases = [
            ("васыять", "wasıyät"),
            ("итагатьсез", "itağatsez"),
            ("канәгатьләндерергә", "qanäğatländerergä"),
            ("риваять", 'riwayat'),
            ("сәгать", "säğat"),
            ("сәгатькәчә", "säğatkäçä"),
            ("сәнгате", "sänğate"),
            ("табигатьтән", "tabiğattän"),
            ("җәмәгать", "cämäğat"),
            ("мөрәҗәгать", "möräcäğat"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_mixed_vowels_bypass_lexical_rewrites_but_keep_other_corrections(self) -> None:
        cases = {
            "гарәпләренең": "ğaräpläreneñ", "сәгать": "säğat",
            "мәгариф": "mäğarif", "гамәл": "ğamäl",
            "мәкалә": "mäqalä", "гарипов": "ğaripov",
            "коръән": "qorʼän", "таэмин": "täʼmin",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)

    def test_jamgiyat_stem_preserves_dotless_i_and_explicit_glide(self) -> None:
        cases = [
            ("җәмгыять", "cämğıyät"),
            ("җәмгыяте", "cämğıyäte"),
            ("җәмгыятьтәге", "cämğıyättäge"),
            ("җәмгыять-җәмгыять", "cämğıyät-cämğıyät"),
            ("Җәмгыяте", "Cämğıyäte"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "N")
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(dsl, expected)
                self.assertNotIn("{{", dsl)

    def test_native_ek_to_iyq_words_are_deterministic(self) -> None:
        cases = [
            ("аек", "ayıq"),
            ("боек", "boyıq"),
            ("каек", "qayıq"),
            ("каекчы", "qayıqçı"),
            ("кыек", "qıyıq"),
            ("лаек", "layıq"),
            ("лаеклы", "layıqlı"),
            ("мыек", "mıyıq"),
            ("оек", "oyıq"),
            ("оекбашлар", "oyıqbaşlar"),
            ("оешкан", "oyışqan"),
            ("оешканлык", "oyışqanlıq"),
            ("сыек", "sıyıq"),
            ("сыекланырга", "sıyıqlanırğa"),
            ("сыеклык", "sıyıqlıq"),
            ("сыекча", "sıyıqça"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_soyak_stem_keeps_k_deterministically(self) -> None:
        cases = [
            ("сөяк", "söyäk"),
            ("сөяккә", "söyäkkä"),
            ("сөякле", "söyäkle"),
            ("аксөякләр", "aqsöyäklär"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_toyak_stem_keeps_k_deterministically_in_compounds(self) -> None:
        cases = [
            ("вак-төяк", "waq-töyäk"),
            ("көньяк-көнчыгыш", "könyaq-könçığış"),
            ("карлы-яңгырлы", "qarlı-yañğırlı"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_front_ya_k_stems_keep_k_deterministically(self) -> None:
        cases = [
            ("гүяки", "güyäki"),
            ("өянке", "öyänke"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_har_hich_qay_stems_are_deterministic(self) -> None:
        cases = [
            ("һичкайда", "hiçqayda"),
            ("һичкая", "hiçqaya"),
            ("һәркайда", "härqayda"),
            ("һәркайсы", "härqaysı"),
            ("һәркайсында", "härqaysında"),
            ("һәркайчан", "härqayçan"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_ber_q_compounds_are_deterministic(self) -> None:
        cases = [
            ("беркайда", "berqayda"),
            ("беркайчан", "berqayçan"),
            ("беркая", "berqaya"),
            ("беркатлы", "berqatlı"),
            ("беркатлылык", "berqatlılıq"),
            ("берникадәр", "berniqadär"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_vazifa_arabic_stem_is_deterministic(self) -> None:
        cases = [
            ("вазифа", 'wazifa'),
            ("вазифага", "wazifağa"),
            ("вазифалары", "wazifaları"),
            ("вазифаны", "wazifanı"),
            ("вазифасы", "wazifası"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_arabic_persian_k_to_q_stems_are_deterministic(self) -> None:
        cases = [
            ("дикъкать", "diqqat"),
            ("дикъкатьсез", "diqqatsez"),
            ("вәкаләт", "wäqalät"),
            ("инкарь", "inqar"),
            ("инкыйлаб", "inqıylab"),
            ("каракүл", "qarakül"),
            ("каракүлдән", "qaraküldän"),
            ("мәкаль", "mäqal"),
            ("мәкалә", "mäqalä"),
            ("мөкатдәс", "möqatdäs"),
            ("мәшәкать", "mäşäqat"),
            ("мәшәкатьле", "mäşäqatle"),
            ("мәшәкатьләр", "mäşäqatlär"),
            ("мәшәкатьләргә", "mäşäqatlärgä"),
            ("мәшәкатьләре", "mäşäqatläre"),
            ("нәкыш", "näqış"),
            ("сәркатип", "särqatip"),
            ("сәркатиплек", "särqatiplek"),
            ("тәкать", "täqat"),
            ("тәкатьле", "täqatle"),
            ("тәрәккый", "täräqqıy"),
            ("тәнкыйть", "tänqıyt"),
            ("тәнкыйтьләргә", "tänqıytlärgä"),
            ("тәнкыйтьче", "tänqıytçe"),
            ("тәшрик", "täşriq"),
            ("вакиф", "waqif"),
            ("фәкать", "fäqat"),
            ("фәкыйрь", "fäqıyr"),
            ("фәкыйрьлеккә", "fäqıyrlekkä"),
            ("фәкыйрьләнү", "fäqıyrlänü"),
            ("әфкяре", "äfqäre"),
            ("әл-әфкяр", "äl-äfqär"),
            ("шәфкать", "şäfqat"),
            ("шәфкатьле", "şäfqatle"),
            ("шәфкатьлелек", "şäfqatlelek"),
            ("шәфкатьсез", "şäfqatsez"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_reviewed_kar_variants_share_their_family_stems(self) -> None:
        cases = [
            ("сәнгатькяр", "sänğatkär"),
            ("сәнгатькярләребез", "sänğatkärlärebez"),
            ("Сәнгатькәрләреннән", "Sänğatkärlärennän"),
            ("фидакярлекләр", "fidakärleklär"),
            ("фидакарьлегебезне", "fidakärlegebezne"),
            ("Фидакаръ", "Fidakär"),
            ("фидәкарь", "fidakär"),
            ("ядкярән", "yädkärän"),
            ("йәдкәрләрне", "yädkärlärne"),
            ("истәлек-ядкаремне", "istälek-yädkäremne"),
            ("пәрһизкяр", "pärhizkär"),
        ]
        for word, expected in cases:
            for origin in ("N", "RL"):
                with self.subTest(word=word, origin=origin):
                    self.assertEqual(convert_for_annotation_dsl(word, origin), expected)
            with self.subTest(word=word, origin="U"):
                self.assertEqual(annotation_suggestion(word, "U"), expected)

    def test_historical_zawq_stem_and_modern_zawyq(self) -> None:
        for word, expected in (("Зәук", "Zäwq"), ("зәүкъ", "zäwq"), ("зәүкый", "zäwqıy")):
            for origin in ("N", "RL"):
                with self.subTest(word=word, origin=origin):
                    self.assertEqual(convert_for_annotation_dsl(word, origin), expected)
        self.assertEqual(convert_for_annotation_dsl("зәвыклы", "N"), "zäwıqlı")

    def test_reviewed_arabic_lya_forms_use_front_vowel_without_glide(self) -> None:
        cases = [
            ("бәлягате", "bäläğate"),
            ("өслүб-бәлягать", "öslüb-bäläğat"),
            ("бәлагать", "bälağat"),
            ("Хәлляж", "Xälläj"),
            ("әл-хәлляҗгә", "äl-xälläcgä"),
            ("Халлаҗ", "Xallac"),
        ]
        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_ya_stems_preserve_mixed_word_vowels(self) -> None:
        cases = [
            ("киная", "kinayä"),
            ("кинаяле", "kinayäle"),
            ("кинаяләп", "kinayäläp"),
            ("кинаяләрен", "kinayälären"),
            ("кыямәт", "qiämät"),
            ("Кыямәткә", "Qiämätkä"),
            ("Кыямәттә", "Qiämättä"),
            ("кыяфәт", "qıyäfät"),
            ("кыяфәте", "qıyäfäte"),
            ("кыяфәтле", "qıyäfätle"),
            ("кыяфәттә", "qıyäfättä"),
            ("төс-кыяфәтен", "tös-qıyäfäten"),
            ("хыянәт", "xıyänät"),
            ("хыянәтчеләрчә", "xıyänätçelärçä"),
            ("ямь", "yäm"),
            ("ямьсез", "yämsez"),
            ("япь-яшь", "yäp-yäş"),
            ("яп-яшь", "yäp-yäş"),
            ("яп-яш", "yäp-yäş"),
            ("идеяләрендә", "ideyalärendä"),
            ("батареяләрнең", "batareyalärneñ"),
            ("ассамблеясе", "assambleyase"),
            ("өязендәге", "öyäzendäge"),
            ("ящикларын", "yaşçikların"),
            ("вәзгыятендә", "wäzğıyätendä"),
            ("вазгыятеннән", "wazğıyätennän"),
            ("вилаятенә", "wilayatenä"),
            ("җинаятьчелек", "cinayätçelek"),
            ("җинаятенә", "cinayätenä"),
            ("жинаят", "jinayät"),
            ("җинаять-үтәтү", "cinayät-ütätü"),
            ("шәргыя", "şärğıyä"),
            ("шәргыясенә", "şärğıyäsenä"),
            ("тәрәкъкыятенә", "täräqqıyätenä"),
            ("зар-шикаятьләре", "zar-şiqayätläre"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_gha_stems_preserve_mixed_word_vowels(self) -> None:
        cases = [
            ("мөгаллим", "möğallim"),
            ("мөгамәлә", "möğamälä"),
            ("мөгамәләле", "möğamäläle"),
            ("пәйгамбәр", "päyğambär"),
            ("пәйгамбәрлек", "päyğambärlek"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_general_apostrophe_and_sign_conversions(self) -> None:
        self.assertEqual(convert_for_annotation("роль", "RL"), "rolʼ")
        self.assertEqual(convert_for_annotation("культура", "RL"), "kulʼtura")
        self.assertEqual(convert_for_annotation("секретарь", "RL"), "sekretarʼ")
        self.assertEqual(convert_for_annotation_dsl("роль", "RL"), "rolʼ")
        self.assertEqual(convert_for_annotation_dsl("культура", "RL"), "kulʼtura")
        self.assertEqual(convert_for_annotation_dsl("секретарь", "RL"), "sekretarʼ")
        self.assertEqual(convert_for_annotation_dsl("коньяк", "RL"), "konʼyak")
        self.assertEqual(convert_for_annotation_dsl("тальян", "RL"), "talʼyan")
        self.assertEqual(convert_for_annotation_dsl("объективлык", "RL"), "obyektivlıq")
        self.assertEqual(convert_for_annotation_dsl("ателье", "RL"), "atelʼye")
        cases = {
            "батальон": "batalʼon",
            "павильон": "pavilʼon",
            "компаньон": "kompanʼon",
            "почтальон": "poçtalʼon",
            "гильотина": "gilʼotina",
            "мурильо": "murilʼo",
            "казаньоргсинтез": "kazanʼorgsintez",
            "батальонга": "batalʼonğa",
            "павильоннарында": "pavilʼonnarında",
            "Батальон": "Batalʼon",
            "БАТАЛЬОН": "BATALʼON",
            "батьобьо": "batʼobʼo",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                converted = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(converted, expected)
                self.assertNotIn("RUS_SOFT_SIGN_O", converted)

    def test_removed_russian_soft_sign_o_dsl_is_unknown(self) -> None:
        old_dsl = "batal{{RUS_SOFT_SIGN_O|omit=|preserve=ʼ|apostrophe_y=ʼy}}on"
        with self.assertRaisesRegex(DslError, "unknown rule id: RUS_SOFT_SIGN_O"):
            parse_dsl(old_dsl)
        with self.assertRaisesRegex(DslError, "unknown policy rules: RUS_SOFT_SIGN_O"):
            resolve_dsl("batalʼon", {"RUS_SOFT_SIGN_O": "apostrophe_y"})

    def test_russian_sign_e_is_deterministic_in_every_context(self) -> None:
        cases = {
            "пьеса": "pyesa",
            "ателье": "atelʼye",
            "барьер": "baryer",
            "премьер": "premyer",
            "печенье": "peçenʼye",
            "статья": "statya",
            "статьёй": "statyoy",
            "объект": "obyekt",
            "съезд": "syezd",
            "подъезд": "podyezd",
            "субъект": "subyekt",
            "пьесахье": "pyesaxʼye",
            "пьесапьеса": "pyesapyesa",
            "Пьеса": "Pyesa",
            "ПЬЕСА": "PYESA",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)
                dsl = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(dsl, expected)
                self.assertNotIn("RUS_SIGN_E", dsl)

    def test_separating_hard_sign_before_yu_uses_the_glide_alone(self) -> None:
        for word, expected in {
            "адъютант": "adyutant",
            "генерал-адъютантларны": "general-adyutantlarnı",
            "адъюнкты": "adyunktı",
            "конъюнктур": "konyunktur",
            "конъюнктурасына": "konyunkturasına",
            "КОНЪЮНКТУРА": "KONYUNKTURA",
            "нью-йорк": "nʼyu-york",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_native_sign_e_sequences_remain_native(self) -> None:
        for word, expected in {
            "йөзьеллык": "yözyıllıq",
            "меңьеллык": "meñyıllıq",
            "унъеллык": "unyellıq",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_russian_jotated_softening_is_deterministic(self) -> None:
        cases = [
            ("бюро", "byuro"),
            ("вафля", "vaflya"),
            ("шофёр", "şofyor"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                dsl = convert_for_annotation_dsl(word, "RL")
                self.assertEqual(dsl, expected)
                self.assertNotIn("RUS_JOTATION", dsl)

    def test_settlement_stem_keeps_yo_and_its_written_final_consonant(self) -> None:
        for word, expected in {
            "Поселок": "Posyolok",
            "посёлок": "posyolok",
            "поселогын": "posyologın",
            "посёлогында": "posyologında",
            "поселогындә": "posyologındä",
            "поселение": "poselenie",
        }.items():
            for label in ("N", "RL"):
                with self.subTest(word=word, label=label):
                    self.assertEqual(convert_for_annotation_dsl(word, label), expected)

    def test_actor_stem_with_written_endings(self) -> None:
        for word, expected in {
            "Актерлык": "Aktyorlıq",
            "актерларыбыз": "aktyorlarıbız",
            "актёрлары": "aktyorları",
            "характерлы": "xarakterlı",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_standalone_green_adjective_forms(self) -> None:
        for word, expected in {
            "Зеленая": "Zelyonaya",
            "Зеленый": "Zelyonıy",
            "зеленые": "zelyonıye",
            "зелёные": "zelyonıye",
            "Зеленодольск": "Zelenodolʼsk",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_split_green_adjective_and_landscaping_participles(self) -> None:
        for word, expected in {
            "Зе-леная": "Ze-lyonaya",
            "Озелененные": "Ozelenyonnıye",
            "озелененных": "ozelenyonnıx",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_youth_noun_and_adjective_with_unprinted_yo(self) -> None:
        for word, expected in {
            "молодежь": "molodyoj",
            "молодежи": "molodyoji",
            "Молодежная": "Molodyojnaya",
            "Молодежный": "Molodyojnıy",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_reviewed_beryozov_names_and_endings(self) -> None:
        for word, expected in {
            "Березовая": "Beryozovaya",
            "Березовый": "Beryozovıy",
            "Березовские": "Beryozovskie",
            "Березовскийдан": "Beryozovskiydan",
            "Березовканы": "Beryozovkanı",
            "Березово": "Berezovo",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_oryol_place_name_and_tatar_case_endings(self) -> None:
        for word, expected in {
            "Орел": "Oryol",
            "Орелга": "Oryolğa",
            "Орелдан": "Oryoldan",
            "Орёлга": "Oryolğa",
            "Орель": "Orelʼ",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_kishinyov_city_name_and_hyphenated_form(self) -> None:
        for word, expected in {
            "Кишинев": "Kişinyov",
            "Кишинёв": "Kişinyov",
            "яссы-кишинев": "yassı-kişinyov",
        }.items():
            for label in ("N", "RL"):
                with self.subTest(word=word, label=label):
                    self.assertEqual(convert_for_annotation_dsl(word, label), expected)

    def test_kazyonny_preserves_the_printed_compound_ending(self) -> None:
        for word, expected in {
            "казенный": "kazyonnıy",
            "казенно-либераль": "kazyonno-liberalʼ",
            "казенный-либераль": "kazyonnıy-liberalʼ",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_kozyryok_stem_with_tatar_endings(self) -> None:
        for word, expected in {
            "козырек": "kozıryok",
            "козырёк": "kozıryok",
            "козырекларны": "kozıryoklarnı",
            "козырекларын": "kozıryokların",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_laryok_stem_with_tatar_endings(self) -> None:
        for word, expected in {
            "лареклар": "laryoklar",
            "ларёклар": "laryoklar",
            "ларекны": "laryoknı",
            "ларекларның": "laryoklarnıñ",
            "лареклардагы": "laryoklardağı",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_reviewed_possessive_vowel_in_inflected_loans(self) -> None:
        for word, expected in {
            "краеның": "krayınıñ",
            "строена": "stroyına",
            "маеннан": "mayınnan",
            "музеен": "muzeyen",
            "музейы": "muzeyı",
            "музеена": "muzeyena",
            "строевой": "stroyevoy",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_reviewed_russian_endings_and_tatar_possessives(self) -> None:
        for word, expected in {
            "новые": "novıye",
            "крепостное": "krepostnoye",
            "вожатые": "vojatıyı",
            "герое": "geroyı",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_undotted_yo_in_reviewed_forms_and_contextual_names(self) -> None:
        for word, expected in {
            "гете": "gyote",
            "пленкаларны": "plyonkalarnı",
            "мино-метчыларга": "mino-myotçılarğa",
            "ученые": "uçonıye",
            "петр": "petr",
            "королев": "korolev",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_gimnastyorka_and_tatar_adjective(self) -> None:
        for word, expected in {
            "гимнастерка": "gimnastyorka",
            "гимнастеркалы": "gimnastyorkalı",
            "гимнастёрка": "gimnastyorka",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_chertyozh_with_tatar_endings_and_russian_plural(self) -> None:
        for word, expected in {
            "чертежлар": "çertyojlar",
            "чертежлардан": "çertyojlardan",
            "чертежларның": "çertyojlarnıñ",
            "чертежларын": "çertyojların",
            "чертежларына": "çertyojlarına",
            "чертежлы": "çertyojlı",
            "чертежи": "çerteji",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_pilot_and_bookbinder_stems_with_tatar_endings(self) -> None:
        for word, expected in {
            "летчик": "lyotçik",
            "лётчик": "lyotçik",
            "летчиклар": "lyotçiklar",
            "летчикларга": "lyotçiklarğa",
            "переплетчиклар": "pereplyotçiklar",
            "переплётчиклар": "pereplyotçiklar",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_putyovka_stem_with_tatar_endings(self) -> None:
        for word, expected in {
            "путевка": "putyovka",
            "путевкалар": "putyovkalar",
            "путевкасы": "putyovkası",
            "путёвкалар": "putyovkalar",
            "путевкага": "putyovkağa",
            "путевкаларны": "putyovkalarnı",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_prizyor_stem_with_tatar_endings(self) -> None:
        for word, expected in {
            "призер": "prizyor",
            "призёр": "prizyor",
            "Призерлар": "Prizyorlar",
            "призерларга": "prizyorlarğa",
            "призерларны": "prizyorlarnı",
            "призерлары": "prizyorları",
            "призерларына": "prizyorlarına",
            "призеры": "prizyorı",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_kontrolyor_stem_with_tatar_endings(self) -> None:
        for word, expected in {
            "Контролер": "Kontrolyor",
            "контролердан": "kontrolyordan",
            "контролерлар": "kontrolyorlar",
            "контролерларны": "kontrolyorlarnı",
            "контролерлары": "kontrolyorları",
            "контролерларына": "kontrolyorlarına",
            "контролёрлар": "kontrolyorlar",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_partner_stem_with_tatar_endings(self) -> None:
        for word, expected in {
            "партнер": "partnyor",
            "партнерларының": "partnyorlarınıñ",
            "партнёрлык": "partnyorlıq",
            "партнерлыгы": "partnyorlığı",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_volunteer_inflections_and_separately_reviewed_bare_form(self) -> None:
        for word, expected in {
            "Волонтерлар": "Volontyorlar",
            "волонтерларын": "volontyorların",
            "волонтерлык": "volontyorlıq",
            "Волонтер": "Volonter",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_reviewed_pugachyov_and_chebyshyov_surnames(self) -> None:
        for word, expected in {
            "Пугачев": "Pugaçov",
            "Пугачева": "Pugaçova",
            "Пугачевның": "Pugaçovnıñ",
            "Чебышев": "Çebışov",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_khrushchev_surname_with_and_without_yo_dots(self) -> None:
        for word in ("Хрущевның", "Хрущёвның"):
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), "Xruşçovnıñ")

    def test_account_noun_keeps_yo_in_reviewed_forms(self) -> None:
        for word, expected in {
            "Счет": "Sçot",
            "счетларына": "sçotlarına",
            "счеттагы": "sçottağı",
            "счёттагы": "sçottağı",
            "счетчиклар": "sçotçiklar",
            "субсчетлар": "subsçotlar",
            "счетовой": "sçetovoy",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_calculation_stem_and_russian_plural_adjective(self) -> None:
        for word, expected in {
            "расчет": "rasçot",
            "расчетларны": "rasçotlarnı",
            "расчётлар": "rasçotlar",
            "хозрасчет": "xozrasçot",
            "Расчетные": "Rasçotnıye",
            "расчётные": "rasçotnıye",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_accounting_stem_with_written_endings(self) -> None:
        for word, expected in {
            "учет": "uçot",
            "Учеты": "Uçotı",
            "учетлау": "uçotlaw",
            "учетчиклар": "uçotçiklar",
            "учётының": "uçotınıñ",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_credit_stem_with_written_endings(self) -> None:
        for word, expected in {
            "зачет": "zaçot",
            "зачетларга": "zaçotlarğa",
            "зачетны": "zaçotnı",
            "зачёт": "zaçot",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_honour_stem_with_tatar_and_russian_endings(self) -> None:
        for word, expected in {
            "Почет": "Poçot",
            "почетлы": "poçotlı",
            "Почётлы": "Poçotlı",
            "почетный": "poçotnıy",
            "Почетного": "Poçotnogo",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_report_stem_with_written_endings(self) -> None:
        for word, expected in {
            "Отчет": "Otçot",
            "отчетларын": "otçotların",
            "отчётлар": "otçotlar",
            "отчестволар": "otçestvolar",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_miner_plural_and_quoted_farm_name(self) -> None:
        for word, expected in {
            "шахтерлар": "şaxtyorlar",
            "шахтерлары": "şaxtyorları",
            "шахтерларның": "şaxtyorlarnıñ",
            "шахтерларыннан": "şaxtyorlarınnan",
            "шахтёрлар": "şaxtyorlar",
            "Шахтер": "Şaxter",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_loan_stems_with_zho_and_written_endings(self) -> None:
        for word, expected in {
            "стажерның": "stajornıñ",
            "стажёрларга": "stajorlarğa",
            "тренажерлары": "trenajorları",
            "тренажёрының": "trenajorınıñ",
            "Дирижер": "Dirijor",
            "дирижёр": "dirijor",
            "дирижеры": "dirijorı",
            "дирижерлык": "dirijorlıq",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_director_stem_in_inflections_and_compounds(self) -> None:
        for word, expected in {
            "Режиссер": "Rejissyor",
            "режиссерларының": "rejissyorlarınıñ",
            "кинорежиссеры": "kinorejissyorı",
            "режиссёра": "rejissyora",
            "режиссура": "rejissura",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_section_33_yo_stems_with_written_endings(self) -> None:
        for word, expected in {
            "Шофер": "Şofyor",
            "шоферларга": "şofyorlarğa",
            "шофёрны": "şofyornı",
            "Самолетлар": "Samolyotlar",
            "самолётларның": "samolyotlarnıñ",
            "пулеметчик": "pulemyotçik",
            "минометларны": "minomyotlarnı",
            "миномётчик": "minomyotçik",
            "минометчыларга": "minomyotçılarğa",
            "пулемётлар": "pulemyotlar",
        }.items():
            for label in ("RL", "N"):
                with self.subTest(word=word, label=label):
                    self.assertEqual(convert_for_annotation_dsl(word, label), expected)

    def test_printed_yo_after_russian_sibilants(self) -> None:
        for word, expected in {
            "щётка": "şçotka",
            "отчёт": "otçot",
            "Биржёвка": "Birjovka",
            "шёпот": "şopot",
            "ОТЧЁТ": "OTÇOT",
            "шофёр": "şofyor",
        }.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_russian_jotated_softening_composes_with_iya_deterministically(self) -> None:
        dsl = convert_for_annotation_dsl("бюрократия", "RL")

        self.assertEqual(dsl, "byurokratiä")

    def test_russian_jotated_softening_composes_with_suffixes_deterministically(self) -> None:
        dsl = convert_for_annotation_dsl("изоляцияләү", "RL")

        self.assertEqual(dsl, "izolyatsiäläw")

    def test_russian_bu_front_is_deterministic(self) -> None:
        dsl = convert_for_annotation_dsl("вестибюль", "RL")

        self.assertEqual(
            dsl,
            "vestibyulʼ",
        )
        self.assertEqual(resolve_dsl(dsl), "vestibyulʼ")

    def test_russian_soft_sign_composes_with_plain_final_ka(self) -> None:
        dsl = convert_for_annotation_dsl("геральдика", "RL")

        self.assertEqual(
            dsl,
            "geralʼdika",
        )
        self.assertEqual(resolve_dsl(dsl), "geralʼdika")

    def test_separating_soft_sign_before_i(self) -> None:
        cases = {
            "мурьино": "muryino",
            "семьи": "semyi",
            "контрольисәп": "kontrolʼisäp",
        }
        for word, expected in cases.items():
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected)

    def test_russian_jotated_softening_and_final_soft_sign_are_deterministic(self) -> None:
        dsl = convert_for_annotation_dsl("князь", "RL")

        self.assertEqual(dsl, "knyazʼ")

    def test_miyaw_lexical_override_respects_mixed_word_vowels(self) -> None:
        cases = [
            ("мияубикә", "miyawbikä"),
            ("мияулап", "miyäwlap"),
            ("мияуларга", "miyäwlarğa"),
            ("мияулау", "miyäwlaw"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_printed_stems_across_inflections(self) -> None:
        for word, label, expected in (
            ("камзуллар", "RL", "kamzullar"), ("караватта", "RL", "karawatta"),
            ("якшәмбедән", "N", "yäkşämbedän"), ("Кораб", "N", "Korab"),
            ("корабла-рын", "N", "korabla-rın"), ("корабыз", "N", "qorabız"),
        ):
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, label), expected)

    def test_miyaw_stem_rule_does_not_rewrite_other_iya_u_words(self) -> None:
        self.assertEqual(
            convert_for_annotation_dsl("кияү", "N"),
            "kiäw",
        )
        self.assertEqual(
            convert_for_annotation_dsl("тәрбияви", "N"),
            "tärbiäwi",
        )

    def test_reviewed_yu_conversions(self) -> None:
        self.assertEqual(convert_for_annotation("революция", "RL"), "revolyutsiä")
        self.assertEqual(convert_for_annotation("революциясе", "RL"), "revolyutsiäse")
        self.assertEqual(convert_for_annotation("тию", "N"), "tiyü")

    def test_loanword_stems_with_native_lau_suffix_use_w(self) -> None:
        cases = [
            ("аннотацияләү", "annotatsiäläw"),
            ("реабилитацияләү", "reabilitatsiäläw"),
            ("регистрацияләү", "registratsiäläw"),
            ("колонизацияләү", "kolonizatsiäläw"),
        ]

        for word, expected_dsl in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation_dsl(word, "RL"), expected_dsl)

    def test_native_yu_uses_local_vowel_context(self) -> None:
        cases = [
            ("ерагаю", "yırağayu"),
            ("югыйсә", "yuğıysä"),
            ("юк", "yuq"),
            ("юк-бар", "yuq-bar"),
            ("юка", "yuqa"),
            ("юкә", "yükä"),
        ]

        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "N"), expected)
                self.assertEqual(convert_for_annotation_dsl(word, "N"), expected)

    def test_origin_dependent_hints_omit_letter_mappings_and_branch_lines(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {"id": "1", "tatar": True, "tokens": [{"text": "проект", "label": "RL"}]},
                    {"id": "2", "tatar": True, "tokens": [{"text": "вакыт", "label": "N"}]},
                    {"id": "3", "tatar": True, "tokens": [{"text": "гасыр", "label": "N"}]},
                ],
            )

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")

        html_by_word = {
            task["data"]["cyrl_word"]: task["data"]["hints_html"] for task in result.tasks
        }
        for html in html_by_word.values():
            self.assertNotIn(" -> ", html)
            self.assertIn("Gemini's origin prediction:", html)
            self.assertNotIn("Frequency for", html)
            self.assertNotIn("Native branch:", html)
            self.assertNotIn("Loanword branch:", html)
            self.assertNotIn("because of", html)

    def test_sorting_frequency_limit_and_min_frequency(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {"id": "1", "tatar": True, "tokens": [{"text": "авыл", "label": "N"}]},
                    {"id": "2", "tatar": True, "tokens": [{"text": "авыл", "label": "N"}]},
                    {"id": "3", "tatar": True, "tokens": [{"text": "вакыт", "label": "N"}]},
                ],
            )

            limited = export_labelstudio_tasks_from_db(db_path, max_items=1)
            frequent = export_labelstudio_tasks_from_db(db_path, min_frequency=2)

        self.assertEqual([task["data"]["cyrl_word"] for task in limited.tasks], ["авыл"])
        self.assertEqual([task["data"]["cyrl_word"] for task in frequent.tasks], ["авыл"])

    def test_cli_rejects_removed_single_file_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [{"text": "вакыт", "label": "N"}],
                    }
                ],
            )
            with self.assertRaises(SystemExit) as raised:
                main(
                    [
                        "annotation-export",
                        "--db",
                        str(db_path),
                        "--output",
                        str(Path(tmpdir) / "out.json"),
                    ]
                )

        self.assertEqual(raised.exception.code, 2)

    def test_split_export_groups_by_priority_project(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "орфография", "label": "RL"},
                            {"text": "музыка", "label": "RL"},
                            {"text": "сыр", "label": "RL"},
                            {"text": "объективлык", "label": "RL"},
                            {"text": "вакыт", "label": "N"},
                        ],
                    }
                ],
            )

            result = export_labelstudio_project_tasks_from_db(db_path, sort_by="word")

        self.assertNotIn("iya", result.projects)
        self.assertNotIn("rl_y", result.projects)
        self.assertNotIn("rus_sign_e", result.projects)
        self.assertIn("catchall", result.projects)
        self.assertEqual(
            {task["data"]["cyrl_word"] for task in result.projects["catchall"].tasks},
            {"вакыт", "музыка", "орфография", "объективлык"},
        )
        self.assertEqual(result.report["exported_word_count"], 4)

    def test_catchall_does_not_group_when_conditional_letter_is_only_in_suffix(self) -> None:
        analyzer = FakeMorphologyAnalyzer(
            {
                "торган": ("тор", "v"),
                "торганнар": ("тор", "v"),
                "торганнары": ("тор", "v"),
            }
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "торган", "label": "N"},
                            {"text": "торганнар", "label": "N"},
                            {"text": "торганнары", "label": "N"},
                        ],
                    }
                ],
            )

            result = export_labelstudio_project_tasks_from_db(
                db_path,
                sort_by="word",
                morphology_analyzer=analyzer,
            )

        catchall = result.projects["catchall"]
        self.assertEqual(
            catchall.exported_words,
            ["торган", "торганнар", "торганнары"],
        )
        self.assertEqual(
            catchall.tasks[0]["meta"],
            {
                "schema_version": 3,
                "project_key": "catchall",
            },
        )
        self.assertEqual(result.report["exported_word_count"], 3)
        self.assertEqual(result.report["covered_word_count"], 3)
        self.assertNotIn(
            "morphological family",
            catchall.tasks[0]["data"]["hints_html"],
        )
        self.assertEqual(len(analyzer.calls), 1)

    def test_focused_project_groups_only_safe_morphological_family_members(self) -> None:
        words = ["поезд", "поезды", "поездын", "поезде"]
        analyzer = FakeMorphologyAnalyzer(
            {word: ("поезд", "n") for word in words}
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": word, "label": "RL"} for word in words
                        ],
                    }
                ],
            )

            result = export_labelstudio_project_tasks_from_db(
                db_path,
                sort_by="word",
                morphology_analyzer=analyzer,
            )

        catchall = result.projects["catchall"]
        self.assertNotIn("e_glide", result.projects)
        self.assertEqual(catchall.exported_words, ["поездын"])
        self.assertEqual(catchall.report["covered_word_count"], len(words))
        self.assertEqual(result.report["covered_word_count"], len(words))

    def test_catchall_exports_each_maximal_prefix_branch(self) -> None:
        words = [
            "диалог",
            "диалоглар",
            "диалоглары",
            "диалогларын",
            "диалогларында",
            "диалогларындагы",
            "диалогта",
            "диалогларга",
        ]
        analyzer = FakeMorphologyAnalyzer(
            {word: ("диалог", "n") for word in words}
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": word, "label": "RL"} for word in words
                        ],
                    }
                ],
            )

            result = export_labelstudio_project_tasks_from_db(
                db_path,
                sort_by="word",
                morphology_analyzer=analyzer,
            )

        catchall = result.projects["catchall"]
        self.assertEqual(
            catchall.exported_words,
            ["диалогларындагы"],
        )
        self.assertEqual(catchall.report["covered_word_count"], len(words))
        self.assertEqual(result.report["covered_word_count"], len(words))

    def test_safe_family_member_requires_suffix_divergence_after_lemma(self) -> None:
        self.assertTrue(
            is_safe_family_member(
                "мәсьәләләрендәге",
                "мәсьәләдә",
                "мәсьәлә",
            )
        )
        self.assertFalse(
            is_safe_family_member(
                "мәсьәләләрендәге",
                "мәсьәләгә",
                "мәсьәлә",
            )
        )
        self.assertTrue(
            is_safe_family_member(
                "диалогларга",
                "диалогларда",
                "диалог",
            )
        )
        self.assertFalse(
            is_safe_family_member(
                "диалогларда",
                "диалогларга",
                "диалог",
            )
        )
        self.assertTrue(
            is_safe_family_member(
                "диалогларга",
                "диалоглары",
                "диалог",
            )
        )
        self.assertFalse(is_safe_family_member("баралар", "бала", "бар"))

    def test_conditional_family_tails_must_agree_under_both_origins(self) -> None:
        for origin in ("N", "RL"):
            with self.subTest(origin=origin):
                self.assertTrue(is_compatible_family_member(
                    "диалоглар", "диалогларга", "диалог", origin,
                ))
                # га is stable here, while ка differs as qa vs ka.
                self.assertFalse(is_compatible_family_member(
                    "диалоглар", "диалогка", "диалог", origin,
                ))
                self.assertFalse(is_compatible_family_member(
                    "срогыннан", "срогы", "срок", origin,
                ))
        self.assertFalse(is_compatible_family_member(
            "диалоглар", "диалогларга", "диалог", "U",
        ))

    def test_safe_family_member_requires_literal_review_sensitive_stem(self) -> None:
        self.assertFalse(
            is_safe_family_member("торганнары", "торган", "тор")
        )
        self.assertFalse(
            is_safe_family_member("срогыннан", "срогы", "срок")
        )
        self.assertTrue(
            is_safe_family_member("казак", "казакларны", "казак")
        )
        self.assertFalse(
            is_safe_family_member("казак", "казакларга", "казак")
        )

    def test_safe_family_member_allows_deterministic_suffix_y(self) -> None:
        representative = "проектыбызның"
        for member in ("проект", "проектының", "проектның", "проектлы"):
            with self.subTest(member=member):
                self.assertTrue(
                    is_safe_family_member(representative, member, "проект")
                )
        self.assertFalse(
            is_safe_family_member(representative, "проекттагы", "проект")
        )

    def test_family_crosses_predicted_origin_and_project_but_not_part_of_speech(self) -> None:
        analyzer = FakeMorphologyAnalyzer(
            {
                "культура": ("культура", "n"),
                "культураны": ("культура", "n"),
                "культурада": ("культура", "n"),
                "культуралар": ("культура", "adj"),
            }
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "культура", "label": "RL"},
                            {"text": "культураны", "label": "N"},
                            {"text": "культурада", "label": "U"},
                            {"text": "культуралар", "label": "RL"},
                        ],
                    }
                ],
            )

            result = export_labelstudio_project_tasks_from_db(
                db_path,
                sort_by="word",
                morphology_analyzer=analyzer,
            )

        self.assertEqual(
            set(result.projects["catchall"].exported_words),
            {"культураны", "культуралар"},
        )
        self.assertNotIn("rus_sign", result.projects)
        self.assertEqual(result.report["exported_word_count"], 2)
        self.assertEqual(result.report["covered_word_count"], 4)

    def test_split_export_uses_remaining_focused_rule_project(self) -> None:
        project = classify_project("бюрократия", "RL")

        self.assertEqual(project["key"], "catchall")
        self.assertEqual(project["dsl_rules"], [])

    def test_ordinary_russian_signs_export_to_catchall_as_plain_preferred_text(self) -> None:
        words = ["федераль", "культурага", "роль"]
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_annotation_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": f"sent_{index}",
                        "tatar": True,
                        "tokens": [{"text": word, "label": "RL"}],
                    }
                    for index, word in enumerate(words, start=1)
                ],
            )
            result = export_labelstudio_project_tasks_from_db(
                db_path,
                sort_by="word",
            )
            output_dir = root / "projects"
            paths = write_split_outputs(result, output_dir)

        self.assertEqual(set(result.projects), {"catchall"})
        catchall = result.projects["catchall"]
        suggestions = {
            task["data"]["cyrl_word"]: task["data"]["auto_zamanalif"]
            for task in catchall.tasks
        }
        self.assertEqual(
            suggestions,
            {
                "федераль": "federalʼ",
                "культурага": "kulʼturağa",
                "роль": "rolʼ",
            },
        )
        self.assertTrue(all("{{" not in value for value in suggestions.values()))
        self.assertEqual(catchall.report["dsl_rule_counts"], {})
        self.assertEqual(
            [path.name for path in paths],
            ["project_catchall_batch_001_of_001.json"],
        )
        self.assertFalse(any("rus_sign" in path.name for path in paths))

    def test_sign_plus_vowel_words_follow_ordinary_routing(self) -> None:
        cases = (
            ("объект", "catchall", []),
            ("батальон", "catchall", []),
            ("бюро", "catchall", []),
            ("октябрь", "catchall", []),
        )
        for word, expected_key, expected_rules in cases:
            with self.subTest(word=word):
                project = classify_project(word, "RL")
                self.assertEqual(project["key"], expected_key)
                self.assertEqual(project["dsl_rules"], expected_rules)
        self.assertNotIn("rus_soft_sign_o", classify_project("батальон", "RL")["key"])
        self.assertNotIn("rus_soft_sign_o", dictionary_project_keys())
        self.assertEqual(conversion_branches("ц").state, "origin_independent")

    def test_former_soft_sign_o_catchall_suggestion_is_plain(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [{"id": "sent_1", "tatar": True, "tokens": [
                    {"text": "Батальон", "label": "RL"},
                ]}],
            )
            result = export_labelstudio_project_tasks_from_db(
                db_path, morphology_analyzer=self.analyzer
            )
        task = result.projects["catchall"].tasks[0]
        self.assertEqual(task["data"]["auto_zamanalif"], "batalʼon")
        self.assertNotIn("{{", task["data"]["auto_zamanalif"])
        self.assertNotIn("\n", task["data"]["auto_zamanalif"])
        self.assertNotIn("rus_soft_sign_o", result.projects)

    def test_split_export_counts_distinct_rules_not_repeated_occurrences(self) -> None:
        project = classify_project("социаль-икътисадый", "RL")

        self.assertEqual(project["key"], "catchall")
        self.assertEqual(project["dsl_rules"], [])

    def test_c_conversion_uses_reviewed_stems_and_preserves_case(self) -> None:
        cases = [
            ("цирк", "sirk"),
            ("церкалар", "serkalar"),
            ("червецлар", "çerveslar"),
            ("церкви", "tserkvi"),
            ("писец", "pises"),
            ("башкирицларны", "başkirislarnı"),
            ("экспанциянең", "ekspansiäneñ"),
            ("прецлары", "presları"),
            ("комсоколецларының", "komsokoleslarınıñ"),
            ("Фриц", "Frits"),
            ("циркуль", "sirkulʼ"),
            ("циркуляция", "sirkulyatsiä"),
            ("централизм", "sentralizm"),
            ("центральная", "tsentralʼnaya"),
            ("кон-центрация", "kon-sentratsiä"),
            ("Фран-ция", "Fran-siä"),
            ("функ-циясен", "funk-siäsen"),
            ("пози-циядә", "pozi-tsiädä"),
            ("партконференция", "partkonferensiä"),
            ("реставрацияләүгә", "restavratsiäläwgä"),
            ("эвакуацияләүдә", "evakuatsiäläwdä"),
            ("аккредитацияләве", "akkreditatsiäläwe"),
            ("энциклодепик", "ensiklodepik"),
            ("царизм", "sarizm"),
            ("цифровой", "tsifrovoy"),
            ("цифрлы", "sifrlı"),
            ("гидроэлектростанциясе", "gidroelektrostansiäse"),
            ("станциянец", "stansiänets"),
            ("франциянең", "fransiäneñ"),
            ("Кызылармеец", "Qızılarmeyes"),
            ("эшче-кызылармеецларның", "eşçe-qızılarmeyeslarnıñ"),
            ("акгвардеецларның", "aqgvardeyeslarnıñ"),
            ("акгвардейц-эсерларның", "aqgvardeys-eserlarnıñ"),
            ("швейцариядә", "şveysariädä"),
            ("швейцарга", "şveysarğa"),
            ("швецарияның", "şvesariänıñ"),
            ("принциплары", "prinsipları"),
            ("принципал", "prinsipal"),
            ("концерт", "konsert"),
            ("концертка", "konsertqa"),
            ("концерннарны", "konsernarnı"),
            ("концедент", "konsedent"),
            ("Нефтеконсорциум", "Neftekonsorsium"),
            ("писцовый", "pissovıy"),
            ("герцогның", "gersognıñ"),
            ("концессия", "konsessiä"),
            ("концентрация", "konsentratsiä"),
            ("дистанцион", "distansion"),
            ("циклы", "siklı"),
            ("энциклопедиясе", "ensiklopediäse"),
            ("энциклопе-", "ensiklope-"),
            ("цитаталар", "sitatalar"),
            ("цистерна", "sisterna"),
            ("цензор", "senzor"),
            ("цензура", "senzura"),
            ("цоколь", "sokolʼ"),
            ("цехка", "sexqa"),
            ("цемент", "sement"),
            ("центнерга", "sentnerğa"),
            ("цивилизация", "sivilizatsiä"),
            ("Царицын", "Tsaritsın"),
            ("Царицынга", "Tsaritsınğa"),
            ("Циммервальд", "Tsimmervalʼd"),
            ("Цеткин", "Tsetkin"),
            ("Цюрих", "Tsyurix"),
            ("Цвейг", "Tsveyg"),
            ("Цельсий", "Tselʼsiy"),
            ("Цейлон", "Tseylon"),
            ("Цельсус", "Tselʼsus"),
            ("Цезарь", "Tsezarʼ"),
            ("Цезарьларның", "Tsezarʼlarnıñ"),
            ("Цицерон", "Tsitseron"),
            ("Цивильск", "Tsivilʼsk"),
            ("Цивильдә", "Tsivilʼdä"),
            ("Царевококшайск", "Tsarevokokşaysk"),
            ("Царьградны", "Tsarʼgradnı"),
            ("Цна", "Tsna"),
            ("Цекцин", "Tsektsin"),
            ("Церетели", "Tsereteli"),
            ("Церетелиләргә", "Tseretelilärgä"),
            ("Циолковский", "Tsiolkovskiy"),
            ("Цулукидзеның", "Tsulukidzenıñ"),
            ("ЦВЕТАЕВ", "TSVETAYEV"),
            ("позиция", "pozitsiä"),
            ("редакция", "redaksiä"),
            ("конференция", "konferensiä"),
            ("француз", "fransuz"),
            ("принцибы", "prinsibı"),
            ("интеллигенция", "intelligensiä"),
            ("тенденция", "tendensiä"),
            ("конвенция", "konvensiä"),
            ("концепция", "konsepsiä"),
            ("концептуаль", "konseptualʼ"),
            ("дифференциация", "differensiatsiä"),
            ("корреспонденция", "korrespondensiä"),
            ("коррупция", "korrupsiä"),
            ("коорупциягә", "koorupsiägä"),
            ("транскрипция", "transkripsiä"),
            ("рецепциясе", "retsepsiäse"),
            ("коммерция", "kommersiä"),
            ("пропорция", "proporsiä"),
            ("инерция", "inersiä"),
            ("про-порциональлекне", "pro-porsionalʼlekne"),
            ("дисциплина", "dissiplina"),
            ("дисциплинарный", "dissiplinarnıy"),
            ("дисципли-насыннан", "dissipli-nasınnan"),
            ("самодисциплина", "samodissiplina"),
            ("сценарий", "senariy"),
            ("киносценарийлар", "kinosenariylar"),
            ("сценография", "senografiä"),
            ("сцеплар", "sseplar"),
            ("Таткультресурсцентр", "Tatkulʼtresurssentr"),
            ("люминесцентлы", "lyuminessentlı"),
            ("мизансценасында", "mizanssenasında"),
            ("абсциссасы", "abssissası"),
            ("осциллограф", "ossillograf"),
            ("немецләрне", "nemeslärne"),
            ("принцы", "prinsı"),
            ("принцессалар", "prinsessalar"),
            ("сланецлар", "slaneslar"),
            ("броненосецында", "bronenosesında"),
            ("авионосецын", "avionosesın"),
            ("эсминецларын", "esminesların"),
            ("миноносецлар", "minonoseslar"),
            ("концлагерьларда", "konslagerʼlarda"),
            ("кальций", "kalʼsiy"),
            ("энцефалитын", "ensefalitın"),
            ("Герц", "Gers"),
            ("Герцның", "Gersnıñ"),
            ("Герцлар", "Gerslar"),
            ("мегагерц", "megagers"),
            ("плацдарм", "plasdarm"),
            ("плацдармыннан", "plasdarmınnan"),
            ("полицмейстер", "polismeyster"),
            ("полицмейстеры", "polismeysterı"),
            ("полицмейстерына", "polismeysterına"),
            ("лоцман", "losman"),
            ("лоцманнар", "losmannar"),
            ("боцман", "bosman"),
            ("боцманның", "bosmannıñ"),
            ("цунамилар", "sunamilar"),
            ("ценниклар", "senniklar"),
            ("канцтоварлар", "kanstovarlar"),
            ("блиц-нтервью", "blits-ntervyu"),
            ("цефазолин", "sefazolin"),
            ("ципрофлоксацин", "siprofloksatsin"),
            ("пинцетлар", "pinsetlar"),
            ("гемосорбцияләү", "gemosorbsiäläw"),
            ("марганец", "marganes"),
            ("немец-фашист", "nemes-faşist"),
            ("абзацын", "abzasın"),
            ("комсомолецлар", "komsomoleslar"),
            ("полководецы", "polkovodesı"),
            ("молотобоец", "molotoboyes"),
            ("половец", "poloves"),
            ("рабочеделецлар", "raboçedeleslar"),
            ("делецлар", "deleslar"),
            ("туземецны", "tuzemesnı"),
            ("перерожденецларга", "pererojdeneslarğa"),
            ("Республиканецлар", "Respublikaneslar"),
            ("черногорецларның", "çernogoreslarnıñ"),
            ("бельгиецлар", "belʼgieslar"),
            ("голландецлар", "gollandeslar"),
            ("крылец", "krıles"),
            ("доброволецлар", "dobrovoleslar"),
            ("продукция", "produksiä"),
            ("реакция", "reaksiä"),
            ("инструкция", "instruksiä"),
            ("секция", "seksiä"),
            ("конструкция", "konstruksiä"),
            ("реконструкция", "rekonstruksiä"),
            ("аукцион", "auksion"),
            ("процент", "protsent"),
            ("функция", "funksiä"),
            ("күпфункцияле", "küpfunksiäle"),
            ("акция", "aksiä"),
            ("акционер", "aksioner"),
            ("акциз", "aksiz"),
            ("автоинспекция", "avtoinspeksiä"),
            ("лекция", "leksiä"),
            ("фракция", "fraksiä"),
            ("санкцияләр", "sanksiälär"),
            ("коллекция", "kolleksiä"),
            ("дезинфекция", "dezinfeksiä"),
            ("дирекция", "direksiä"),
            ("вакцина", "vaksina"),
            ("проекция", "proeksiä"),
            ("юрисдикция", "yurisdiksiä"),
            ("про-дукция", "pro-duksiä"),
            ("ммчредакциясенең", "mmçredaksiäseneñ"),
            ("пицца", "pitsa"),
        ]
        for word, expected in cases:
            with self.subTest(word=word):
                self.assertEqual(convert_for_annotation(word, "RL"), expected)
        for origin in ("N", "RL", "U"):
            with self.subTest(origin=origin):
                self.assertEqual(convert_for_annotation("цирк", origin), "sirk")
        self.assertEqual(convert_for_annotation("ЦИРК", "RL"), "SIRK")
        self.assertEqual(convert_for_annotation("Цирк", "RL"), "Sirk")

    def test_cli_writes_split_labelstudio_json_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "орфография", "label": "RL"},
                            {"text": "вакыт", "label": "N"},
                        ],
                    }
                ],
            )
            output_dir = Path(tmpdir) / "split"
            output_dir.mkdir()
            stale_batch = output_dir / "project_iya_batch_001_of_999.json"
            stale_batch.write_text("[]\n", encoding="utf-8")
            legacy_export = output_dir / "project_iya.json"
            legacy_export.write_text("[]\n", encoding="utf-8")
            unrelated = output_dir / "notes.txt"
            unrelated.write_text("keep me\n", encoding="utf-8")

            output = StringIO()
            with redirect_stdout(output):
                exit_code = main(
                    [
                        "annotation-export",
                        "--db",
                        str(db_path),
                        "--output-dir",
                        str(output_dir),
                        "--sort-by",
                        "word",
                    ]
                )

            catchall = json.loads(
                (output_dir / "project_catchall_batch_001_of_001.json").read_text(
                    encoding="utf-8"
                )
            )
            catchall_instructions = (
                output_dir / "project_catchall_instructions.html"
            ).read_text(encoding="utf-8")
            report_files_exist = any(
                (
                    (output_dir / "project_iya.report.json").exists(),
                    (output_dir / "project_catchall.report.json").exists(),
                    (output_dir / "summary_report.json").exists(),
                )
            )
            stale_exists = stale_batch.exists()
            legacy_exists = legacy_export.exists()
            unrelated_text = unrelated.read_text(encoding="utf-8")
            inactive_instructions_exist = (
                output_dir / "project_ts_instructions.html"
            ).exists()
            iya_instructions_exist = (
                output_dir / "project_iya_instructions.html"
            ).exists()

        self.assertEqual(exit_code, 0)
        self.assertEqual(len(catchall), 2)
        by_word = {task["data"]["cyrl_word"]: task for task in catchall}
        self.assertEqual(set(by_word), {"вакыт", "орфография"})
        self.assertEqual(by_word["орфография"]["data"]["auto_zamanalif"], "orfografiä")
        for task in catchall:
            self.assertEqual(
                task["meta"],
                {
                    "schema_version": 3,
                    "project_key": "catchall",
                },
            )
        self.assertFalse(report_files_exist)
        self.assertFalse(stale_exists)
        self.assertFalse(legacy_exists)
        self.assertEqual(unrelated_text, "keep me\n")
        self.assertIn("вакыт → waqıt", catchall_instructions)
        self.assertFalse(inactive_instructions_exist)
        self.assertFalse(iya_instructions_exist)
        self.assertIn("annotation export complete", output.getvalue())

    def test_export_validation_rejects_extraneous_data_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "вакыт", "label": "N"},
                            {"text": "поезд", "label": "RL"},
                        ],
                    }
                ],
            )
            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")
            result.tasks[1]["data"]["id"] = "obsolete-custom-id"

            with self.assertRaisesRegex(AnnotationExportError, "display fields"):
                validate_export_result(result)

    def test_export_validation_allows_empty_u_suggestion_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "торак", "label": "U"},
                            {"text": "вакыт", "label": "N"},
                        ],
                    }
                ],
            )
            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")
            validate_export_result(result)
            known = next(
                task
                for task in result.tasks
                if task["data"]["gemini_origin"] == "N"
            )
            known["data"]["auto_zamanalif"] = ""

            with self.assertRaisesRegex(
                AnnotationExportError,
                "empty suggestion for origin N",
            ):
                validate_export_result(result)

    def test_split_validation_rejects_dsl_in_catchall(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [{"text": "вакыт", "label": "N"}],
                    }
                ],
            )
            result = export_labelstudio_project_tasks_from_db(db_path)
            result.projects["catchall"].tasks[0]["data"]["auto_zamanalif"] = (
                "waqı{{UNKNOWN|one=a|two=b}}t"
            )

            with self.assertRaisesRegex(
                AnnotationExportError,
                "invalid visible Zamanalif suggestion",
            ):
                validate_split_export_result(result)

    def test_removed_export_tracking_flags_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [{"text": "вакыт", "label": "N"}],
                    }
                ],
            )
            output_dir = Path(tmpdir) / "split"
            base_args = [
                "annotation-export",
                "--db",
                str(db_path),
                "--output-dir",
                str(output_dir),
            ]
            for removed_args in (
                ["--track-exported"],
                ["--state-db", str(db_path)],
            ):
                with self.subTest(removed_args=removed_args):
                    with self.assertRaisesRegex(SystemExit, "2"):
                        main([*base_args, *removed_args])

    def test_split_export_is_deterministic_when_state_is_unchanged(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "орфография", "label": "RL"},
                            {"text": "вакыт", "label": "N"},
                        ],
                    }
                ],
            )
            output_dir = Path(tmpdir) / "split"
            first_exit = main(
                [
                    "annotation-export",
                    "--db",
                    str(db_path),
                    "--output-dir",
                    str(output_dir),
                ]
            )
            first_files = {
                path.name: path.read_bytes()
                for path in output_dir.iterdir()
                if path.is_file()
            }
            second_exit = main(
                [
                    "annotation-export",
                    "--db",
                    str(db_path),
                    "--output-dir",
                    str(output_dir),
                ]
            )
            second_files = {
                path.name: path.read_bytes()
                for path in output_dir.iterdir()
                if path.is_file()
            }

        self.assertEqual(first_exit, 0)
        self.assertEqual(second_exit, 0)
        self.assertEqual(first_files, second_files)

    def test_split_cli_batches_large_projects_at_500_tasks(self) -> None:
        letters = "бдмнрст"
        words = [
            "вакыт"
            + letters[(index // 343) % 7]
            + letters[(index // 49) % 7]
            + letters[(index // 7) % 7]
            + letters[index % 7]
            for index in range(1001)
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [{"text": word, "label": "N"} for word in words],
                    }
                ],
            )
            output_dir = Path(tmpdir) / "split"

            exit_code = main(
                [
                    "annotation-export",
                    "--db",
                    str(db_path),
                    "--output-dir",
                    str(output_dir),
                    "--sort-by",
                    "word",
                ]
            )

            first_path = output_dir / "project_catchall_batch_001_of_003.json"
            second_path = output_dir / "project_catchall_batch_002_of_003.json"
            third_path = output_dir / "project_catchall_batch_003_of_003.json"
            first = json.loads(first_path.read_text(encoding="utf-8"))
            second = json.loads(second_path.read_text(encoding="utf-8"))
            third = json.loads(third_path.read_text(encoding="utf-8"))

        self.assertEqual(exit_code, 0)
        self.assertEqual(len(first), 500)
        self.assertEqual(len(second), 500)
        self.assertEqual(len(third), 1)
        self.assertEqual(
            set(first[0]["meta"]),
            {"schema_version", "project_key"},
        )
        self.assertEqual(first[0]["meta"]["schema_version"], 3)
        self.assertEqual(first[0]["meta"]["project_key"], "catchall")
        self.assertEqual(third[0]["meta"]["schema_version"], 3)
        self.assertEqual(third[0]["meta"]["project_key"], "catchall")
        self.assertNotIn("batch_id", first[0]["data"])
        self.assertNotIn("batch_index", first[0]["data"])
        self.assertNotIn("batch_total", first[0]["data"])

    def test_split_writer_accepts_custom_batch_size(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "вакыт", "label": "N"},
                            {"text": "вакытта", "label": "N"},
                        ],
                    }
                ],
            )
            output_dir = Path(tmpdir) / "split"
            result = export_labelstudio_project_tasks_from_db(db_path)

            paths = write_split_outputs(result, output_dir, batch_size=2)

            batch_paths = [path for path in paths if "_batch_" in path.name]
            self.assertEqual(len(batch_paths), 1)
            self.assertTrue(batch_paths[0].name.endswith("_001_of_001.json"))

    def test_repeated_dictionary_export_does_not_persist_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "орфография", "label": "RL"},
                            {"text": "вакыт", "label": "N"},
                        ],
                    }
                ],
            )
            first = export_labelstudio_project_tasks_from_db(db_path)
            second = export_labelstudio_project_tasks_from_db(db_path)

        self.assertEqual(first.exported_words, second.exported_words)
        self.assertEqual(first.projects, second.projects)

    def test_labelstudio_round_trip_removes_reviewed_word_from_export(self) -> None:
        from tatar_preannotator.labelstudio_import import import_labelstudio_annotations

        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            db_path = _write_annotation_db(
                root / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [{"text": "вакыт", "label": "N"}],
                    }
                ],
            )
            first = export_labelstudio_tasks_from_db(db_path)
            task = first.tasks[0]
            labelstudio_task = {
                **task,
                "meta": {
                    "schema_version": 3,
                    "project_key": "catchall",
                },
                "annotations": [
                    {
                        "was_cancelled": False,
                        "result": [
                            {
                                "from_name": "corrected_zamanalif",
                                "type": "textarea",
                                "value": {"text": ["waqıt"]},
                            },
                        ],
                    }
                ],
            }
            annotation_path = root / "completed.json"
            annotation_path.write_text(
                json.dumps({"tasks": [labelstudio_task]}, ensure_ascii=False),
                encoding="utf-8",
            )

            summary = import_labelstudio_annotations(db_path, annotation_path)
            second = export_labelstudio_tasks_from_db(db_path)

        self.assertEqual(summary.imported_items, 1)
        self.assertEqual(second.exported_words, [])

    def test_exports_from_sqlite_annotation_database(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "вакыт", "label": "N"},
                            {"text": "турында", "label": "N"},
                        ],
                    }
                ],
            )

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")

        self.assertEqual(
            [task["data"]["cyrl_word"] for task in result.tasks],
            ["вакыт"],
        )

    def test_schema_cleanup_drops_legacy_export_tracking_tables(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = _write_annotation_db(
                Path(tmpdir) / "zamanalif.sqlite",
                [
                    {
                        "id": "sent_1",
                        "tatar": True,
                        "tokens": [
                            {"text": "вакыт", "label": "N"},
                            {"text": "авыл", "label": "N"},
                        ],
                    }
                ],
            )
            with closing(sqlite3.connect(db_path)) as conn, conn:
                conn.executescript(
                    """
                    create table exported_words (
                        normalized_word text primary key,
                        exported_at text not null
                    );
                    insert into exported_words values ('вакыт', 'now');
                    create table exported_contextual_occurrences (
                        sample_id text not null,
                        token_index integer not null,
                        exported_at text not null,
                        primary key(sample_id, token_index)
                    );
                    insert into exported_contextual_occurrences values ('sent_1', 0, 'now');
                    """
                )

            result = export_labelstudio_tasks_from_db(db_path, sort_by="word")
            export_contextual_tasks_from_db(db_path)
            with closing(sqlite3.connect(db_path)) as conn, conn:
                old_tables = {
                    row[0]
                    for row in conn.execute(
                        """
                        select name
                        from sqlite_master
                        where type = 'table'
                          and name in (
                              'exported_words',
                              'exported_contextual_occurrences'
                          )
                        """
                    )
                }

        self.assertEqual(
            [task["data"]["cyrl_word"] for task in result.tasks],
            ["авыл", "вакыт"],
        )
        self.assertEqual(old_tables, set())


def _write_annotation_db(path: Path, rows: list[dict]) -> Path:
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
        for row in rows:
            sample_id = row["id"]
            conn.execute(
                "insert into samples(id, source_id, text) values (?, ?, ?)",
                (sample_id, "src", row.get("text", "")),
            )
            conn.execute(
                """
                insert into preannotation_state(
                    sample_id, status, tatar, tokens_json, updated_at
                ) values (?, ?, ?, ?, ?)
                """,
                (
                    sample_id,
                    row.get("status", "annotated"),
                    1 if row.get("tatar") else 0,
                    json.dumps(row.get("tokens", []), ensure_ascii=False),
                    "2026-01-01T00:00:00+00:00",
                ),
            )
    return path


if __name__ == "__main__":
    unittest.main()
