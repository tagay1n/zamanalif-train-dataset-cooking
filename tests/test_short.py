from contextlib import closing, redirect_stderr
from io import StringIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sqlite3
import json
import yaml
import pyarrow as pa
import pyarrow.parquet as pq

from tatar_preannotator.corpus_index import reindex
from tatar_preannotator.training_export import export_training_dataset
from tatar_preannotator.word_export import save_reviewed_word
from test_training_export import _write_db
from zamanalif_selector.cli import main
from zamanalif_selector.short import stage, report
from zamanalif_selector.short_text import (
    words,
    bucket,
    spans,
    Duplicates,
    sentence_style,
)
from zamanalif_selector.short_evidence import Evidence, everyday
from zamanalif_selector.short_rank import details, quotas, style_slots
from zamanalif_selector.io import read_jsonl

CONFIG = yaml.safe_load(Path("configs/short-v1.yaml").read_text())


class ShortTests(unittest.TestCase):
    def test_boundaries(self):
        for s in [
            "Бу дөрес түгел. Мин беләм.",
            "Шулай диде ул. Көн матур.",
            "Ул кайтты.Әмма мин калдым.",
            "А. Гаффар язды. Алга таба.",
            "Әйе, 3.14 иде. Мин күрдем.",
            "Бу һ.б. мисаллар. Ул китте.",
            "Ул: «Юл ачык!» диде. Аннары китте.",
            "Бүген 11.12.2026 көнне. Ә син?",
        ]:
            result = list(spans(s))
            self.assertEqual(len(result), 2, s)
            for x, _ in result:
                self.assertEqual(s[x.start_char : x.end_char], x.sentence)

    def test_limits(self):
        self.assertEqual(
            [bucket(n) for n in (0, 1, 3, 4, 6, 7, 10, 11, 15, 16, 20, 21)],
            [None, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, None],
        )
        self.assertEqual(words("Әни-әти 5 көн!"), ["әни-әти", "көн"])
        self.assertEqual(
            sum(v for (_, c), v in quotas(CONFIG).items() if c == "difficult"), 7000
        )
        d = Duplicates(0.85)
        self.assertTrue(d.add("Мин такси көтәм."))
        self.assertFalse(d.add(" мин  такси көтәм"))
        self.assertTrue(d.add("Мин бүген мәктәпкә барам һәм бик озак укыйм."))
        self.assertFalse(d.add("Мин бүген мәктәпкә барам һәм бик озак укыйм әле."))

    def test_rare_context(self):
        e = Evidence(CONFIG)
        e.count["акты"] = 71
        e.contextual.add("акты")
        e.forms["акты"].update({"aqtı": 2, "aktı": 69})
        e.cues["акты"]["aqtı"]["сулар"] = 1
        e.cues["акты"]["aktı"]["боеру"] = 1
        _, targets, rare = details(e, "Сулар акты.", set())
        self.assertEqual(targets[0]["predicted_reading"], "aqtı")
        self.assertGreater(
            sum(rare.values()), sum(details(e, "Боеру акты.", set())[2].values())
        )
        self.assertFalse(details(e, "такси", set())[2])

    def test_style_and_quality(self):
        known = {"мин", "такси", "көтәм", "син", "бүген"}
        for s, style in [
            ("Мин такси көтәм.", "plain"),
            ("Мин такси көтәм", "bare"),
            ("Бүген, минемчә, җылы.", "statement"),
            ("Син көтәсеңме?", "question"),
            ("Рәхмәт!", "exclamation"),
            ("— Син көтәсеңме?", "dialogue"),
            ("«Мин такси көтәм.", None),
            ("Мин.Такси көтәм.", None),
            ("Мин taxi көтәм.", None),
            ("Ѳебез матур.", None),
            ("Мин, син, ул, без, сез.", None),
            (
                "Террасировании рельефа проектировать подпорные диварлар һәм откослар.",
                None,
            ),
            ("В городе на улице җылы.", None),
            ("һәм бүген.", None),
            ("Сөйләм телен үстерү өчен", None),
            ("— - Швабра!", None),
        ]:
            self.assertEqual(sentence_style(s, words(s), known), style, s)
        self.assertEqual(style_slots(100, CONFIG), CONFIG["styles"])
        for n in range(100):
            self.assertEqual(sum(style_slots(n, CONFIG).values()), n)

    def test_everyday_language(self):
        counts = Evidence(CONFIG).count

        def score(s):
            return everyday(s, words(s), counts)

        self.assertEqual(score("Мин такси көтәм."), score("— Мин такси көтәм!"))
        self.assertGreater(
            score("Мин такси көтәм."), score("Мин комиссия карарын көтәм.")
        )

    def test_prioritize_reviewed_and_ambiguous(self):
        e = Evidence(CONFIG)
        unseen = details(e, "Такси.", {"такси"})[2]
        e.count["такси"] = 2
        e.reviewed.add("такси")
        e.exceptions.add("такси")
        e.contextual.add("такси")
        e.forms["такси"]["taksi"] = 2
        e.cues["такси"]["taksi"]["мин"] = 1
        _, targets, reviewed = details(e, "Мин такси.", set())
        self.assertGreater(reviewed["такси"], unseen["такси"])
        self.assertIsNone(targets[0]["predicted_reading"])

    def test_integration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = _write_db(
                root / "original.sqlite",
                [
                    dict(
                        id="sent_000010",
                        text="Такси.",
                        tokens=[dict(label="RL", text="Такси")],
                    )
                ],
            )
            save_reviewed_word(src, "такси", "taksi", "RL")
            reindex(src, [])
            export = root / "training.jsonl"
            export_training_dataset(src, export)
            before = src.read_bytes()
            docs = [
                dict(id=str(i), text=f"{i} Такси көтәм. Рәхмәт сиңа {i}! Такси.")
                for i in range(20)
            ]
            pq.write_table(
                pa.Table.from_pylist(docs),
                root / "tatar_structured_content_0001.parquet",
            )
            cfg = root / "config.yaml"
            cfg.write_text(yaml.safe_dump(dict(CONFIG, quotas=[10, 0, 0, 0, 0])))
            args = [
                "short",
                "--parquet-dir",
                tmp,
                "--baseline-db",
                str(src),
                "--baseline-export",
                str(export),
                "--config",
                str(cfg),
                "--output-dir",
            ]
            with redirect_stderr(StringIO()) as log:
                self.assertEqual(main(args + [str(root / "first")]), 0)
            self.assertIn(
                "Filter documents finished  20/20  40 eligible", log.getvalue()
            )
            self.assertIn("Selection slots finished  10/10  10 filled", log.getvalue())
            self.assertNotIn("\x1b", log.getvalue())
            selection = root / "first/selected.jsonl"
            expected = selection.read_bytes()
            selection.write_text("stale")
            existing = root / "first/working.sqlite"
            existing.write_bytes(b"keep")
            with redirect_stderr(StringIO()) as quiet:
                self.assertEqual(main(args + [str(root / "first"), "--quiet"]), 0)
            self.assertEqual(quiet.getvalue(), "")
            self.assertEqual(selection.read_bytes(), expected)
            self.assertEqual(existing.read_bytes(), b"keep")
            rows = list(read_jsonl(selection))
            self.assertEqual(len(rows), 10)
            self.assertEqual(sum(r["category"] == "difficult" for r in rows), 7)
            self.assertEqual(sum(r["terminal_period_removed"] for r in rows), 1)
            self.assertEqual(len(list(read_jsonl(root / "first/review.jsonl"))), 10)
            dest = root / "working.sqlite"
            stage(src, selection, dest)
            with closing(sqlite3.connect(dest)) as db:
                self.assertEqual(
                    db.execute(
                        "select count(*) from preannotation_state where status='pending'"
                    ).fetchone()[0],
                    10,
                )
                self.assertEqual(
                    db.execute("select max(id) from samples").fetchone()[0],
                    "sent_000020",
                )
                self.assertEqual(
                    db.execute("select zamanalif_dsl from reviewed_words").fetchone()[
                        0
                    ],
                    "taksi",
                )
                self.assertTrue(
                    db.execute(
                        "select revision!=index_revision from audit_state"
                    ).fetchone()[0]
                )
            alias = root / "alias"
            alias.symlink_to(src)
            for path in (src, dest, alias):
                with self.assertRaises(SystemExit):
                    stage(src, selection, path)
            cfg.write_text(yaml.safe_dump(dict(CONFIG, quotas=[0, 5, 0, 0, 0])))
            self.assertEqual(main(args + [str(root / "empty")]), 2)
            self.assertTrue(
                json.loads((root / "empty/report.json").read_text())["shortages"]
            )
            self.assertEqual(src.read_bytes(), before)
            cfg.write_text(yaml.safe_dump(dict(CONFIG, quotas=[10, 0, 0, 0, 0])))

            with patch(
                "zamanalif_selector.short.report", side_effect=OSError("report failed")
            ):
                with self.assertRaisesRegex(OSError, "report failed"):
                    main(args + [str(root / "first"), "--quiet"])
            (retained,) = (root / "first").glob("run-*")
            self.assertEqual(len(list(read_jsonl(retained / "selected.jsonl"))), 10)
            self.assertTrue((retained / "reserve.jsonl").exists())
            self.assertTrue((retained / "candidates.sqlite").exists())
            self.assertEqual(selection.read_bytes(), expected)

            def concurrent_audit(*params):
                with closing(sqlite3.connect(src)) as db, db:
                    db.execute("update samples set text='Changed by another process'")
                return report(*params)

            with (
                patch("zamanalif_selector.short.report", side_effect=concurrent_audit),
                redirect_stderr(StringIO()) as log,
            ):
                self.assertEqual(main(args + [str(root / "first")]), 0)
            self.assertIn("starting snapshot", log.getvalue())
            self.assertTrue(
                json.loads((root / "first/manifest.json").read_text())[
                    "baseline_changed_during_run"
                ]
            )
            self.assertEqual(selection.read_bytes(), expected)
            with closing(sqlite3.connect(src)) as db:
                self.assertEqual(
                    db.execute("select text from samples").fetchone()[0],
                    "Changed by another process",
                )

    def test_interrupted_filter_score_and_reselect(self):
        from zamanalif_selector import short_rank

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = _write_db(
                root / "source.sqlite",
                [
                    dict(
                        id="sent_000001",
                        text="Такси.",
                        tokens=[dict(label="RL", text="Такси")],
                    )
                ],
            )
            save_reviewed_word(src, "такси", "taksi", "RL")
            reindex(src, [])
            export = root / "training.jsonl"
            export_training_dataset(src, export)
            before = src.read_bytes()
            docs = [
                dict(id=str(i), text=f"{i} Такси көтәм. Рәхмәт сиңа {i}! Такси.")
                for i in range(20)
            ]
            shard = root / "tatar_structured_content_0001.parquet"
            pq.write_table(pa.Table.from_pylist(docs), shard)
            cfg = root / "config.yaml"
            config = dict(CONFIG, quotas=[10, 0, 0, 0, 0], shortlist_factor=2)
            cfg.write_text(yaml.safe_dump(config))
            base = [
                "short",
                "--parquet-dir",
                tmp,
                "--baseline-db",
                str(src),
                "--baseline-export",
                str(export),
                "--config",
                str(cfg),
                "--output-dir",
            ]
            clean = root / "clean"
            out = root / "resumed"
            args = base + [str(out)]
            self.assertEqual(main(base + [str(clean), "--quiet"]), 0)
            work = out / "run-checkpoint"

            def interrupted(text):
                if text.startswith("7 "):
                    raise KeyboardInterrupt
                yield from original(text)

            original = short_rank.spans
            with (
                patch.object(short_rank, "FILTER_INTERVAL", 5),
                patch.object(short_rank, "spans", interrupted),
                self.assertRaises(KeyboardInterrupt),
            ):
                main(args + ["--quiet"])
            with closing(sqlite3.connect(work / "candidates.sqlite")) as db:
                stats, complete = short_rank.filter_state(db)
                self.assertEqual(stats["documents"], 5)
                self.assertFalse(complete)
                self.assertEqual(
                    db.execute("select count(*) from candidates").fetchone()[0], 10
                )
            # Changing the input must never advance a cursor in a different stream.
            pq.write_table(pa.Table.from_pylist(docs[:3]), shard)
            with self.assertRaisesRegex(SystemExit, "Monocorpus files changed"):
                main(args + ["--quiet"])
            pq.write_table(pa.Table.from_pylist(docs), shard)

            count = 0
            calculate = short_rank.details

            def stop_score(*values):
                nonlocal count
                count += 1
                if count == 18:
                    raise RuntimeError("interrupted scoring")
                return calculate(*values)

            with (
                patch.object(short_rank, "SCORE_INTERVAL", 10),
                patch.object(short_rank, "details", stop_score),
                self.assertRaisesRegex(RuntimeError, "interrupted scoring"),
            ):
                main(args + ["--quiet"])
            self.assertEqual(
                json.loads((work / "scores.json").read_text())["cursor"], 10
            )
            with (
                patch("zamanalif_selector.short.documents", side_effect=AssertionError),
                redirect_stderr(StringIO()) as log,
            ):
                self.assertEqual(main(args), 0)
            self.assertIn("Restored scores through candidate 10 of 40", log.getvalue())
            for name in (
                "selected.jsonl",
                "reserve.jsonl",
                "report.json",
                "review.jsonl",
                "coverage.csv",
            ):
                self.assertEqual(
                    (clean / name).read_bytes(), (out / name).read_bytes(), name
                )
            with patch("zamanalif_selector.short.select", side_effect=AssertionError):
                self.assertEqual(main(args + ["--resume", "--quiet"]), 0)
            # A change in the ranking policy must bypass BOTH derived caches.
            for name, key in [("scores.json", "scoring"), ("selection.json", "config")]:
                path = out / name
                old = json.loads(path.read_text())
                old[key] = "obsolete"
                path.write_text(json.dumps(old))
            with (
                patch("zamanalif_selector.short.documents", side_effect=AssertionError),
                patch.object(short_rank, "details", wraps=calculate) as scored,
            ):
                self.assertEqual(main(args + ["--resume", "--quiet"]), 0)
                self.assertGreaterEqual(scored.call_count, 40)
            config["quotas"][0] = 8
            cfg.write_text(yaml.safe_dump(config))
            with patch(
                "zamanalif_selector.short.documents", side_effect=AssertionError
            ):
                self.assertEqual(main(args + ["--resume", "--quiet"]), 0)
            self.assertEqual(len(list(read_jsonl(out / "selected.jsonl"))), 8)
            self.assertEqual(src.read_bytes(), before)
