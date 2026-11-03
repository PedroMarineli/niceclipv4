import unittest
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestInteraction14AudioSyncSliderNegativeTrimAndPad(unittest.TestCase):
    """Interaction: Negative audio offset slider (F16) -> FFmpeg atrim and apad filter sequence (F18)."""

    def test_negative_offset_generates_atrim_and_apad(self):
        offset = -0.450  # Audio delayed by 450ms in source, so we trim audio to advance it
        filters = RenderEngineSimulator.build_audio_filter_chain(offset, normalize=True)
        
        self.assertIn("atrim=start=0.450", filters[0])
        self.assertIn("asetpts=PTS-STARTPTS", filters[0])
        self.assertIn("apad", filters[0])
        self.assertIn("loudnorm", filters[1])

if __name__ == "__main__":
    unittest.main()
