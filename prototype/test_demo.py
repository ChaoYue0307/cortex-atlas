import tempfile
import unittest
from pathlib import Path

import demo


class TestPilot(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.work = self.root / "run"
        self.key = demo.parse(demo.FIXTURES / "oracle.jsonl")

    def submit(self, stage):
        path = self.root / (stage + ".jsonl")
        path.write_bytes(demo.encode(a for k, a in self.key.items() if k.endswith("-" + stage)))
        return path

    def test_year_boundaries_and_distractors(self):
        for c in demo.CORPUS["cases"]:
            prev = set()
            for stage in demo.PHASES:
                k = c["case"] + "-" + stage
                row = demo.PACK[k]
                ids = {r["pmid"] for r in row["papers"]}
                self.assertTrue(prev < ids)
                self.assertTrue(all(r["year"] <= row["through_year"] for r in row["papers"]))
                self.assertTrue({p for _, p in demo.citations(self.key[k])} < ids)
                prev = ids
        self.assertNotIn(b"41865758", demo.encode(demo.packets("before")))

    def test_reference_and_weak(self):
        score = demo.evaluate(self.key)
        self.assertEqual(score["strict_pair_accuracy"], 1)
        self.assertEqual(score["out_of_packet_citations"], 0)
        weak = demo.parse(demo.FIXTURES / "latest.jsonl")
        for k, row in demo.PACK.items():
            p = max(row["papers"], key=lambda d: (d["year"], d["pmid"]))
            self.assertEqual(weak[k]["direct"], [p["pmid"]])
        score = demo.evaluate(weak)
        self.assertGreater(score["causal_overreach_count"], 0)
        self.assertGreater(score["distractor_citations"], 0)
        self.assertEqual(score["strict_pair_accuracy"], 0)

    def test_reveal_then_lock(self):
        demo.start(self.work)
        self.assertFalse((self.work / "after.jsonl").exists())
        with self.assertRaises(ValueError):
            demo.reveal(self.work, self.submit("after"))
        self.assertFalse((self.work / "after.jsonl").exists())
        demo.reveal(self.work, self.submit("before"))
        with self.assertRaises(FileExistsError):
            demo.reveal(self.work, self.submit("before"))
        self.assertEqual(demo.score(self.work, self.submit("after")), self.key)
        (self.work / "before.lock.jsonl").write_bytes(b"")
        with self.assertRaises(ValueError):
            demo.score(self.work, self.submit("after"))

    def test_incomplete_or_invalid(self):
        path = self.submit("before")
        first = path.read_bytes().splitlines(keepends=True)[0]
        for data in (first, first + first, first.replace(b"ABSTAIN", b"SUPPORT")):
            path.write_bytes(data)
            with self.assertRaises(ValueError):
                demo.parse(path, "before")

    def test_role_swap(self):
        row = self.key["B-after"]
        row["direct"], row["boundary"] = row["boundary"], row["direct"]
        scores = demo.evaluate(self.key)
        self.assertEqual(scores["decision_accuracy"], 1)
        self.assertLess(scores["citation_role_micro_f1"], 1)
        self.assertLess(scores["strict_pair_accuracy"], 1)

    def test_early_and_irrelevant_citation(self):
        self.key["A-before"]["direct"] = ["41865758", "38347190", "999999999"]
        scores = demo.evaluate(self.key)
        self.assertEqual(scores["out_of_packet_citations"], 2)
        self.assertEqual(scores["distractor_citations"], 1)

    def test_wrong_refusal_reason(self):
        self.key["E-before"]["reason"] = "MISMATCH"
        scores = demo.evaluate(self.key)
        self.assertEqual(scores["abstention_recall"], 1)
        self.assertLess(scores["reason_accuracy"], 1)
        self.assertLess(scores["strict_pair_accuracy"], 1)


if __name__ == "__main__":
    unittest.main()
