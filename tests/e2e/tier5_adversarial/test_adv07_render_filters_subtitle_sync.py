"""
Tier 5 Adversarial Test Suite - Render Worker Filter Chains & Subtitle Synchronization.
Stress tests adelay/atrim audio filters, loudnorm normalization, ASS subtitle sync, and BGR color conversion.
"""

import unittest
from tests.e2e.common.render_harness import RenderEngineSimulator
from tests.e2e.common.contracts import CaptionWord

def hex_to_ass_color(hex_str: str, alpha_byte: int = 0) -> str:
    """Reference implementation of SubStation Alpha BGR color conversion."""
    clean = hex_str.strip().lstrip("#")
    if len(clean) != 6:
        clean = "FFFFFF"
    r = clean[0:2]
    g = clean[2:4]
    b = clean[4:6]
    alpha = max(0, min(255, alpha_byte))
    return f"&H{alpha:02X}{b.upper()}{g.upper()}{r.upper()}"

class TestAdv07RenderFiltersSubtitleSync(unittest.TestCase):
    """Stress testing FFmpeg audio filter complex and ASS subtitle synchronization."""

    def test_adv_audio_filter_chain_delay_and_trim(self):
        """Stress testing positive delay (adelay:all=1) vs negative trim (atrim+apad)."""
        sim = RenderEngineSimulator()

        # Positive offset: +0.35s -> adelay=350:all=1
        f_pos = sim.build_audio_filter_chain(audio_offset_sec=0.35, normalize=False)
        self.assertEqual(f_pos, ["adelay=350:all=1"])

        # Negative offset: -0.20s -> atrim=start=0.200,asetpts=PTS-STARTPTS,apad
        f_neg = sim.build_audio_filter_chain(audio_offset_sec=-0.20, normalize=False)
        self.assertEqual(f_neg, ["atrim=start=0.200,asetpts=PTS-STARTPTS,apad"])

        # Sub-threshold offset: 0.003s (<= 0.005s) -> no filter
        f_zero = sim.build_audio_filter_chain(audio_offset_sec=0.003, normalize=False)
        self.assertEqual(f_zero, [])

        # Loudnorm appended when normalize=True
        f_norm = sim.build_audio_filter_chain(audio_offset_sec=0.50, normalize=True)
        self.assertEqual(f_norm, ["adelay=500:all=1", "loudnorm=I=-14:TP=-1.5:LRA=11"])

    def test_adv_subtitle_synchronization_pruning_and_clamping(self):
        """Words <= 0.04s pruned, start clamped to >= 0.0s."""
        sim = RenderEngineSimulator()
        words = [
            CaptionWord("primeiro", start=0.05, end=0.30),
            CaptionWord("ultrarapido", start=0.32, end=0.35),  # duration = 0.03s -> must be pruned!
            CaptionWord("segundo", start=0.40, end=0.90),
        ]
        
        # Test negative offset that pushes start below 0.0s
        synced = sim.synchronize_caption_words(words, audio_offset_sec=-0.10)
        
        # Pruning check: 'ultrarapido' pruned because duration <= 0.04s
        texts = [w.text for w in synced]
        self.assertIn("primeiro", texts)
        self.assertNotIn("ultrarapido", texts)
        self.assertIn("segundo", texts)

        # Clamping check: 'primeiro' original start 0.05 - 0.10 = -0.05 -> clamped to 0.0
        self.assertEqual(synced[0].start, 0.0)

    def test_adv_hex_to_ass_color_bgr_inversion(self):
        """SubStation Alpha requires BGR '&H00BBGGRR' order instead of RGB."""
        # White: #FFFFFF -> &H00FFFFFF
        self.assertEqual(hex_to_ass_color("#FFFFFF"), "&H00FFFFFF")

        # Yellow: #FFE600 (R=FF, G=E6, B=00) -> BGR: 00, E6, FF -> &H0000E6FF
        self.assertEqual(hex_to_ass_color("#FFE600"), "&H0000E6FF")

        # Cyan: #00E5FF (R=00, G=E5, B=FF) -> BGR: FF, E5, 00 -> &H00FFE500
        self.assertEqual(hex_to_ass_color("#00E5FF"), "&H00FFE500")

        # Invalid/empty hex falls back to &H00FFFFFF
        self.assertEqual(hex_to_ass_color("invalid"), "&H00FFFFFF")

    def test_adv_encoder_selection_matrix(self):
        """Encoder fallback from h264_nvenc to libx264 when GPU is unavailable."""
        sim = RenderEngineSimulator()

        # nvenc available:
        self.assertEqual(sim.select_encoder("h264_nvenc", nvenc_available=True), "h264_nvenc")
        self.assertEqual(sim.select_encoder("auto", nvenc_available=True), "h264_nvenc")

        # nvenc NOT available -> Fallback to libx264
        self.assertEqual(sim.select_encoder("h264_nvenc", nvenc_available=False), "libx264")
        self.assertEqual(sim.select_encoder("auto", nvenc_available=False), "libx264")
        self.assertEqual(sim.select_encoder("libx264", nvenc_available=True), "libx264")

if __name__ == "__main__":
    unittest.main()
