import unittest
from scripts.headers import summarize


class HeaderTests(unittest.TestCase):
    def test_multiple_responses(self):
        raw = "HTTP/1.1 301 Moved\r\nLocation: https://example.com/\r\n\r\nHTTP/2 200\r\nCF-Cache-Status: hit\r\nAge: 12"
        self.assertEqual(list(summarize(raw.splitlines())), [
            {"status": 301}, {"status": 200, "cache": "HIT", "age_seconds": 12}])

    def test_discard_sensitive_and_malformed_values(self):
        raw = "HTTP/3 403 Hidden\nSet-Cookie: hidden\nCF-Ray: hidden\nAge: hidden\nCF-Cache-Status: hidden\n\nbody"
        self.assertEqual(list(summarize(raw.splitlines())), [{"status": 403}])

    def test_unrecognized_input(self):
        self.assertEqual(list(summarize(["invalid"])), [])
