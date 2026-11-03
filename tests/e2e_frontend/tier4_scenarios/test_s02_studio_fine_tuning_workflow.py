import unittest
from tests.e2e_frontend.common.contracts import (
    apply_nudge, validate_number_input_step, clamp_facecam_box,
    FACECAM_PRESETS, resolve_audio_routing, SUBTITLE_PRESETS
)
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestScenario02StudioFineTuningWorkflow(unittest.TestCase):
    """
    Tier 4 Scenario 2: Studio 9:16 Fine-Tuning.
    - Facecam alignment: Switches from top-left to top-right preset, adjusts width.
    - Karaoke preset switch: Changes from MrBeast to Neon with pop-in glow.
    - Live Sync audio calibration: Moves delay slider from 0s to +3.0s Live Sync preset.
    - Timeline nudge: Adjusts startSec +0.5s with valid numeric step='any'.
    Features: F02, F10, F11, F12, F13, F14.
    """

    def test_studio_fine_tuning_full_flow(self):
        # 1. Facecam Alignment
        fc_preset = FrontendOracle.get_facecam_preset("top-right")
        cx, cy, cw, ch = clamp_facecam_box(fc_preset["x"], fc_preset["y"], 0.35, 0.35)
        self.assertEqual(cx, 0.65)  # 1.0 - 0.35 clamped
        self.assertEqual(cw, 0.35)

        # 2. Karaoke Subtitle Preset Switch
        preset_neon = FrontendOracle.get_subtitle_preset("neon")
        self.assertEqual(preset_neon["highlightColor"], "#FF007F")
        self.assertEqual(preset_neon["fontFamily"], "Poppins")

        # 3. Live Sync Audio Calibration
        audio_sync = FrontendOracle.get_audio_sync_routing(3.0)
        self.assertTrue(audio_sync["useDelayNode"])
        self.assertEqual(audio_sync["offset"], 3.0)
        self.assertEqual(audio_sync["mode"], "web_audio_delay")

        # 4. Timeline Nudge & Input Validation
        start_sec = 4196.43
        self.assertTrue(validate_number_input_step(str(start_sec), "any"))
        nudged_start = apply_nudge(start_sec, 0.50)
        self.assertEqual(nudged_start, 4196.93)
        self.assertTrue(validate_number_input_step(str(nudged_start), "any"))

        # 5. Playhead calculation at current_time = 4205.0s
        pct = FrontendOracle.calculate_playhead_percent(4205.0, nudged_start, 4214.89)
        self.assertGreater(pct, 40.0)
        self.assertLess(pct, 60.0)

if __name__ == "__main__":
    unittest.main()
