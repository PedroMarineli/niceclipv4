import unittest
from tests.e2e.common.contracts import ClipData, ViralExplanation, validate_clip_data_contract
from tests.e2e.common.curator_harness import derive_viral_explanation

class TestInteraction04CuratorContractToStudioCards(unittest.TestCase):
    """Interaction: ViralExplanation Contract (F1, F2) -> Curator Scorer (F3) -> Studio Cards & Bars (F13, F14)."""

    def test_curator_output_matches_studio_card_rendering_expectations(self):
        # Curator derivation
        exp = derive_viral_explanation(
            rms_peak=0.90,
            max_stream_rms=1.00,
            motion_score=0.75,
            raw_transcript="amassei todo mundo clutch insano",
            climax_sec=135.0
        )
        clip = ClipData("clip_card_render_01", 120.0, 150.0, 89.0, exp)

        # JSON representation for frontend
        card_json = clip.to_dict(camel=True)
        valid, err = validate_clip_data_contract(card_json)
        self.assertTrue(valid)

        # Studio card UI consumer fields check
        self.assertIn("explanation", card_json)
        self.assertEqual(card_json["explanation"]["acousticEnergyPercent"], 90.0)
        self.assertEqual(card_json["explanation"]["visualMotionPercent"], 75.0)
        self.assertIn("clutch", card_json["explanation"]["speechTriggers"])
        self.assertIn("02:15", card_json["explanation"]["explanationSummary"])

if __name__ == "__main__":
    unittest.main()
