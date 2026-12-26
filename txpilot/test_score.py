import json
import unittest
from collections import Counter

import score


class TrialScopeTests(unittest.TestCase):
    def setUp(self):
        self.lines = [json.dumps(dict(id=k, label=v)) for k, v in score.GOLD.items()]

    def test_corpus(self):
        self.assertEqual(len(score.PAIRS), 12)
        self.assertEqual(Counter(score.GOLD.values()), {"支持": 8, "反驳": 8, "不足": 8})
        sources = {}
        for pair in score.PAIRS:
            self.assertEqual(len(pair["items"]), 2)
            for source in pair["evidence"]:
                self.assertEqual(source["url"], "https://pubmed.ncbi.nlm.nih.gov/" + source["pmid"] + "/")
                self.assertEqual(sources.setdefault(source["paper"], source["pmid"]), source["pmid"])
        self.assertEqual(len(set(sources.values())), 16)

    def test_export(self):
        tasks = score.prompts()
        self.assertEqual(tasks, score.prompts())
        self.assertEqual(set(score.GOLD), {p["id"] for p in tasks})
        for row in tasks:
            self.assertEqual(set(row), {"id", "instruction", "evidence", "claim"})
            for e in row["evidence"]:
                self.assertEqual(set(e), {"text", "paper", "url", "pmid"})

    def test_reference(self):
        result = score.evaluate(score.parse(reversed(self.lines)))
        for metric in ("accuracy", "macro_f1", "pair_accuracy"):
            self.assertEqual(result[metric], 1)
        self.assertEqual(result["unsupported_commitment_rate"], 0)

    def test_static(self):
        for label in score.LABELS:
            result = score.evaluate(dict.fromkeys(score.GOLD, label))
            self.assertAlmostEqual(result["accuracy"], 1 / 3)
            self.assertAlmostEqual(result["macro_f1"], 1 / 6)
            self.assertAlmostEqual(result["pair_accuracy"], 1 / 12)
            self.assertEqual(result["unsupported_commitment_rate"], int(label != "不足"))

    def test_one_miss(self):
        result = score.evaluate(dict(score.GOLD, T02b="反驳"))
        self.assertAlmostEqual(result["accuracy"], 23 / 24)
        self.assertAlmostEqual(result["pair_accuracy"], 11 / 12)
        self.assertEqual(result["unsupported_commitment_rate"], 1 / 8)
        self.assertEqual(result["confusion_gold_by_prediction"]["不足"]["反驳"], 1)

    def test_bad_input(self):
        for rows in (self.lines[:-1], self.lines + [self.lines[0]], ["invalid"], ["[]"],
                     ['{"id":"T01a","label":"yes"}'], ['{"id":"bad","label":"支持"}']):
            with self.assertRaises(ValueError):
                score.parse(rows)

    def test_same_trial(self):
        pair = next(p for p in score.PAIRS if p["id"] == "T05")
        self.assertEqual(len({e["pmid"] for e in pair["evidence"]}), 2)
        self.assertTrue(all("NCT03186989" in e["text"] for e in pair["evidence"]))


if __name__ == "__main__":
    unittest.main()
