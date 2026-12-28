import unittest
from scripts.parse_findings import parse_findings
from scripts.validate_report import validate_report
from scripts.generate_insights import generate_insights


class ParsingTests(unittest.TestCase):
    def test_simple_rows(self):
        result = parse_findings("Synthetic marker  5.2  mg/dL  3 - 7")
        self.assertEqual(len(result["findings"]), 1)
        item = result["findings"][0]
        self.assertFalse(item["verified"])
        self.assertTrue(result["requires_user_verification"])
        self.assertEqual(validate_report([item])[0]["status"], "unassessable")
        item = {**item, "verified": True}
        self.assertEqual(validate_report([item])[0]["status"], "within_supplied_range")
        self.assertIn("within", generate_insights([item])["findings"][0])

    def test_ambiguous_rows_not_parsed(self):
        result = parse_findings("Marker 5 mg/dL 3-7\nNegative\n")
        self.assertEqual(result["findings"], [])
        self.assertEqual(len(result["warnings"]), 2)

    def test_unicode_range(self):
        result = parse_findings("Synthetic marker  8  U/L  3 – 7")
        self.assertEqual(result["findings"][0]["reference_range"]["high"], "7")

    def test_empty(self):
        self.assertEqual(parse_findings("")["findings"], [])

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            parse_findings(None)


if __name__ == "__main__":
    unittest.main()
