import unittest
from tests.e2e.common.ingest_harness import IngestionValidator

class TestFeature06CodecCompatibilityValidation(unittest.TestCase):
    """Feature 6: Codec Compatibility Validation (H.264 + AAC + faststart)."""

    def test_normalization_video_codec_libx264(self):
        cmd = ["ffmpeg", "-i", "input.mkv", "-c:v", "libx264", "-c:a", "aac", "-movflags", "+faststart", "out.mp4"]
        ok, errors = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertTrue(ok)
        self.assertEqual(len(errors), 0)

    def test_normalization_audio_codec_aac(self):
        cmd = ["ffmpeg", "-i", "input.mp4", "-c:v", "libx264", "-c:a", "mp3", "-movflags", "+faststart", "out.mp4"]
        ok, errors = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertFalse(ok)
        self.assertTrue(any("aac" in e for e in errors))

    def test_normalization_movflags_faststart(self):
        cmd = ["ffmpeg", "-i", "input.mp4", "-c:v", "libx264", "-c:a", "aac", "out.mp4"]
        ok, errors = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertFalse(ok)
        self.assertTrue(any("faststart" in e for e in errors))

    def test_normalization_detects_non_compliant_codecs(self):
        cmd = ["ffmpeg", "-i", "input.webm", "-c:v", "libvpx-vp9", "-c:a", "opus", "out.webm"]
        ok, errors = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertFalse(ok)
        self.assertGreaterEqual(len(errors), 2)

    def test_normalization_ffmpeg_args_validity(self):
        cmd = ["ffmpeg", "-y", "-i", "in.mp4", "-c:v", "libx264", "-c:a", "aac", "-movflags", "+faststart", "out.mp4"]
        ok, _ = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertTrue(ok)

if __name__ == "__main__":
    unittest.main()
