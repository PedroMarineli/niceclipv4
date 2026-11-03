import unittest
from tests.e2e.common.curator_harness import (
    derive_viral_explanation,
    check_no_clickbait,
    is_valid_title_format
)

class TestFeature03CuratorTransparentExplainability(unittest.TestCase):
    """Feature 3: Curator Transparent Explainability & Clean Titles."""

    def test_derive_explanation_acoustic_calculation(self):
        exp = derive_viral_explanation(
            rms_peak=0.88,
            max_stream_rms=1.00,
            motion_score=0.74,
            raw_transcript="olha o clutch do cara",
            climax_sec=84.0
        )
        self.assertEqual(exp.acoustic_energy_percent, 88.0)
        self.assertIn("01:24", exp.explanation_summary)

    def test_derive_explanation_motion_calculation(self):
        exp = derive_viral_explanation(
            rms_peak=0.50,
            max_stream_rms=1.00,
            motion_score=0.825,
            raw_transcript="jogada normal",
            climax_sec=120.0
        )
        self.assertEqual(exp.visual_motion_percent, 82.5)

    def test_derive_explanation_keyword_triggers(self):
        exp = derive_viral_explanation(
            rms_peak=0.60,
            max_stream_rms=1.00,
            motion_score=0.50,
            raw_transcript="ele deu um capa insano e ganhou o 1v3 gg",
            climax_sec=45.0
        )
        self.assertIn("capa", exp.speech_triggers)
        self.assertIn("gg", exp.speech_triggers)
        self.assertIn("1v3", exp.speech_triggers)

    def test_clean_title_format_standard(self):
        valid_title = "Destaque 01 • [00:15 - 00:45]"
        invalid_title = "MOMENTO VIRAL DETECTADO 01!"
        self.assertTrue(is_valid_title_format(valid_title))
        self.assertFalse(is_valid_title_format(invalid_title))

    def test_curator_output_strictly_no_clickbait(self):
        clean_text = "Destaque 02 • [02:10 - 02:40] - Jogada com pico acústico e movimentação intensa."
        clickbait_text = "VOCÊ NÃO VAI ACREDITAR NA MELHOR JOGADA DO MUNDO CHOCANTE!"
        
        ok_clean, violations_clean = check_no_clickbait(clean_text)
        self.assertTrue(ok_clean)
        self.assertEqual(len(violations_clean), 0)

        ok_bad, violations_bad = check_no_clickbait(clickbait_text)
        self.assertFalse(ok_bad)
        self.assertGreater(len(violations_bad), 0)

if __name__ == "__main__":
    unittest.main()
