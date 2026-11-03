import unittest
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestInteraction05LiveSyncSliderAndWebAudio(unittest.TestCase):
    """Tier 3 Interaction: Live Sync Audio Delay Slider Interacting with Web Audio DelayNode."""

    def test_slider_adjustment_updates_delay_node_time_value(self):
        """Verify adjusting audio delay slider from 0.0s to +2.50s routes through DelayNode."""
        # 1. At 0.0s: Native passthrough
        res_0 = FrontendOracle.get_audio_sync_routing(0.0)
        self.assertFalse(res_0["useDelayNode"])

        # 2. Slider dragged to +2.5s
        res_25 = FrontendOracle.get_audio_sync_routing(2.5)
        self.assertTrue(res_25["useDelayNode"])
        self.assertEqual(res_25["offset"], 2.50)

if __name__ == "__main__":
    unittest.main()
