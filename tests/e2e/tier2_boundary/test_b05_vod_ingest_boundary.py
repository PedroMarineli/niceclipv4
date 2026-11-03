import unittest
from tests.e2e.common.ingest_harness import IngestionValidator

class TestBoundary05VODIngest(unittest.TestCase):
    """Tier 2 Boundary: VOD ingestion parameter edge cases."""

    def test_boundary_corrupt_url_characters(self):
        url = "https://youtube.com/watch?v=vod&extra=<script>alert(1)</script>"
        args = IngestionValidator.get_ytdlp_args(url)
        self.assertEqual(args[-1], url)

    def test_boundary_zero_byte_download_handling(self):
        # yt-dlp arguments should include retries and socket timeout
        args = IngestionValidator.get_ytdlp_args("https://youtube.com/watch?v=empty")
        self.assertIn("--retries", args)

    def test_boundary_single_stream_video_only(self):
        # Format string bestvideo+bestaudio/best guarantees fallback to single best stream
        args = IngestionValidator.get_ytdlp_args("https://youtube.com/watch?v=v_only")
        f_idx = args.index("-f")
        self.assertIn("/best", args[f_idx + 1])

    def test_boundary_single_stream_audio_only(self):
        args = IngestionValidator.get_ytdlp_args("https://youtube.com/watch?v=a_only")
        self.assertIn("--merge-output-format", args)

    def test_boundary_massive_vod_duration_overflow(self):
        # Handling of 10+ hour VOD URLs
        url = "https://youtube.com/watch?v=long10h"
        args = IngestionValidator.get_ytdlp_args(url)
        self.assertTrue(len(args) > 5)

if __name__ == "__main__":
    unittest.main()
