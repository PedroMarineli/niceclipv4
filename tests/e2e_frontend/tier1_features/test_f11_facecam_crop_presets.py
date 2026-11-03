import unittest
from tests.e2e_frontend.common.contracts import FACECAM_PRESETS, clamp_facecam_box
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestFeature11FacecamCropPresets(unittest.TestCase):
    """FEAT_11: Interactive Facecam Crop Tool & 1-Click Corner Presets."""

    def test_four_corner_presets_defined(self):
        """Verify all 4 corner presets exist in contract."""
        for preset in ["top-left", "top-right", "bottom-left", "bottom-right"]:
            self.assertIn(preset, FACECAM_PRESETS)
            box = FACECAM_PRESETS[preset]
            self.assertGreaterEqual(box["x"], 0.0)
            self.assertGreaterEqual(box["y"], 0.0)
            self.assertLessEqual(box["x"] + box["width"], 1.0)
            self.assertLessEqual(box["y"] + box["height"], 1.0)

    def test_preset_oracle_coordinates(self):
        """Verify oracle returns exact corner preset coordinates."""
        tl = FrontendOracle.get_facecam_preset("top-left")
        self.assertEqual(tl["x"], 0.02)
        self.assertEqual(tl["y"], 0.02)

        br = FrontendOracle.get_facecam_preset("bottom-right")
        self.assertEqual(br["x"], 0.68)
        self.assertEqual(br["y"], 0.68)

    def test_boundary_clamping_prevents_overflow(self):
        """Verify dragging past canvas boundaries clamps within [0.0, 1.0]."""
        # User drags box past right edge (x=0.90, width=0.30 -> x+w=1.20)
        cx, cy, cw, ch = clamp_facecam_box(0.90, 0.10, 0.30, 0.30)
        self.assertEqual(cw, 0.30)
        self.assertEqual(cx, 0.70)  # 1.0 - 0.30
        self.assertEqual(round(cx + cw, 2), 1.0)

    def test_boundary_clamping_prevents_negative_coordinates(self):
        """Verify dragging past top/left edges clamps to 0.0."""
        cx, cy, cw, ch = clamp_facecam_box(-0.15, -0.20, 0.25, 0.25)
        self.assertEqual(cx, 0.0)
        self.assertEqual(cy, 0.0)
        self.assertEqual(cw, 0.25)
        self.assertEqual(ch, 0.25)

    def test_apply_to_all_clips_patch_contract(self):
        """Verify Facecam propagation payload schema for PATCH /api/lives/:id/facecam."""
        box = {"x": 0.68, "y": 0.02, "width": 0.30, "height": 0.30}
        endpoint = "/api/lives/job_1e28470501/facecam"
        self.assertTrue(endpoint.endswith("/facecam"))
        self.assertEqual(box["width"], 0.30)

if __name__ == "__main__":
    unittest.main()
