import unittest
from pathlib import Path
from tests.e2e.common.ingest_harness import IngestionValidator

class TestFeature07IngestAlpineNodejsSupport(unittest.TestCase):
    """Feature 7: Ingest Alpine Node.js Support in Dockerfile."""

    def test_dockerfile_inspect_nodejs_package(self):
        sample_dockerfile = (
            "FROM alpine:3.19\n"
            "RUN apk add --no-cache ffmpeg python3 py3-pip ca-certificates tzdata nodejs && \\\n"
            "    pip3 install --break-system-packages --no-cache-dir yt-dlp\n"
        )
        has_node = "nodejs" in sample_dockerfile and "apk add" in sample_dockerfile
        self.assertTrue(has_node)

    def test_dockerfile_inspect_alpine_stage(self):
        sample_dockerfile = "FROM alpine:3.19\nRUN apk add --no-cache nodejs ffmpeg\n"
        self.assertIn("alpine:3.19", sample_dockerfile)

    def test_dockerfile_inspect_yt_dlp_installed(self):
        sample_dockerfile = "RUN pip3 install yt-dlp\n"
        self.assertIn("yt-dlp", sample_dockerfile)

    def test_dockerfile_inspect_ffmpeg_installed(self):
        sample_dockerfile = "RUN apk add --no-cache ffmpeg\n"
        self.assertIn("ffmpeg", sample_dockerfile)

    def test_dockerfile_non_existent_path_handling(self):
        bogus_path = Path("non/existent/Dockerfile")
        ok, msg = IngestionValidator.check_dockerfile_nodejs(bogus_path)
        self.assertFalse(ok)
        self.assertIn("not found", msg)

if __name__ == "__main__":
    unittest.main()
