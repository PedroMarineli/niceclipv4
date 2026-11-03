import unittest
from tests.e2e_frontend.common.test_oracle import FrontendOracle
from tests.e2e_frontend.common.contracts import clamp_facecam_box

class TestInteraction03FacecamDragAndCornerPresets(unittest.TestCase):
    """Tier 3 Interaction: Facecam Preset Selection Followed by Interactive Drag Adjustment."""

    def test_preset_selection_then_manual_nudge_drag(self):
        """Verify selecting top-right preset then dragging left by dx=-0.05 updates coordinates."""
        # 1. User clicks Top-Right preset
        preset = FrontendOracle.get_facecam_preset("top-right")
        self.assertEqual(preset["x"], 0.68)
        self.assertEqual(preset["y"], 0.02)

        # 2. User drags Facecam box 0.08 units left
        new_x = preset["x"] - 0.08
        cx, cy, cw, ch = clamp_facecam_box(new_x, preset["y"], preset["width"], preset["height"])
        self.assertEqual(cx, 0.60)
        self.assertEqual(cy, 0.02)
        self.assertEqual(cw, 0.30)
        self.assertEqual(ch, 0.30)

if __name__ == "__main__":
    unittest.main()
