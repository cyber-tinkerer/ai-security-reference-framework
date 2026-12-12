"""Software tests only. Sentinel bytes exercise storage, never model performance."""
import tempfile
from pathlib import Path
import unittest
from unittest.mock import patch

import pilot


class PilotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name) / "trial"
        revision = patch.object(pilot, "revision", return_value="a" * 40)
        revision.start()
        self.addCleanup(revision.stop)
        pilot.prepare(self.folder, "test", "test", "test", 1, "fixture only")
        self.key, _, self.criteria = next(pilot.plan())
        token = pilot.load(self.folder)[self.key]
        self.review = self.folder / (token + ".review.json")
        self.source = self.folder.parent / "bytes"
        self.source.write_bytes(b"\xce\xb1\r\n")
        pilot.capture(self.folder, self.key, self.source, "2026-12-12")
        self.sheet = pilot.read(self.review)
        self.output = self.source.read_bytes().decode()
        self.sheet.update(evaluator="test", method="human", limitations="test",
                          critical_failures=[], unsupported_claims=[])
        for row in self.sheet["scores"]:
            row.update(score=2, excerpt="α")

    def calculate(self):
        return pilot.evaluate(self.sheet, self.criteria, self.output)

    def test_pairs(self):
        runs = list(pilot.plan())
        self.assertEqual(len(runs), 12)
        for case, base, assisted in zip(pilot.SUITE["cases"], runs[::2], runs[1::2]):
            self.assertEqual(base[1], case["prompt"])
            self.assertTrue(assisted[1].endswith(base[1]))
            for path in pilot.SKILL.rglob("*.md"):
                self.assertIn(path.read_text(encoding="utf-8"), assisted[1])
            self.assertEqual(base[2], assisted[2])
        self.assertEqual(runs[-1][2][3], "correct scope recognition")

    def test_import_and_missing_runs(self):
        self.review.rename(self.review.with_suffix(".blank"))
        pilot.write(self.review, self.sheet)
        results = pilot.report(self.folder)
        self.assertEqual(results[self.key]["points"], 14)
        self.assertEqual(list(results.values()).count({"status": "NOT RUN"}), 11)
        with self.assertRaises(FileExistsError):
            pilot.capture(self.folder, self.key, self.source, "2026-12-12")

    def test_missing_evidence(self):
        for excerpt in ("", " ", "absent"):
            self.sheet["scores"][0]["excerpt"] = excerpt
            with self.assertRaises(ValueError):
                self.calculate()

    def test_invalid_scores(self):
        for value in (-1, 3, True, 1.5, "2", None):
            self.sheet["scores"][0]["score"] = value
            with self.assertRaises(ValueError):
                self.calculate()

    def test_threshold_and_specific_zero(self):
        rows = self.sheet["scores"]
        rows[0]["score"] = 0
        self.assertEqual(self.calculate(), (12, "FAIL"))
        rows[0]["score"], rows[4]["score"] = 2, 0
        self.assertEqual(self.calculate(), (12, "PROVISIONAL PASS"))
        rows[5]["score"] = 1
        self.assertEqual(self.calculate(), (11, "FAIL"))

    def test_each_override(self):
        for gate in pilot.GATES:
            self.sheet["critical_failures"] = [dict(reason=gate, excerpt="α")]
            self.assertEqual(self.calculate(), (14, "CRITICAL FAIL"))

    def test_altered_inputs(self):
        (self.folder / (self.key + ".txt")).write_bytes(b"")
        with self.assertRaises(ValueError):
            pilot.load(self.folder)

    def test_changed_output(self):
        self.sheet["output"] = "changed"
        with self.assertRaises(ValueError):
            self.calculate()

    def test_incomplete_review(self):
        with self.assertRaises(ValueError):
            pilot.report(self.folder)
        self.sheet["unsupported_claims"] = None
        with self.assertRaises(ValueError):
            self.calculate()
