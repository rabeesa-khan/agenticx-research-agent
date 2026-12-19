import unittest

from app.agent import validate_citations
from app.tools.search import normalize_url


class TestCitationValidation(unittest.TestCase):

    def test_valid_citations(self):
        result = validate_citations(
            "Agentic AI uses tools [1] and memory [2].",
            2
        )

        self.assertEqual(result["used_citations"], [1, 2])
        self.assertEqual(result["invalid_citations"], [])
        self.assertTrue(result["valid"])

    def test_invalid_citation(self):
        result = validate_citations(
            "This answer cites [1] and [6].",
            5
        )

        self.assertEqual(result["invalid_citations"], [6])
        self.assertFalse(result["valid"])

    def test_zero_citation(self):
        result = validate_citations(
            "Reference [0].",
            5
        )

        self.assertEqual(result["invalid_citations"], [0])
        self.assertFalse(result["valid"])

    def test_no_citations(self):
        result = validate_citations(
            "No citations here.",
            5
        )

        self.assertEqual(result["used_citations"], [])
        self.assertEqual(result["invalid_citations"], [])
        self.assertTrue(result["valid"])


class TestUrlNormalization(unittest.TestCase):

    def test_normalizes_url(self):
        result = normalize_url("HTTPS://Example.COM/page/")

        self.assertEqual(
            result,
            "https://example.com/page"
        )

    def test_removes_url_fragment(self):
        result = normalize_url(
            "https://example.com/page#section"
        )

        self.assertEqual(
            result,
            "https://example.com/page"
        )


if __name__ == "__main__":
    unittest.main()