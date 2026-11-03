import unittest
from tests.e2e.common.render_harness import RenderEngineSimulator

class TestBoundary18FFmpegFilter(unittest.TestCase):
    """Tier 2 Boundary: FFmpeg audio filter edge cases."""

    def test_boundary_sub_millisecond_offset_threshold(self):
        # 0.004s is < 0.005s, so no filter
        filters = RenderEngineSimulator.build_audio_filter_chain(0.004, normalize=False)
        self.assertEqual(len(filters), 0)

    def test_boundary_exact_5ms_boundary_condition(self):
        # Exactly 0.005s is the threshold
        filters = RenderEngineSimulator.build_audio_filter_chain(0.005, normalize=False)
        self.assertEqual(len(filters), 0)

    def test_boundary_large_negative_offset_trim(self):
        filters = RenderEngineSimulator.build_audio_filter_chain(-5.500, normalize=False)
        self.assertEqual(len(filters), 1)
        self.assertIn("atrim=start=5.500", filters[0])
        self.assertIn("apad", filters[0])

    def test_boundary_large_positive_offset_delay(self):
        filters = RenderEngineSimulator.build_audio_filter_chain(10.000, normalize=False)
        self.assertEqual(len(filters), 1)
        self.assertEqual(filters[0], "adelay=10000:all=1")

    def test_boundary_offset_with_audio_normalize_disabled(self):
        filters = RenderEngineSimulator.build_audio_filter_chain(0.200, normalize=False)
        self.assertEqual(len(filters), 1)
        self.assertNotIn("loudnorm", filters[0])

if __name__ == "__main__":
    unittest.main()
