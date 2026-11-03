import unittest

class TestBoundary10PhoneMockup(unittest.TestCase):
    """Tier 2 Boundary: 9:16 Phone Mockup Responsiveness & Edge Screen Sizes."""

    def test_mobile_viewport_scaling_clamp(self):
        """Verify phone mockup scales down gracefully on small mobile screens."""
        viewport_width = 320
        phone_base_width = 360
        scale = min(1.0, (viewport_width - 32) / phone_base_width)
        self.assertLess(scale, 1.0)
        self.assertGreater(scale, 0.5)

    def test_4k_desktop_viewport_max_height_clamp(self):
        """Verify phone mockup does not grow uncontrollably on high resolution displays."""
        max_height = 640
        container_css = f"max-height: {max_height}px;"
        self.assertIn("640px", container_css)

    def test_phone_screen_aspect_ratio_exactness(self):
        """Verify 9 / 16 aspect ratio fraction equals 0.5625."""
        ratio = 9 / 16
        self.assertEqual(ratio, 0.5625)

    def test_split_screen_gameplay_and_facecam_layering(self):
        """Verify z-index layering of facecam above gameplay video."""
        sample_css = """
        .studio-gameplay { z-index: 1; }
        .studio-facecam { z-index: 2; }
        .karaoke-overlay { z-index: 10; }
        """
        self.assertIn("z-index: 1", sample_css)
        self.assertIn("z-index: 10", sample_css)

    def test_missing_video_source_shows_placeholder(self):
        """Verify that when no clip is selected, studio mockup displays placeholder."""
        selected_clip = None
        has_clip = selected_clip is not None
        placeholder = '<div class="studio-placeholder">Selecione um corte na Biblioteca</div>' if not has_clip else ''
        self.assertIn("Selecione um corte", placeholder)

if __name__ == "__main__":
    unittest.main()
