import unittest
from tests.e2e.common.curator_harness import derive_viral_explanation, check_no_clickbait
from tests.e2e.common.contracts import ClipData

class TestScenario06ViralMomentTransparentJustificationAudit(unittest.TestCase):
    """
    Scenario 6: Transparent Justification Audit & Anti-Clickbait Compliance.
    - End-to-end verification that clip outputs present factual explainability
      and zero generic AI slop.
    """

    def test_transparent_justification_and_no_clickbait_audit(self):
        # 1. Generate explanation for clutch moment
        exp = derive_viral_explanation(
            rms_peak=0.89,
            max_stream_rms=0.98,
            motion_score=0.78,
            raw_transcript="meu deus ele deu o capa e sobrou 1v2 gg",
            climax_sec=215.0
        )

        clip = ClipData("clip_audit_01", 200.0, 230.0, 91.0, exp)

        # 2. Audit title, description, and explanation summary for absence of clickbait
        ok_title, v_title = check_no_clickbait(clip.metadata.title)
        self.assertTrue(ok_title, f"Clickbait in title: {v_title}")

        ok_desc, v_desc = check_no_clickbait(clip.metadata.description)
        self.assertTrue(ok_desc, f"Clickbait in description: {v_desc}")

        ok_summary, v_summary = check_no_clickbait(clip.explanation.explanation_summary)
        self.assertTrue(ok_summary, f"Clickbait in summary: {v_summary}")

        # 3. Audit presence of transparent metrics
        self.assertGreater(clip.explanation.acoustic_energy_percent, 80.0)
        self.assertGreater(clip.explanation.visual_motion_percent, 70.0)
        self.assertIn("capa", clip.explanation.speech_triggers)
        self.assertIn("03:35", clip.explanation.explanation_summary)

if __name__ == "__main__":
    unittest.main()
