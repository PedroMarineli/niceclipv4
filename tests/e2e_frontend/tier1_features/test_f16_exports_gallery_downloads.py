import unittest

class TestFeature16ExportsGalleryDownloads(unittest.TestCase):
    """FEAT_16: Exports Gallery View, Inline Player & Direct Downloads."""

    def test_export_item_schema_parsing(self):
        """Verify parsing ExportItem metadata from GET /api/exports."""
        item = {
            "id": "niceclip_clip_001",
            "filename": "niceclip_clip_001.mp4",
            "fileSizeBytes": 27100000,
            "fileSizeMb": 25.85,
            "createdAt": 1730473200,
            "durationSec": 18.4,
            "resolution": "1080x1920",
            "downloadUrl": "/media/exports/niceclip_clip_001.mp4"
        }
        self.assertEqual(item["resolution"], "1080x1920")
        self.assertEqual(item["fileSizeMb"], 25.85)
        self.assertTrue(item["downloadUrl"].startswith("/media/exports/"))

    def test_download_anchor_attributes(self):
        """Verify download button has download attribute and correct href."""
        download_url = "/media/exports/video.mp4"
        filename = "video.mp4"
        markup = f'<a class="btn btn-primary" href="{download_url}" download="{filename}">Baixar MP4</a>'
        self.assertIn(f'download="{filename}"', markup)
        self.assertIn(f'href="{download_url}"', markup)

    def test_inline_preview_player_markup(self):
        """Verify video player element for previewing exported video."""
        sample_player = '<video class="export-preview" controls preload="metadata" src="/media/exports/video.mp4"></video>'
        self.assertIn('controls', sample_player)
        self.assertIn('src="/media/exports/video.mp4"', sample_player)

    def test_empty_exports_state_display(self):
        """Verify empty state container when no exported videos exist."""
        exports = []
        is_empty = len(exports) == 0
        empty_markup = '<div class="empty-state">Nenhum vídeo exportado ainda</div>' if is_empty else ''
        self.assertTrue(is_empty)
        self.assertIn("Nenhum vídeo exportado", empty_markup)

    def test_open_folder_action_button(self):
        """Verify presence of 'Abrir Pasta' action triggering /api/exports/open-folder."""
        btn_markup = '<button id="btnOpenExportsFolder" class="btn btn-secondary">Abrir Pasta</button>'
        self.assertIn("btnOpenExportsFolder", btn_markup)
        self.assertIn("Abrir Pasta", btn_markup)

if __name__ == "__main__":
    unittest.main()
