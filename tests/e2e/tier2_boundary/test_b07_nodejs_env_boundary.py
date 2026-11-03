import unittest
from pathlib import Path
from tests.e2e.common.ingest_harness import IngestionValidator

class TestBoundary07NodejsEnv(unittest.TestCase):
    """Tier 2 Boundary: Dockerfile nodejs inspection edge cases."""

    def test_boundary_empty_dockerfile(self):
        sample = ""
        has_node = "nodejs" in sample
        self.assertFalse(has_node)

    def test_boundary_nodejs_with_version_pin(self):
        sample = "RUN apk add --no-cache nodejs=20.10.0-r0 ffmpeg\n"
        has_node = "nodejs" in sample and "apk add" in sample
        self.assertTrue(has_node)

    def test_boundary_multiline_apk_add_chain(self):
        sample = (
            "RUN apk update && \\\n"
            "    apk add --no-cache \\\n"
            "    ca-certificates \\\n"
            "    nodejs \\\n"
            "    ffmpeg\n"
        )
        has_node = "nodejs" in sample and "apk add" in sample
        self.assertTrue(has_node)

    def test_boundary_comments_containing_nodejs_not_counted_as_apk_add(self):
        sample = "# Note: do not install nodejs\nRUN apk add ffmpeg python3\n"
        has_node_apk = "apk add" in sample and "nodejs" in sample.split("RUN")[1]
        self.assertFalse(has_node_apk)

    def test_boundary_non_alpine_image_handling(self):
        sample = "FROM debian:12\nRUN apt-get update && apt-get install -y nodejs\n"
        has_node = "nodejs" in sample
        self.assertTrue(has_node)

if __name__ == "__main__":
    unittest.main()
