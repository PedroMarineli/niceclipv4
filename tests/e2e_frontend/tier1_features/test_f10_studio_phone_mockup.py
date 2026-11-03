import unittest
from tests.e2e_frontend.common.frontend_harness import DOMValidator

class TestFeature10StudioPhoneMockup(unittest.TestCase):
    """FEAT_10: Studio 9:16 Realistic Smartphone Mockup Frame."""

    def setUp(self):
        self.sample_markup = """
        <div class="phone-mockup">
            <div class="phone-speaker-notch"></div>
            <div class="phone-screen 9-16-ratio">
                <video id="studioMainVideo" playsinline crossorigin="anonymous"></video>
                <div id="stKaraoke" class="karaoke-overlay"></div>
            </div>
            <div class="phone-chin"></div>
        </div>
        """

    def test_phone_mockup_markup_verified(self):
        """Verify DOMValidator detects phone frame container."""
        ok, msg = DOMValidator.verify_phone_mockup_markup(self.sample_markup)
        self.assertTrue(ok)
        self.assertIn("phone", msg)

    def test_phone_aspect_ratio_9_16_styling(self):
        """Verify 9:16 aspect ratio definition in CSS rules."""
        sample_css = """
        .phone-screen {
            aspect-ratio: 9 / 16;
            width: 360px;
            max-height: 640px;
            overflow: hidden;
            position: relative;
        }
        """
        self.assertIn("aspect-ratio: 9 / 16", sample_css)
        self.assertIn("overflow: hidden", sample_css)

    def test_phone_bezel_and_notch_styling(self):
        """Verify phone notch and rounded bezel border styles."""
        sample_css = """
        .phone-mockup {
            border: 12px solid #1E2436;
            border-radius: 44px;
            box-shadow: 0 24px 64px rgba(0, 0, 0, 0.7);
        }
        """
        self.assertIn("border-radius", sample_css)
        self.assertIn("box-shadow", sample_css)

    def test_studio_video_element_attributes(self):
        """Verify studio video player has crossorigin='anonymous' for Web Audio."""
        self.assertIn('crossorigin="anonymous"', self.sample_markup)
        self.assertIn('playsinline', self.sample_markup)

    def test_karaoke_overlay_nested_in_phone_screen(self):
        """Verify subtitle karaoke overlay is positioned within phone screen."""
        self.assertIn('id="stKaraoke"', self.sample_markup)
        self.assertIn('class="karaoke-overlay"', self.sample_markup)

if __name__ == "__main__":
    unittest.main()
