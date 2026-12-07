from __future__ import annotations

from contextlib import closing, redirect_stdout
from collections import Counter
from io import StringIO
import json
from pathlib import Path
import random
import sqlite3
import tempfile
import unittest
from unittest.mock import Mock, patch

from tatar_preannotator.contextual_review import ensure_contextual_review_schema
from zamanalif_selector.cli import (
    _candidate_keep_reason,
    _diagnostic_summary,
    _document_windows,
    _prepare_source_rows,
    _write_selected_sqlite,
    main,
)


class CliTests(unittest.TestCase):
    def test_force_keeps_reviewed_ids_attached_to_the_same_source_and_text(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "selection.sqlite"
            original = {"id": "source", "sentence": "Мин."}
            other = {"id": "other", "sentence": "Шат!"}
            _write_selected_sqlite(path, [original, other], force=False)
            with closing(sqlite3.connect(path)) as conn, conn:
                ensure_contextual_review_schema(conn)
                conn.execute("insert into contextual_reviews values ('sent_000001', 0, 'мин', 'min', 'N', 'now')")
                conn.execute("update preannotation_state set status='annotated' where sample_id='sent_000001'")
            for rows in ([other, original], [{**original, "id": None}], [{**original, "sentence": "Мин!"}], []):
                with self.subTest(rows=rows), self.assertRaisesRegex(SystemExit, "sent_000001.*contextual reviews"):
                    _write_selected_sqlite(path, rows, force=True)
            with closing(sqlite3.connect(path)) as conn:
                self.assertEqual(conn.execute("select count(*) from samples").fetchone()[0], 2)
                self.assertEqual(conn.execute(
                    "select status from preannotation_state where sample_id='sent_000001'"
                ).fetchone()[0], "annotated")
            _write_selected_sqlite(path, [original], force=True)
            with closing(sqlite3.connect(path)) as conn:
                self.assertEqual(conn.execute(
                    "select s.text, r.zamanalif_dsl from contextual_reviews r join samples s on s.id=r.sample_id"
                ).fetchall(), [("Мин.", "min")])

    def test_select_report_uses_scored_rows_and_actual_settings(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            candidates = root / "candidates.jsonl"
            candidates.write_text(json.dumps({
                "id": "doc", "sentence": "Юл гадел дәүләт күрә һәм шәһәргә бара.",
            }) + "\n", encoding="utf-8")
            output = root / "selection.sqlite"
            report = root / "report.json"
            args = ["select", "--candidates", str(candidates), "--output", str(output),
                    "--target-size", "1", "--seed", "7", "--min-word-frequency", "1",
                    "--source-penalty", "0.5", "--min-tatar-specific-letters", "3", "--quiet"]
            with redirect_stdout(StringIO()):
                self.assertEqual(main([*args, "--report", str(report)]), 0)
            data = json.loads(report.read_bytes())
            self.assertEqual(data["selected_sentence_count"], 1)
            self.assertEqual(data["seed"], 7)
            self.assertEqual(data["selection_strategy"], "adaptive_coverage")
            self.assertEqual(data["config"]["source_penalty"], 0.5)
            self.assertEqual(data["tatar_specific_letter_filter"]["min_count"], 3)
            self.assertTrue(data["top_features"])
            for collision in (output, candidates, Path(str(output) + "-wal")):
                with self.assertRaisesRegex(SystemExit, "distinct"):
                    main([*args, "--report", str(collision), "--force"])
            report.write_bytes(b"previous report")
            with self.assertRaisesRegex(SystemExit, "already has selected samples"):
                main([*args, "--report", str(report)])
            self.assertEqual(report.read_bytes(), b"previous report")

    def test_force_failure_preserves_samples_and_annotation_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "selection.sqlite"
            _write_selected_sqlite(path, [{"sentence": "original"}], force=False)
            with closing(sqlite3.connect(path)) as conn, conn:
                conn.execute("update preannotation_state set status='annotated', tokens_json='[]'")
                conn.execute("create table retained (sample_id text references samples(id))")
                conn.execute("insert into retained values ('sent_000001')")
            with self.assertRaisesRegex(SystemExit, "no sentence/text"):
                _write_selected_sqlite(path, [{}], force=True)
            # The protected sample makes the second DROP fail after the first succeeds.
            with self.assertRaises(sqlite3.IntegrityError):
                _write_selected_sqlite(path, [{"sentence": "replacement"}], force=True)
            with closing(sqlite3.connect(path)) as conn:
                self.assertEqual(conn.execute("select text from samples").fetchall(), [("original",)])
                self.assertEqual(conn.execute(
                    "select sample_id, status, tokens_json from preannotation_state"
                ).fetchall(), [("sent_000001", "annotated", "[]")])

    def test_prepare_help_includes_quiet(self) -> None:
        output = StringIO()
        with self.assertRaises(SystemExit), redirect_stdout(output):
            main(["prepare", "--help"])

        self.assertIn("--quiet", output.getvalue())
        self.assertIn("--max-candidates", output.getvalue())
        self.assertIn("--window-chars", output.getvalue())
        self.assertIn("--exhaustive", output.getvalue())
        self.assertIn("--min-tatar-specific-letters", output.getvalue())
        self.assertNotIn("--min-tatar-score", output.getvalue())

    def test_prepare_publishes_only_after_input_finishes(self) -> None:
        def documents():
            yield {"id": "first", "text": "Ел башында шәһәрдә вакыт бар."}
            raise RuntimeError("interrupted input")

        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "candidates.jsonl"
            path.write_bytes(b"previous output")
            args = ["prepare", "--output", str(path), "--quiet"]
            dataset = Mock()
            with patch.dict("sys.modules", {"datasets": dataset}), redirect_stdout(StringIO()):
                dataset.load_dataset.return_value = documents()
                with self.assertRaisesRegex(RuntimeError, "interrupted input"):
                    main(args)
                self.assertEqual(path.read_bytes(), b"previous output")
                self.assertEqual(list(path.parent.iterdir()), [path])

                # The writer must encounter the first row before the next input is read.
                def invalid_source():
                    yield {"id": object(), "text": "Ел башында шәһәрдә вакыт бар."}
                    self.fail("read past a row that could not be written")

                dataset.load_dataset.return_value = invalid_source()
                with self.assertRaisesRegex(TypeError, "JSON serializable"):
                    main(args)
                self.assertEqual(path.read_bytes(), b"previous output")

                # Reaching the cap publishes the first document without reading the next.
                dataset.load_dataset.return_value = documents()
                self.assertEqual(main([*args, "--max-candidates", "1"]), 0)
                self.assertEqual(json.loads(path.read_bytes())["id"], "first")

    def test_select_help_includes_quiet(self) -> None:
        output = StringIO()
        with self.assertRaises(SystemExit), redirect_stdout(output):
            main(["select", "--help"])

        self.assertIn("--quiet", output.getvalue())
        self.assertIn("--shortlist-size", output.getvalue())
        self.assertIn("--source-penalty", output.getvalue())
        self.assertIn("--force", output.getvalue())
        self.assertIn("--min-tatar-specific-letters", output.getvalue())
        self.assertNotIn("--audit-sample", output.getvalue())
        self.assertNotIn("--min-tatar-score", output.getvalue())
        self.assertNotIn("--allow-russian-ratio", output.getvalue())

    def test_report_help_includes_quiet(self) -> None:
        output = StringIO()
        with self.assertRaises(SystemExit), redirect_stdout(output):
            main(["report", "--help"])

        self.assertIn("--quiet", output.getvalue())

    def test_candidate_keep_reason_prioritizes_valuable_sentences(self) -> None:
        rng = random.Random(13)

        self.assertEqual(
            _candidate_keep_reason(
                "Ел башында вакыт бар.",
                exhaustive=False,
                general_keep_probability=0.0,
                rng=rng,
            ),
            "conditional",
        )
        self.assertEqual(
            _candidate_keep_reason(
                "Заһир тәмам.",
                exhaustive=False,
                general_keep_probability=0.0,
                rng=rng,
            ),
            "mixed_harmony",
        )
        self.assertIsNone(
            _candidate_keep_reason(
                "Әни һаман җырлый.",
                exhaustive=False,
                general_keep_probability=0.0,
                rng=rng,
            )
        )
        self.assertEqual(
            _candidate_keep_reason(
                "Әни һаман җырлый.",
                exhaustive=True,
                general_keep_probability=0.0,
                rng=rng,
            ),
            "exhaustive",
        )

    def test_diagnostic_summary_uses_compact_labels(self) -> None:
        summary = _diagnostic_summary(
            12,
            Counter({
                "prefilter:kept:conditional": 5,
                "prefilter:kept:mixed_harmony": 3,
                "prefilter:kept:general_sample": 2,
                "prefilter:skipped_general": 100,
                "prefilter:skipped_doc_cap": 7,
            }),
        )

        self.assertIn("cand=12", summary)
        self.assertIn("cond=5", summary)
        self.assertIn("mix=3", summary)
        self.assertNotIn("prefilter:", summary)

    def test_document_windows_cover_bounded_large_text(self) -> None:
        text = "а" * 10_000
        windows = _document_windows(
            text,
            exhaustive=False,
            max_doc_chars=2_000,
            window_chars=500,
            windows_per_doc=4,
        )

        self.assertEqual(len(windows), 4)
        self.assertEqual(windows[0][1], 0)
        self.assertEqual(windows[-1][1], 9_500)
        self.assertTrue(all(len(window_text) <= 500 for _, _, window_text in windows))

    def test_document_windows_respect_partial_budgets_and_offsets(self) -> None:
        text = "абвгд" * 437
        for budget, widths in [(1_100, [500, 500, 100]), (150, [150]), (0, [])]:
            with self.subTest(budget=budget):
                windows = _document_windows(
                    text, exhaustive=False, max_doc_chars=budget, window_chars=500, windows_per_doc=4,
                )
                self.assertEqual([len(part) for _, _, part in windows], widths)
                for index, start, part in windows:
                    self.assertEqual(part, text[start:start + widths[index]])
                if windows:
                    self.assertEqual(windows[0][1], 0)
                if len(windows) > 1:
                    self.assertEqual(windows[-1][1] + widths[-1], len(text))
        self.assertEqual(_document_windows(
            text, exhaustive=True, max_doc_chars=150, window_chars=500, windows_per_doc=4,
        ), [(0, 0, text)])

    def test_document_windows_use_full_short_text(self) -> None:
        text = "Ел башында вакыт бар."
        windows = _document_windows(
            text,
            exhaustive=False,
            max_doc_chars=2_000,
            window_chars=500,
            windows_per_doc=4,
        )

        self.assertEqual(windows, [(0, 0, text)])

    def test_prepare_source_rows_caps_prioritizes_offsets_and_deduplicates(self) -> None:
        text = (
            "Әни һаман җырлый. "
            "Ел башында шәһәрдә вакыт бар. "
            "Заһир тәмам. "
            "Ел башында шәһәрдә вакыт бар. "
            "Юл турында хәбәрләр бар."
        )
        diagnostics = Counter()
        rows = _prepare_source_rows(
            {"id": "doc1", "publish_year": 2020, "genre": "news"},
            text,
            exhaustive=False,
            min_chars=1,
            max_chars=200,
            max_doc_chars=10_000,
            window_chars=1_000,
            windows_per_doc=1,
            max_candidates_per_doc=2,
            max_candidates_for_doc=None,
            general_keep_probability=1.0,
            min_tatar_specific_letters=2,
            rng=random.Random(13),
            seen_sentences=set(),
            diagnostics=diagnostics,
        )

        self.assertEqual(len(rows), 2)
        self.assertEqual([row["reason"] for row in rows], ["conditional", "conditional"])
        self.assertEqual([row["index"] for row in rows], [0, 0])
        self.assertNotIn("genre", rows[0])
        self.assertNotIn("publish_year", rows[0])
        self.assertNotIn("prepare_keep_reason", rows[0])
        self.assertNotIn("prepare_window_index", rows[0])
        self.assertIn("tatar_specific_letter_count", rows[0])
        self.assertIn("tatar_specific_letters", rows[0])
        self.assertNotIn("tatar_score", rows[0])
        self.assertNotIn("russian_score", rows[0])
        self.assertNotIn("language_reason", rows[0])
        self.assertEqual(rows[0]["source_start_char"], text.index("Ел"))
        self.assertGreater(diagnostics["prefilter:skipped_doc_duplicate"], 0)
        self.assertGreater(diagnostics["prefilter:skipped_doc_cap"], 0)

    def test_prepare_source_rows_skips_sentences_without_two_tatar_specific_letters(self) -> None:
        diagnostics = Counter()
        rows = _prepare_source_rows(
            {"id": "doc1"},
            "В случае обнаружения технической ошибки заявитель представляет документы. Әни шәһәргә бара.",
            exhaustive=False,
            min_chars=1,
            max_chars=200,
            max_doc_chars=10_000,
            window_chars=1_000,
            windows_per_doc=1,
            max_candidates_per_doc=10,
            max_candidates_for_doc=None,
            general_keep_probability=1.0,
            min_tatar_specific_letters=2,
            rng=random.Random(13),
            seen_sentences=set(),
            diagnostics=diagnostics,
        )

        self.assertEqual(len(rows), 1)
        self.assertIn("Әни", rows[0]["sentence"])
        self.assertGreater(diagnostics["prefilter:skipped_language"], 0)

    def test_prepare_source_rows_skips_quality_artifacts(self) -> None:
        diagnostics = Counter()
        rows = _prepare_source_rows(
            {"id": "doc1"},
            (
                "## ВЕРХОВНЫЙ БАШ КОМАНДУЮЩИЙ ПРИКАЗЫ ### гаскәрләренә шәһәргә. "
                "Әни шәһәргә бара һәм яңа сүзләр өйрәнә."
            ),
            exhaustive=False,
            min_chars=1,
            max_chars=200,
            max_doc_chars=10_000,
            window_chars=1_000,
            windows_per_doc=1,
            max_candidates_per_doc=10,
            max_candidates_for_doc=None,
            general_keep_probability=1.0,
            min_tatar_specific_letters=2,
            rng=random.Random(13),
            seen_sentences=set(),
            diagnostics=diagnostics,
        )

        self.assertEqual(len(rows), 1)
        self.assertIn("Әни", rows[0]["sentence"])
        self.assertGreater(diagnostics["prefilter:skipped_quality"], 0)

    def test_write_selected_sqlite_keeps_minimal_samples_and_state(self) -> None:
        rows = [
            {"id": "doc-a", "sentence": "Казан университетында яңа проект башланды."},
            {"id": "doc-b", "sentence": "Әни шәһәргә бара."},
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            path = f"{tmpdir}/zamanalif.sqlite"

            _write_selected_sqlite(path, rows, force=False)

            with closing(sqlite3.connect(path)) as conn, conn:
                sample_columns = [
                    row[1] for row in conn.execute("PRAGMA table_info(samples)").fetchall()
                ]
                state_columns = [
                    row[1]
                    for row in conn.execute("PRAGMA table_info(preannotation_state)").fetchall()
                ]
                samples = conn.execute(
                    "SELECT id, source_id, text FROM samples ORDER BY id"
                ).fetchall()
                states = conn.execute(
                    "SELECT sample_id, status FROM preannotation_state ORDER BY sample_id"
                ).fetchall()

            self.assertEqual(sample_columns, ["id", "source_id", "text"])
            self.assertIn("tokens_json", state_columns)
            self.assertEqual(
                samples,
                [
                    ("sent_000001", "doc-a", "Казан университетында яңа проект башланды."),
                    ("sent_000002", "doc-b", "Әни шәһәргә бара."),
                ],
            )
            self.assertEqual(
                states,
                [("sent_000001", "pending"), ("sent_000002", "pending")],
            )

            with self.assertRaises(SystemExit):
                _write_selected_sqlite(path, rows, force=False)

    def test_write_selected_sqlite_force_preserves_reference_tables(self) -> None:
        rows = [{"id": "doc-a", "sentence": "Әни шәһәргә бара."}]
        with tempfile.TemporaryDirectory() as tmpdir:
            path = f"{tmpdir}/zamanalif.sqlite"
            with closing(sqlite3.connect(path)) as conn, conn:
                conn.execute(
                    """
                    CREATE TABLE antat_listing_entries (
                        source_id INTEGER,
                        page INTEGER,
                        position INTEGER,
                        entry_id TEXT,
                        headword TEXT,
                        entry_url TEXT
                    )
                    """
                )
                conn.execute(
                    """
                    INSERT INTO antat_listing_entries (
                        source_id, page, position, entry_id, headword, entry_url
                    ) VALUES (29, 1, 1, '278928', 'ABANDON', 'url')
                    """
                )

            _write_selected_sqlite(path, rows, force=False)
            _write_selected_sqlite(path, rows, force=True)

            with closing(sqlite3.connect(path)) as conn, conn:
                antat_count = conn.execute(
                    "SELECT COUNT(*) FROM antat_listing_entries"
                ).fetchone()[0]
                sample_count = conn.execute("SELECT COUNT(*) FROM samples").fetchone()[0]

        self.assertEqual(antat_count, 1)
        self.assertEqual(sample_count, 1)


if __name__ == "__main__":
    unittest.main()
