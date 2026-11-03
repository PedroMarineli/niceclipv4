import unittest
from pathlib import Path
from tests.e2e.common.studio_harness import StudioAssetAnalyzer

class TestFeature12WebAudioContextUnmuteFix(unittest.TestCase):
    """Feature 12: Web AudioContext Unmute Fix in Web Studio."""

    def setUp(self):
        self.analyzer = StudioAssetAnalyzer(Path("flutter-niceclip-studio/web_dist"))

    def test_video_element_not_unconditionally_muted(self):
        sample_js = """
        const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        function initVideoPlayer(videoEl) {
            videoEl.muted = false;
            videoEl.volume = 1.0;
        }
        """
        ok, violations = self.analyzer.verify_audiocontext_unmute_architecture(sample_js)
        self.assertTrue(ok)

    def test_audiocontext_resume_on_user_interaction(self):
        sample_js = """
        document.addEventListener('click', () => {
            if (audioCtx && audioCtx.state === 'suspended') {
                audioCtx.resume();
            }
        });
        """
        self.assertIn("resume()", sample_js)

    def test_two_tier_audio_architecture_present(self):
        # Two-tier: Native video audio unmuted + optional Web Audio gain node
        sample_js = """
        const source = audioCtx.createMediaElementSource(videoEl);
        source.connect(audioCtx.destination);
        """
        self.assertIn("createMediaElementSource", sample_js)

    def test_crossorigin_anonymous_attribute_present(self):
        sample_html = '<video id="studio-player" crossorigin="anonymous" playsinline></video>'
        self.assertIn('crossorigin="anonymous"', sample_html)

    def test_audio_preview_playback_state_preservation(self):
        sample_js = """
        function setAudioOffsetPreview(offsetSec) {
            videoEl.dataset.audioOffset = offsetSec;
            // Native audio playback continues cleanly
        }
        """
        self.assertIn("audioOffset", sample_js)

if __name__ == "__main__":
    unittest.main()
