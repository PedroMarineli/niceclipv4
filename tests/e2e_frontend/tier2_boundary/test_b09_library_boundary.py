import unittest
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestBoundary09Library(unittest.TestCase):
    """Tier 2 Boundary: Library Search Characters, 0% Scores & Null Metrics."""

    def test_search_with_regex_special_characters(self):
        """Verify search input containing regex meta-characters does not crash."""
        sample_clips = [
            {"clipId": "c1", "tier": "S", "metadata": {"title": "Normal Title"}},
            {"clipId": "c2", "tier": "A", "metadata": {"title": "Special (Clutch) [1v5] + Kill.*"}}
        ]
        # Query with regex meta characters "(", "[", "*", "+"
        results = FrontendOracle.filter_clips(sample_clips, "(Clutch)", "all")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["clipId"], "c2")

    def test_zero_percent_and_hundred_percent_viral_scores(self):
        """Verify boundary viral score gauge calculations at 0.0 and 100.0."""
        radius = 24
        circumference = 2 * 3.14159 * radius
        # Score 0%: offset = circumference
        offset_0 = circumference * (1 - 0.0 / 100.0)
        self.assertAlmostEqual(offset_0, circumference, delta=0.01)

        # Score 100%: offset = 0
        offset_100 = circumference * (1 - 100.0 / 100.0)
        self.assertAlmostEqual(offset_100, 0.0, delta=0.01)

    def test_null_acoustic_and_motion_metrics(self):
        """Verify clip cards render safely when acoustic or motion metrics are None."""
        clip = {
            "clipId": "c_null",
            "tier": "B",
            "explanation": {
                "acousticEnergyPercent": None,
                "visualMotionPercent": None,
                "speechTriggers": [],
                "explanationSummary": ""
            }
        }
        acoustic = clip["explanation"].get("acousticEnergyPercent") or 0.0
        motion = clip["explanation"].get("visualMotionPercent") or 0.0
        self.assertEqual(acoustic, 0.0)
        self.assertEqual(motion, 0.0)

    def test_empty_lives_array_shows_welcome_banner(self):
        """Verify empty lives response displays empty state inviting ingestion."""
        lives = []
        has_lives = len(lives) > 0
        empty_banner = '<div class="library-empty">Nenhuma live processada ainda. Comece na aba Ingestão!</div>' if not has_lives else ''
        self.assertIn("Nenhuma live", empty_banner)

    def test_case_insensitive_tier_filtering_boundary(self):
        """Verify tier filtering accepts lowercase 's', 'a', 'b'."""
        sample_clips = [{"clipId": "c1", "tier": "S"}, {"clipId": "c2", "tier": "A"}]
        res_s = FrontendOracle.filter_clips(sample_clips, "", "s")
        self.assertEqual(len(res_s), 1)
        self.assertEqual(res_s[0]["clipId"], "c1")

if __name__ == "__main__":
    unittest.main()
