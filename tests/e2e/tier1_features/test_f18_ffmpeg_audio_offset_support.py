import unittest
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestFeature18FFmpegAudioOffsetSupport(unittest.TestCase):
    """Feature 18: FFmpeg AudioOffsetSec Support (adelay & atrim)."""

    def test_adelay_filter_applied_for_positive_offset(self):
        filters = RenderEngineSimulator.build_audio_filter_chain(audio_offset_sec=0.250, normalize=False)
        self.assertEqual(len(filters), 1)
        self.assertEqual(filters[0], "adelay=250:all=1")

    def test_atrim_filter_applied_for_negative_offset(self):
        filters = RenderEngineSimulator.build_audio_filter_chain(audio_offset_sec=-0.150, normalize=False)
        self.assertEqual(len(filters), 1)
        self.assertEqual(filters[0], "atrim=start=0.150,asetpts=PTS-STARTPTS,apad")

    def test_no_filter_applied_for_zero_offset(self):
        filters = RenderEngineSimulator.build_audio_filter_chain(audio_offset_sec=0.000, normalize=False)
        self.assertEqual(len(filters), 0)

    def test_adelay_syntax_all_channels(self):
        filters = RenderEngineSimulator.build_audio_filter_chain(audio_offset_sec=1.200, normalize=False)
        self.assertIn(":all=1", filters[0])
        self.assertIn("1200", filters[0])

    def test_loudnorm_chained_after_offset_filter(self):
        filters = RenderEngineSimulator.build_audio_filter_chain(audio_offset_sec=0.300, normalize=True)
        self.assertEqual(len(filters), 2)
        self.assertEqual(filters[0], "adelay=300:all=1")
        self.assertIn("loudnorm=", filters[1])

if __name__ == "__main__":
    unittest.main()
