import unittest
from tests.e2e_frontend.common.contracts import dedupe_hashtags
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestFeature03HashtagDeduplication(unittest.TestCase):
    """FEAT_03: Hashtag Normalization and Deduplication Contract."""

    def test_deduplicates_repeated_api_series(self):
        """Verify deduplication removes 4x repeated 5-tag block from API (Bug 3)."""
        raw_tags = [
            "#gaming", "#clutch", "#streamer", "#twitch", "#shorts",
            "#gaming", "#clutch", "#streamer", "#twitch", "#shorts",
            "#gaming", "#clutch", "#streamer", "#twitch", "#shorts",
            "#gaming", "#clutch", "#streamer", "#twitch", "#shorts"
        ]
        deduped = FrontendOracle.dedupe_tags(raw_tags)
        self.assertEqual(len(deduped), 5)
        self.assertEqual(deduped, ["#gaming", "#clutch", "#streamer", "#twitch", "#shorts"])

    def test_case_insensitive_matching(self):
        """Verify case-insensitive deduplication while preserving original formatting."""
        raw = ["#Gaming", "#GAMING", "#gaming", "#Clutch", "#clutch"]
        deduped = dedupe_hashtags(raw)
        self.assertEqual(len(deduped), 2)
        self.assertEqual(deduped, ["#Gaming", "#Clutch"])

    def test_prefixes_missing_hash(self):
        """Verify bare words without hash get normalized with '#'."""
        raw = ["shorts", "viral", "#streamer"]
        deduped = dedupe_hashtags(raw)
        self.assertEqual(deduped, ["#shorts", "#viral", "#streamer"])

    def test_preserves_first_occurrence_order(self):
        """Verify preservation of original order of appearance."""
        raw = ["#alpha", "#beta", "#gamma", "#alpha", "#delta", "#beta"]
        deduped = dedupe_hashtags(raw)
        self.assertEqual(deduped, ["#alpha", "#beta", "#gamma", "#delta"])

    def test_graceful_handling_of_empty_and_whitespace(self):
        """Verify handling of empty strings, whitespace, and single '#'."""
        raw = ["", "  ", "#", " #gaming ", "###shorts"]
        deduped = dedupe_hashtags(raw)
        self.assertEqual(deduped, ["#gaming", "#shorts"])

if __name__ == "__main__":
    unittest.main()
