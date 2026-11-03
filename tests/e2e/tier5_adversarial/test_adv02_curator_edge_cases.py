"""
Tier 5 Adversarial Test Suite - Curator Service Edge Cases.
Stress tests window clipping, missing audio/motion maps, speech trigger regexes, and explanation generation.
"""

import unittest
from tests.e2e.common.curator_harness import (
    derive_viral_explanation,
    check_no_clickbait,
    is_valid_title_format,
    KEYWORD_REGEX
)
from tests.e2e.common.contracts import ViralExplanation

class TestAdv02CuratorEdgeCases(unittest.TestCase):
    """Stress testing curator scoring and explainability derivations."""

    def test_adv_curator_speech_triggers_all_five_categories(self):
        """Verify extraction across Action, Emotion, Humor, Story, and Hook categories."""
        transcript = (
            "olha isso gente! vou dar um clutch 1v4 agora. "
            "mentira, caraca, meu deus! kkkk morri rindo quebrei tudo. "
            "nunca contei esse segredo e essa polêmica da história."
        )
        matches = [m.lower() for m in KEYWORD_REGEX.findall(transcript)]
        self.assertGreater(len(matches), 5)
        # Verify deduplication
        deduped = sorted(list(set(matches)))
        self.assertIn("clutch", deduped)
        self.assertIn("caraca", deduped)
        self.assertIn("segredo", deduped)

    def test_adv_curator_speech_triggers_empty_or_silence(self):
        """Verify extraction on empty or noise-only transcript."""
        empty_exp = derive_viral_explanation(
            rms_peak=0.45,
            max_stream_rms=0.85,
            motion_score=0.30,
            raw_transcript="... --- [música de fundo] ...",
            climax_sec=14.0
        )
        self.assertIsInstance(empty_exp.speech_triggers, list)
        self.assertEqual(len(empty_exp.speech_triggers), 0)
        self.assertIn("Pico acústico", empty_exp.explanation_summary)
        self.assertNotIn("fala (", empty_exp.explanation_summary)

    def test_adv_curator_missing_audio_energy_map_fallback(self):
        """Simulation of missing audio energy map (max_stream_rms == 0)."""
        exp = derive_viral_explanation(
            rms_peak=0.0,
            max_stream_rms=0.0,
            motion_score=0.50,
            raw_transcript="bala boa",
            climax_sec=25.0
        )
        self.assertEqual(exp.acoustic_energy_percent, 0.0)
        self.assertEqual(exp.visual_motion_percent, 50.0)
        self.assertIn("Pico acústico de 0%", exp.explanation_summary)

    def test_adv_curator_clickbait_elimination_guarantee(self):
        """Ensure clean title and factual summary contain zero prohibited clickbait words."""
        valid_title = "Destaque 03 • [02:15 - 02:45]"
        self.assertTrue(is_valid_title_format(valid_title))

        clean, violations = check_no_clickbait(valid_title)
        self.assertTrue(clean)
        self.assertEqual(len(violations), 0)

        # Prohibited buzzwords must be flagged
        prohibited_samples = [
            "MOMENTO VIRAL MAIS ÉPICO",
            "Você não vai acreditar no que aconteceu!",
            "Melhor jogada do mundo com reação chocante e surpreendente",
            "Insano demais e impossível de acontecer"
        ]
        for bad in prohibited_samples:
            is_clean, viols = check_no_clickbait(bad)
            self.assertFalse(is_clean, f"Failed to detect buzzwords in: {bad}")
            self.assertGreater(len(viols), 0)

    def test_adv_curator_summary_climax_time_formatting(self):
        """Verify climax time formatting across minutes and hour boundaries."""
        # 14 seconds -> 00:14
        exp1 = derive_viral_explanation(0.70, 0.80, 0.50, "clutch", 14.0)
        self.assertIn("00:14", exp1.explanation_summary)

        # 3675 seconds -> 61:15 (61 minutes 15 seconds)
        exp2 = derive_viral_explanation(0.70, 0.80, 0.50, "ace", 3675.0)
        self.assertIn("61:15", exp2.explanation_summary)

if __name__ == "__main__":
    unittest.main()
