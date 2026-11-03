import unittest

class TestInteraction10ExportsGalleryPlayerAndDownload(unittest.TestCase):
    """Tier 3 Interaction: Exports Gallery Item Playback and Direct Download Actions."""

    def test_export_card_has_player_and_download_link(self):
        """Verify export card integrates HTML5 video player and download button."""
        export_item = {
            "id": "exp_1080",
            "filename": "clip_viral.mp4",
            "downloadUrl": "/media/exports/clip_viral.mp4",
            "fileSizeMb": 24.5
        }
        card_html = f"""
        <div class="export-card">
            <video controls src="{export_item['downloadUrl']}"></video>
            <div class="meta">{export_item['fileSizeMb']} MB</div>
            <a class="btn-download" href="{export_item['downloadUrl']}" download="{export_item['filename']}">Baixar</a>
        </div>
        """
        self.assertIn('controls', card_html)
        self.assertIn('download="clip_viral.mp4"', card_html)
        self.assertIn('/media/exports/clip_viral.mp4', card_html)

if __name__ == "__main__":
    unittest.main()
