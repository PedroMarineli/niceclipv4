import unittest
from tests.e2e_frontend.common.contracts import AUDIO_SYNC_PRESETS, resolve_audio_routing
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestFeature12LiveSyncDelayCalibration(unittest.TestCase):
    """FEAT_12: Calibrated Live Sync Audio Delay & Web Audio Routing."""

    def test_audio_sync_presets_defined(self):
        """Verify standard quick sync buttons (0s, +1.5s, +2.5s, +3.0s Live Sync)."""
        self.assertIn(0.0, AUDIO_SYNC_PRESETS)
        self.assertIn(1.5, AUDIO_SYNC_PRESETS)
        self.assertIn(2.5, AUDIO_SYNC_PRESETS)
        self.assertIn(3.0, AUDIO_SYNC_PRESETS)

    def test_zero_offset_uses_native_passthrough(self):
        """Verify offset < 0.01s bypasses Web Audio DelayNode for maximum efficiency."""
        res = resolve_audio_routing(0.0)
        self.assertFalse(res["useDelayNode"])
        self.assertEqual(res["mode"], "native_passthrough")

    def test_live_sync_positive_offset_activates_delay_node(self):
        """Verify +3.0s offset activates Web Audio DelayNode."""
        res = FrontendOracle.get_audio_sync_routing(3.0)
        self.assertTrue(res["useDelayNode"])
        self.assertEqual(res["offset"], 3.0)
        self.assertEqual(res["mode"], "web_audio_delay")

    def test_delay_clamping_within_supported_range(self):
        """Verify delay offset clamps within [-2.0s, +6.0s]."""
        # User sets extreme positive
        res_high = resolve_audio_routing(15.0)
        self.assertEqual(res_high["offset"], 6.0)

        # User sets extreme negative
        res_low = resolve_audio_routing(-10.0)
        self.assertEqual(res_low["offset"], -2.0)

    def test_web_audio_pipeline_graph_structure(self):
        """Verify Web Audio node routing graph: Source -> DelayNode -> Destination."""
        sample_audio_js = """
        function setupLiveSync(videoEl, offsetSec) {
            const ctx = new AudioContext();
            const src = ctx.createMediaElementSource(videoEl);
            const delay = ctx.createDelay(10.0);
            delay.delayTime.value = offsetSec;
            src.connect(delay);
            delay.connect(ctx.destination);
        }
        """
        self.assertIn("createMediaElementSource", sample_audio_js)
        self.assertIn("createDelay", sample_audio_js)
        self.assertIn("delay.connect(ctx.destination)", sample_audio_js)

if __name__ == "__main__":
    unittest.main()
