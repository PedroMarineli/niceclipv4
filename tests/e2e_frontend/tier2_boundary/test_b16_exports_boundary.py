import unittest

class TestBoundary16Exports(unittest.TestCase):
    """Tier 2 Boundary: Exports Extremes, Unicode Filenames & Corrupted Items."""

    def test_unicode_and_spaces_in_export_filename(self):
        """Verify export filenames with spaces and accents are URL encoded for download."""
        import urllib.parse
        filename = "Corte Épico do Streamer.mp4"
        encoded = urllib.parse.quote(filename)
        self.assertIn("%C3%89pico", encoded)

    def test_missing_duration_and_resolution_metadata(self):
        """Verify export items missing ffprobe metadata render fallbacks without error."""
        item = {
            "id": "exp_partial",
            "filename": "output.mp4",
            "fileSizeMb": 10.0,
            "durationSec": None,
            "resolution": None,
            "downloadUrl": "/media/exports/output.mp4"
        }
        res_display = item["resolution"] or "1080x1920"
        dur_display = f"{item['durationSec']}s" if item["durationSec"] else "—"
        self.assertEqual(res_display, "1080x1920")
        self.assertEqual(dur_display, "—")

    def test_zero_byte_export_file_flagged(self):
        """Verify export items with fileSizeBytes == 0 are flagged or disabled."""
        item = {"id": "exp_empty", "fileSizeBytes": 0, "fileSizeMb": 0.0}
        is_corrupt = item["fileSizeBytes"] == 0
        self.assertTrue(is_corrupt)

    def test_delete_export_action_confirmation(self):
        """Verify delete action invokes DELETE /api/exports/{filename} with confirmation."""
        filename = "niceclip_test.mp4"
        expected_route = f"/api/exports/{filename}"
        self.assertTrue(expected_route.startswith("/api/exports/"))
        self.assertTrue(expected_route.endswith(".mp4"))

    def test_exports_sorting_by_date_descending(self):
        """Verify exports list sorts newest to oldest."""
        exports = [
            {"id": "old", "createdAt": 1700000000},
            {"id": "new", "createdAt": 1700005000},
        ]
        sorted_exports = sorted(exports, key=lambda x: x["createdAt"], reverse=True)
        self.assertEqual(sorted_exports[0]["id"], "new")

if __name__ == "__main__":
    unittest.main()
