"""
Tier 5 Adversarial Test Suite - Ingestion Service Resilience.
Stress tests active live stream rejection, codec validation, normalization parameters, and Dockerfile dependencies.
"""

import unittest
from pathlib import Path
from tests.e2e.common.ingest_harness import IngestionValidator

class TestAdv03IngestResilience(unittest.TestCase):
    """Stress testing video ingestion guards and codec validation."""

    def setUp(self):
        self.validator = IngestionValidator()
        self.repo_root = Path(__file__).resolve().parent.parent.parent.parent

    def test_adv_active_live_stream_rejection_matrix(self):
        """Matrix testing of various live stream metadata flags."""
        scenarios = [
            ({"is_live": True}, "https://youtube.com/watch?v=live1", False),
            ({"live_status": "is_live"}, "https://youtube.com/watch?v=live2", False),
            ({"live_status": "post_live", "is_live": False}, "https://youtube.com/watch?v=vod1", True),
            ({"is_live": False, "live_status": "was_live"}, "https://twitch.tv/videos/123456", True),
            ({}, "https://youtube.com/live/stream123", False),  # live URL path
        ]
        for meta, url, expected_accepted in scenarios:
            accepted, msg = self.validator.evaluate_url_target(url, meta)
            self.assertEqual(accepted, expected_accepted, f"Failed for {url} with meta {meta}")
            if not accepted:
                self.assertTrue("Live streams" in msg or "não são suportadas" in msg)

    def test_adv_codec_normalization_command_flags(self):
        """Verify strict codec normalization parameters (-c:v libx264, -c:a aac, +faststart)."""
        valid_cmd = [
            "ffmpeg", "-y", "-i", "input.mkv",
            "-c:v", "libx264", "-preset", "fast", "-crf", "20",
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", "output.mp4"
        ]
        ok, errors = self.validator.validate_codec_normalization_command(valid_cmd)
        self.assertTrue(ok)
        self.assertEqual(len(errors), 0)

        # Incomplete command missing +faststart and video codec
        bad_cmd = ["ffmpeg", "-y", "-i", "input.mkv", "-c:a", "aac", "output.mp4"]
        ok, errors = self.validator.validate_codec_normalization_command(bad_cmd)
        self.assertFalse(ok)
        self.assertIn("Video codec must be normalized to libx264 (H.264)", errors)
        self.assertIn("Must include -movflags +faststart for streaming/web playback", errors)

    def test_adv_ingest_dockerfile_nodejs_installed(self):
        """Empirically check go-niceclip-ingest/Dockerfile for nodejs dependency."""
        dockerfile_path = self.repo_root / "go-niceclip-ingest" / "Dockerfile"
        self.assertTrue(dockerfile_path.exists(), "Dockerfile must exist")
        has_node, msg = self.validator.check_dockerfile_nodejs(dockerfile_path)
        self.assertTrue(has_node, msg)

    def test_adv_ytdlp_bestvideo_bestaudio_flags(self):
        """Verify yt-dlp arguments enforce bestvideo+bestaudio format and timeout flags."""
        args = self.validator.get_ytdlp_args("https://youtube.com/watch?v=samplevod")
        self.assertIn("-f", args)
        idx = args.index("-f")
        self.assertEqual(args[idx + 1], "bestvideo+bestaudio/best")
        self.assertIn("--merge-output-format", args)
        idx_merge = args.index("--merge-output-format")
        self.assertEqual(args[idx_merge + 1], "mp4")
        self.assertIn("--socket-timeout", args)

if __name__ == "__main__":
    unittest.main()
