"""Public regression suite. Run with python -m unittest -v."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from groundedcheck import check, review, EXAMPLES


def run(*args):
    return subprocess.run([sys.executable, str(EXAMPLES.with_name("groundedcheck.py")), *args],
                          text=True, capture_output=True, encoding="utf-8")


class Grounding(unittest.TestCase):
    def test_five_examples(self):
        cases = json.loads(EXAMPLES.read_text(encoding="utf-8"))
        self.assertEqual(5, len(cases))
        for case in cases:
            with self.subTest(name=case["name"]):
                got = check(case["reference"], case["answer"])
                self.assertEqual(case["expected"], [r["verdict"] for r in got])

    def test_custom_mix(self):
        result = review("The return window is 30 days. A receipt is required. The refund processing time is 5 business days.",
                        "The return window is 30 days. A receipt is required. The refund processing time is 10 business days. Customers receive free pickup.")
        self.assertEqual(result["summary"], dict(supported=2, contradicted=1, unsupported=1, score_percent=50))
        self.assertIn("5 business days", result["claims"][2]["evidence"])
        self.assertIsNone(result["claims"][3]["evidence"])

    def test_compound(self):
        rows = check("A receipt is required.", "A receipt is required and pickup is free.")
        self.assertEqual(["supported", "unsupported"], [r["verdict"] for r in rows])

    def test_decimal(self):
        self.assertEqual("supported", check("Cost is ₹2.50.", "Cost is ₹2.5.")[0]["verdict"])

    def test_negation(self):
        self.assertEqual("contradicted", check("Delivery is free.", "Delivery is not free.")[0]["verdict"])

    def test_source_preserved(self):
        self.assertEqual("Price IS ₹9", check("Price IS ₹9.", "Price is ₹8.")[0]["evidence"])

    def test_conflicting_sources(self):
        self.assertEqual("unsupported", check("Tax is 4%. Tax is 7%.", "Tax is 4%.")[0]["verdict"])

    def test_case_and_space(self):
        self.assertEqual("supported", check("Returns  ARE free.", "returns are free")[0]["verdict"])

    def test_no_cross_passage_join(self):
        self.assertEqual("unsupported", check("Shipping is free. Pickup is available.", "Pickup is free.")[0]["verdict"])

    def test_roles(self):
        self.assertEqual("unsupported", check("Alex pays Tara.", "Tara pays Alex.")[0]["verdict"])

    def test_condition(self):
        self.assertEqual("unsupported", check("Delivery is free if membership is active.", "Delivery is free.")[0]["verdict"])

    def test_units(self):
        self.assertEqual("unsupported", check("Delivery takes 4 days.", "Delivery takes 4 hours.")[0]["verdict"])

    def test_currency(self):
        self.assertEqual("unsupported", check("Cost is ₹5.", "Cost is $5.")[0]["verdict"])

    def test_bounds(self):
        self.assertEqual("unsupported", check("Reply within 5 days.", "Reply within 7 days.")[0]["verdict"])

    def test_blank(self):
        for args in [(" ", "Reply"), ("A", "..."), (None, "A")]:
            with self.assertRaises(ValueError):
                check(*args)

    def test_cli_missing_field(self):
        self.assertEqual(2, run("--answer", "A").returncode)

    def test_cli_examples(self):
        self.assertEqual(5, len(json.loads(run("--json").stdout)))

    def test_cli_files(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "policy.txt"
            path.write_text("Price is ₹10.", encoding="utf-8")
            out = run("--reference-file", str(path), "--answer-file", str(path), "--json")
            self.assertEqual(0, out.returncode)
            self.assertEqual(100, json.loads(out.stdout)["summary"]["score_percent"])


if __name__ == "__main__":
    unittest.main()
