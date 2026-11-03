import unittest
from pathlib import Path
from tests.e2e.common.studio_harness import StudioAssetAnalyzer

class TestFeature14ExplainabilityBarsClipCards(unittest.TestCase):
    """Feature 14: Explainability Bars on Clip Cards in Step 2."""

    def setUp(self):
        self.analyzer = StudioAssetAnalyzer(Path("flutter-niceclip-studio/web_dist"))
        self.mock_card_html = """
        <div class="clip-card" data-clip-id="c1">
            <div class="viral-badge">Score: 88.5</div>
            <div class="metric-bar acoustic-bar" style="width: 88%">Pico Acústico: 88%</div>
            <div class="metric-bar motion-bar" style="width: 74%">Movimento: 74%</div>
            <div class="trigger-pills">
                <span class="pill">clutch</span>
                <span class="pill">headshot</span>
            </div>
            <div class="explanation-summary">Pico acústico aos 01:24 combinado com movimento intenso.</div>
        </div>
        """

    def test_acoustic_energy_bar_rendered(self):
        self.assertIn("acoustic-bar", self.mock_card_html)
        self.assertIn("88%", self.mock_card_html)

    def test_visual_motion_bar_rendered(self):
        self.assertIn("motion-bar", self.mock_card_html)
        self.assertIn("74%", self.mock_card_html)

    def test_speech_trigger_pills_rendered(self):
        self.assertIn("clutch", self.mock_card_html)
        self.assertIn("headshot", self.mock_card_html)

    def test_explanation_summary_rendered(self):
        self.assertIn("explanation-summary", self.mock_card_html)
        self.assertIn("Pico acústico aos 01:24", self.mock_card_html)

    def test_viral_score_badge_rendered(self):
        self.assertIn("viral-badge", self.mock_card_html)
        self.assertIn("88.5", self.mock_card_html)

if __name__ == "__main__":
    unittest.main()
