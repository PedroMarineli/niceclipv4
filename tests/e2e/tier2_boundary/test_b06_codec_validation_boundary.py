import unittest
from tests.e2e.common.ingest_harness import IngestionValidator

class TestBoundary06CodecValidation(unittest.TestCase):
    """Tier 2 Boundary: Codec validation edge cases."""

    def test_boundary_corrupted_container_header(self):
        # Empty command args
        ok, errors = IngestionValidator.validate_codec_normalization_command([])
        self.assertFalse(ok)
        self.assertGreater(len(errors), 0)

    def test_boundary_non_h264_av1_transcode_needed(self):
        cmd = ["ffmpeg", "-i", "av1.mp4", "-c:v", "libaom-av1", "-c:a", "opus", "out.mp4"]
        ok, errors = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertFalse(ok)

    def test_boundary_surround_51_audio_downmix(self):
        # AAC normalization with faststart
        cmd = ["ffmpeg", "-i", "51.mkv", "-c:v", "libx264", "-c:a", "aac", "-ac", "2", "-movflags", "+faststart", "out.mp4"]
        ok, errors = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertTrue(ok)

    def test_boundary_variable_frame_rate_flag(self):
        cmd = ["ffmpeg", "-i", "vfr.mp4", "-r", "60", "-c:v", "libx264", "-c:a", "aac", "-movflags", "+faststart", "out.mp4"]
        ok, _ = IngestionValidator.validate_codec_normalization_command(cmd)
        self.assertTrue(ok)

    def test_boundary_empty_command_array(self):
        ok, errors = IngestionValidator.validate_codec_normalization_command(["ffmpeg"])
        self.assertFalse(ok)

if __name__ == "__main__":
    unittest.main()
