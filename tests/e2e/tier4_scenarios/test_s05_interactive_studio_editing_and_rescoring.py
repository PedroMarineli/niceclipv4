import unittest
from tests.e2e.common.contracts import ClipData, ViralExplanation, validate_clip_data_contract
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestScenario05InteractiveStudioEditingAndRescoring(unittest.TestCase):
    """
    Scenario 5: Interactive Studio Editing and Audio Tuning Workflow.
    - Creator reviews clip in Step 2.
    - In Step 3, detects slight audio desync and adjusts slider to -0.20s.
    - Customizes subtitle font to Montserrat.
    - Exports 1080x1920 MP4 with synced audio and subtitles.
    """

    def test_interactive_studio_editing_and_render_dispatch(self):
        # 1. Clip in Step 2
        exp = ViralExplanation(82.0, 75.0, ["boa"], "Boa jogada")
        clip = ClipData("clip_edit_01", 30.0, 60.0, 85.0, exp)
        self.assertEqual(clip.audio_offset_sec, 0.0)

        # 2. Studio Step 3 user tweaks: audioOffsetSec = -0.20s
        clip.audio_offset_sec = -0.20
        d = clip.to_dict(camel=True)
        valid, _ = validate_clip_data_contract(d)
        self.assertTrue(valid)
        self.assertEqual(d["audioOffsetSec"], -0.20)

        # 3. Render parameters dispatch
        filters = RenderEngineSimulator.build_audio_filter_chain(clip.audio_offset_sec, normalize=True)
        self.assertEqual(filters[0], "atrim=start=0.200,asetpts=PTS-STARTPTS,apad")
        self.assertEqual(filters[1], "loudnorm=I=-14:TP=-1.5:LRA=11")

if __name__ == "__main__":
    unittest.main()
