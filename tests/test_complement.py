from contextlib import closing
import json
import sqlite3
import tempfile
import unittest
from collections import Counter
from pathlib import Path

import yaml

from zamanalif_selector import complement
from zamanalif_selector.short import report
from zamanalif_selector.short_evidence import Evidence
from zamanalif_selector.short_progress import ShortProgress
from zamanalif_selector.short_rank import details, prepare, quotas, select
from zamanalif_selector.short_text import bucket, sentence_style, words


class ComplementTests(unittest.TestCase):
    def setUp(self):
        self.config = yaml.safe_load(Path("configs/complement-45k.yaml").read_text())
        complement.validate(self.config)
        self.ev = Evidence(self.config)

    def test_exact_quotas(self):
        demand = quotas(self.config)
        self.assertEqual(sum(demand.values()), 6159)
        self.assertEqual(
            sum(n for (_, c), n in demand.items() if c == "difficult"), 4927
        )
        self.assertEqual(
            sum(complement.demands(self.config, demand, True).values()), 1232
        )
        self.assertEqual(
            [bucket(n, self.config["buckets"]) for n in (20, 21, 30, 31, 40, 41)],
            [4, 5, 5, 6, 6, None],
        )

    def test_duplicate_index(self):
        index = complement.ComplementDuplicates(self.config)
        index.add("Таң атты. Мин бүген мәктәпкә барам!", baseline=True)
        self.assertFalse(index.add("МИН бүген мәктәпкә барам."))
        self.assertTrue(index.add("Син бүген ничек яшисең?"))
        self.assertFalse(index.add("Син бүген ничек яшисен?"))
        self.assertTrue(index.add("Мин кичә шәһәргә Алсу белән бергә бардым."))
        self.assertFalse(index.add("Мин кичә шәһәргә Гөлчирә белән бергә бардым."))
        long = " ".join("сүз" + chr(1072 + i) for i in range(32))
        index.add(long, baseline=True)
        self.assertFalse(index.add(long + " көтелмәгән"))

    def test_context_and_cost(self):
        ev = self.ev
        ev.count["акты"] = 20
        ev.contextual.add("акты")
        ev.forms["акты"].update({"aqtı": 5, "aktı": 15})
        ev.cues["акты"]["aqtı"]["сулар"] = 2
        text = "Сулар акты."
        ws, targets, _ = details(ev, text, set())
        signals = complement.focus_signals(ev, text, ws, targets)
        self.assertEqual(signals["context"][0], "акты")
        self.assertEqual(complement.annotation_cost(ev, ws)[0]["contextual"], 1)
        _, good = complement.targeted_scores(ev, ws, signals, {}, [])
        _, bad = complement.targeted_scores(ev, ws, signals, {}, ["яңа"])
        self.assertGreater(sum(good.values()), sum(bad.values()))

    def test_prose(self):
        text = "Көн матур, көн матур, җил исә, яңгыр ява, кояш чыга."
        ws = words(text)
        self.assertTrue(sentence_style(text, ws, set(ws), prose=True))
        self.assertIn("repetition", complement.focus_signals(self.ev, text, ws, []))
        for text in (
            "Бару юнәлешендә бару юнәлешендә бару юнәлешендә.",
            "Мин бүген —",
            "Мин;; бүген кайттым.",
            "Мин кайттым,,, әле.",
        ):
            self.assertIsNone(
                sentence_style(text, words(text), set(words(text)), prose=True)
            )

    def test_synthetic_pools_and_resume(self):
        config = self.config
        config.update(
            quotas=[2, 0, 0, 0, 0, 0, 0],
            targeted=[1, 0, 0, 0, 0, 0, 0],
            reserve_ratio=0.5,
            shortlist_factor=40,
        )
        texts = ["Петр киткән.", "Маневр беткән.", "Мин кайттым әле.", "Рәхмәт сиңа!"]
        for text in texts:
            self.ev.count.update(words(text))
        progress = ShortProgress(True)
        with (
            tempfile.TemporaryDirectory() as tmp,
            closing(sqlite3.connect(":memory:")) as db,
        ):
            root = Path(tmp)
            docs = [dict(id=str(i), text=t) for i, t in enumerate(texts)]
            stats = Counter()
            prepare(db, docs, self.ev, complement.ComplementDuplicates(config), stats)

            def run():
                return select(
                    db,
                    self.ev,
                    config,
                    complement.ComplementDuplicates(config),
                    stats,
                    progress,
                    root / "scores.json",
                )

            first = run()
            self.assertEqual(first, run())
            selected, reserve, random = first
            self.assertEqual(len(selected), 2)
            self.assertEqual(len(reserve), 1)
            self.assertEqual({r["primary"] for r in selected}, {"vowels", "everyday"})
            self.assertFalse(
                report(root, selected, reserve, random, self.ev, stats, config)
            )
            self.assertEqual(
                json.loads((root / "report.json").read_text())["reserve"], 1
            )

    def test_synthetic_snapshot_and_reports(self):
        from contextlib import redirect_stderr
        from io import StringIO
        from types import SimpleNamespace
        from unittest.mock import patch
        from test_training_export import _write_db
        from tatar_preannotator.training_export import export_training_dataset
        from tatar_preannotator.word_export import save_reviewed_word
        from zamanalif_selector.short import _generate, RESULTS

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            db = _write_db(
                root / "original.sqlite",
                [
                    dict(
                        id="sent_000001",
                        text="Такси.",
                        tokens=[dict(label="RL", text="Такси")],
                    )
                ],
            )
            save_reviewed_word(db, "такси", "taksi", "RL")
            export = root / "training.jsonl"
            export_training_dataset(db, export)
            before = db.read_bytes()
            args = SimpleNamespace(
                baseline_db=db, baseline_export=export, parquet_dir=None
            )
            out = root / "out"
            out.mkdir()
            docs = [dict(id="a", text="Петр өйгә киткән. Маневр бүген беткән. Такси.")]
            log = StringIO()
            with (
                patch(
                    "zamanalif_selector.short.documents",
                    return_value=(docs, {"mock": "v1"}, 1),
                ) as source,
                redirect_stderr(log),
            ):
                rows, _, missing = _generate(args, self.config, ShortProgress(), out)
                self.assertEqual(len(rows), 2)
                self.assertTrue(missing)
                self.assertTrue(all((out / name).is_file() for name in RESULTS))
                saved = (out / "selected.jsonl").read_bytes()
                _generate(args, self.config, ShortProgress(), out)
                self.assertEqual(saved, (out / "selected.jsonl").read_bytes())
                source.assert_called_once()
                with self.assertRaisesRegex(SystemExit, "inputs changed"):
                    _generate(args, dict(self.config, seed=52), ShortProgress(), out)
            for message in [
                "Filter documents finished",
                "Score candidates finished",
                "Reserve slots finished",
                "Restoring selected",
                "Building coverage",
            ]:
                self.assertIn(message, log.getvalue())
            self.assertEqual(db.read_bytes(), before)
