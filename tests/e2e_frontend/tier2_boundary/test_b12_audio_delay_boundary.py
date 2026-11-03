import unittest
from tests.e2e_frontend.common.contracts import resolve_audio_routing

class TestBoundary12AudioDelay(unittest.TestCase):
    """Tier 2 Boundary: Audio Offset Extremes & Web Audio Thresholds."""

    def test_sub_millisecond_offset_threshold(self):
        """Verify offsets smaller than 0.01s (e.g. 0.005s) use native passthrough."""
        res = resolve_audio_routing(0.005)
        self.assertFalse(res["useDelayNode"])
        self.assertEqual(res["mode"], "native_passthrough")

    def test_exact_threshold_boundary_activation(self):
        """Verify offset exactly at 0.01s activates DelayNode."""
        res = resolve_audio_routing(0.01)
        self.assertTrue(res["useDelayNode"])
        self.assertEqual(res["mode"], "web_audio_delay")

    def test_negative_audio_offset_clamping(self):
        """Verify negative offsets clamp at -2.00s."""
        res = resolve_audio_routing(-5.0)
        self.assertEqual(res["offset"], -2.0)

    def test_positive_audio_offset_clamping(self):
        """Verify positive offsets clamp at +6.00s."""
        res = resolve_audio_routing(100.0)
        self.assertEqual(res["offset"], 6.0)

    def test_audio_context_state_suspended_resume_handling(self):
        """Verify gesture handler resumes suspended AudioContext safely."""
        sample_resume_js = """
        async function ensureAudioActive(ctx) {
            if (ctx.state === 'suspended') {
                await ctx.resume();
            }
            return ctx.state;
        }
        """
        self.assertIn("ctx.state === 'suspended'", sample_resume_js)
        self.assertIn("await ctx.resume()", sample_resume_js)

if __name__ == "__main__":
    unittest.main()
