"""
Tier 5 Adversarial Test Suite - Studio Web AudioContext & Stepper Transitions.
Stress tests two-tier audio routing, unmute guarantees, slider boundaries, and 4-step stepper transitions.
"""

import unittest
from pathlib import Path
from tests.e2e.common.studio_harness import StudioAssetAnalyzer

class TestAdv06StudioAudioContextStepper(unittest.TestCase):
    """Stress testing Studio web assets for AudioContext routing and 4-step workflow."""

    def setUp(self):
        self.repo_root = Path(__file__).resolve().parent.parent.parent.parent
        self.web_dist = self.repo_root / "flutter-niceclip-studio" / "web_dist"
        self.analyzer = StudioAssetAnalyzer(self.web_dist)

    def test_adv_studio_two_tier_audio_routing_in_app_js(self):
        """Verify two-tier audio architecture in app.js: hardware passthrough when offset < 0.01s."""
        js_content = (self.web_dist / "app.js").read_text(encoding="utf-8")
        
        # Must contain ensureAudioContext and click resume
        self.assertIn("ensureAudioContext", js_content)
        self.assertIn("audioCtx.resume()", js_content)

        # Tier 1 check: < 0.01 offset does not route through delay node
        self.assertIn("Math.abs(studio.audioOffset || 0) < 0.01", js_content)

        # Tier 2 check: createMediaElementSource and createDelay
        self.assertIn("createMediaElementSource", js_content)
        self.assertIn("createDelay", js_content)

    def test_adv_studio_audio_slider_clamp_bounds(self):
        """Verify audio sync offset is strictly clamped to [-2.0, 6.0]."""
        js_content = (self.web_dist / "app.js").read_text(encoding="utf-8")
        self.assertIn("Math.max(-2.0, Math.min(6.0,", js_content)

    def test_adv_studio_video_element_crossorigin_anonymous(self):
        """Verify video elements in app.js have crossorigin='anonymous' for Web Audio API permissions."""
        js_content = (self.web_dist / "app.js").read_text(encoding="utf-8")
        self.assertIn('crossorigin="anonymous"', js_content)

    def test_adv_studio_stepper_four_steps_transition(self):
        """Verify stepper maps overview->1, library->2, studio->3, exports->4 and updates active/completed."""
        js_content = (self.web_dist / "app.js").read_text(encoding="utf-8")
        self.assertIn("STEP_MAP = { overview: 1, library: 2, studio: 3, exports: 4 }", js_content)
        self.assertIn("b.classList.add('active')", js_content)
        self.assertIn("b.classList.add('completed')", js_content)

    def test_adv_studio_explainability_bars_in_cards(self):
        """Verify acoustic, motion, and speech trigger DOM structures exist in card rendering."""
        js_content = (self.web_dist / "app.js").read_text(encoding="utf-8")
        self.assertIn("acoustic-bar", js_content)
        self.assertIn("motion-bar", js_content)
        self.assertIn("trigger-pills", js_content)
        self.assertIn("explanation-summary", js_content)
        self.assertIn("AcousticEnergyPercent", js_content)
        self.assertIn("VisualMotionPercent", js_content)
        self.assertIn("SpeechTriggers", js_content)
        self.assertIn("ExplanationSummary", js_content)

if __name__ == "__main__":
    unittest.main()
