import unittest
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestInteraction02LibrarySearchAndTierFilter(unittest.TestCase):
    """Tier 3 Interaction: Simultaneous Text Search & Tier Filtering in Library."""

    def test_combined_search_query_and_tier_filter(self):
        """Verify combining tier='S' with text search 'clutch' returns only matching clips."""
        clips = [
            {"clipId": "c1", "tier": "S", "metadata": {"title": "Incrível Clutch 1v5"}},
            {"clipId": "c2", "tier": "S", "metadata": {"title": "Outro Momento S"}},
            {"clipId": "c3", "tier": "A", "metadata": {"title": "Clutch 1v2 na B"}},
            {"clipId": "c4", "tier": "B", "metadata": {"title": "Entrevista"}},
        ]
        # Must match both: tier == 'S' AND text contains 'clutch'
        results = FrontendOracle.filter_clips(clips, query="clutch", tier="S")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["clipId"], "c1")

if __name__ == "__main__":
    unittest.main()
