import unittest
from tests.e2e.common.contracts import ViralExplanation

class TestBoundary01ViralExplanation(unittest.TestCase):
    """Tier 2 Boundary: ViralExplanation edge cases and limits."""

    def test_boundary_zero_percent_metrics(self):
        exp = ViralExplanation(0.0, 0.0, [], "Sem energia ou movimento")
        self.assertEqual(exp.acoustic_energy_percent, 0.0)
        self.assertEqual(exp.visual_motion_percent, 0.0)
        self.assertEqual(len(exp.speech_triggers), 0)

    def test_boundary_100_percent_metrics(self):
        exp = ViralExplanation(100.0, 100.0, ["tudo"], "Energia máxima")
        self.assertEqual(exp.acoustic_energy_percent, 100.0)
        self.assertEqual(exp.visual_motion_percent, 100.0)

    def test_boundary_negative_values_clamped_to_zero(self):
        raw = {"acousticEnergyPercent": -99.9, "visualMotionPercent": -0.01, "speechTriggers": []}
        exp = ViralExplanation.from_dict(raw)
        self.assertEqual(exp.acoustic_energy_percent, 0.0)
        self.assertEqual(exp.visual_motion_percent, 0.0)

    def test_boundary_unicode_and_special_char_keywords(self):
        triggers = ["headshot🎯", "clütch", "gg!", "matou_123", ""]
        exp = ViralExplanation(50.0, 50.0, triggers, "Triggers especiais")
        self.assertEqual(len(exp.speech_triggers), 5)
        self.assertIn("headshot🎯", exp.speech_triggers)

    def test_boundary_extreme_text_length_summary(self):
        long_summary = "Momento épico " * 200
        exp = ViralExplanation(75.0, 60.0, ["clutch"], long_summary)
        self.assertGreater(len(exp.explanation_summary), 1000)

if __name__ == "__main__":
    unittest.main()
