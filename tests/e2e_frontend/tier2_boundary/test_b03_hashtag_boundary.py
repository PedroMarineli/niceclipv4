import unittest
from tests.e2e_frontend.common.contracts import dedupe_hashtags

class TestBoundary03Hashtag(unittest.TestCase):
    """Tier 2 Boundary: Extreme Hashtag Arrays, Emojis & Malformed Strings."""

    def test_empty_and_null_inputs(self):
        """Verify null, None, False, and empty collections return empty list."""
        self.assertEqual(dedupe_hashtags(None), [])
        self.assertEqual(dedupe_hashtags([]), [])
        self.assertEqual(dedupe_hashtags(""), [])
        self.assertEqual(dedupe_hashtags(123), [])

    def test_unicode_and_emojis_in_hashtags(self):
        """Verify hashtags containing accents and emojis are preserved."""
        raw = ["#jogão", "#JOGÃO", "#clutch🔥", "#CLUTCH🔥", "#vitória"]
        res = dedupe_hashtags(raw)
        self.assertEqual(len(res), 3)
        self.assertEqual(res, ["#jogão", "#clutch🔥", "#vitória"])

    def test_large_hashtag_list_performance(self):
        """Verify deduplicating a list of 1,000 duplicate hashtags completes instantly."""
        base = [f"#tag_{i % 10}" for i in range(1000)]
        res = dedupe_hashtags(base)
        self.assertEqual(len(res), 10)

    def test_comma_and_space_delimited_string_input(self):
        """Verify handling of raw comma/space delimited string from LLM."""
        raw_str = "#gaming, #shorts #gaming, #streamer  #SHORTS"
        res = dedupe_hashtags(raw_str)
        self.assertEqual(res, ["#gaming", "#shorts", "#streamer"])

    def test_multiple_leading_hashes(self):
        """Verify normalization of multiple leading hashes (e.g. ###shorts -> #shorts)."""
        raw = ["###shorts", "####viral", "#shorts"]
        res = dedupe_hashtags(raw)
        self.assertEqual(res, ["#shorts", "#viral"])

if __name__ == "__main__":
    unittest.main()
