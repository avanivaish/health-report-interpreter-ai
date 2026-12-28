"""Synthetic unit tests; run from agensi-skill with unittest discovery."""
import unittest
from scripts.validate_report import validate_report
from scripts.generate_insights import generate_insights


def finding(value, low=3, high=7, unit="units", ref_unit="units"):
    return {"name": "Synthetic test", "value": value, "unit": unit,
            "reference_range": {"low": low, "high": high, "unit": ref_unit}}


class ValidationTests(unittest.TestCase):
    def test_range_comparisons(self):
        self.assertEqual([x["status"] for x in validate_report(
            [finding(2), finding(3), finding(7), finding(8)])],
            ["below_range", "within_supplied_range", "within_supplied_range", "above_range"])

    def test_missing_and_mismatched_units(self):
        self.assertEqual(validate_report([finding(5, ref_unit="other")])[0]["status"], "unassessable")
        self.assertEqual(validate_report([finding(5, unit="")])[0]["status"], "unassessable")

    def test_invalid_values_and_ranges(self):
        for item in [finding("NaN"), finding(True), finding(5, low=9, high=3),
                     finding(5, low=None, high=None), finding(5, low="bad")]:
            with self.subTest(item=item):
                self.assertEqual(validate_report([item])[0]["status"], "unassessable")

    def test_one_sided_bounds(self):
        self.assertEqual(validate_report([finding(2, low=None, high=7)])[0]["status"], "within_supplied_range")
        self.assertEqual(validate_report([finding(8, low=None, high=7)])[0]["status"], "above_range")

    def test_insights_disclaimer(self):
        result = generate_insights([finding(8)])
        self.assertIn("above", result["findings"][0])
        self.assertIn("Educational", result["disclaimer"])

    def test_empty_findings(self):
        self.assertEqual(validate_report([]), [])

    def test_invalid_collection(self):
        with self.assertRaises(ValueError):
            validate_report({})


if __name__ == "__main__":
    unittest.main()
