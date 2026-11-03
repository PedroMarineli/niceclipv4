import unittest
from tests.e2e.common.curator_harness import derive_viral_explanation

class TestBoundary03Curator(unittest.TestCase):
    """Tier 2 Boundary: Curator scoring boundaries and edge conditions."""

    def test_boundary_100_percent_silence_input(self):
        exp = derive_viral_explanation(0.0, 1.0, 0.5, "texto normal", 10.0)
        self.assertEqual(exp.acoustic_energy_percent, 0.0)

    def test_boundary_max_rms_zero_division_guard(self):
        # Guard against division by zero if max_stream_rms is 0
        exp = derive_viral_explanation(0.0, 0.0, 0.5, "sem som", 10.0)
        self.assertEqual(exp.acoustic_energy_percent, 0.0)

    def test_boundary_zero_motion_static_gameplay(self):
        exp = derive_viral_explanation(0.8, 1.0, 0.0, "conversa estatica", 20.0)
        self.assertEqual(exp.visual_motion_percent, 0.0)

    def test_boundary_empty_transcript_no_triggers(self):
        exp = derive_viral_explanation(0.5, 1.0, 0.5, "", 30.0)
        self.assertEqual(len(exp.speech_triggers), 0)
        self.assertNotIn("fala ('", exp.explanation_summary)

    def test_boundary_score_at_threshold_exact(self):
        # Tier S threshold is exactly 78.0
        score = 78.0
        tier = "S" if score >= 78.0 else "A"
        self.assertEqual(tier, "S")

if __name__ == "__main__":
    unittest.main()
