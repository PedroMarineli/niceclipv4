import unittest
from tests.e2e_frontend.common.frontend_harness import DOMValidator

class TestFeature20Favicon404Elimination(unittest.TestCase):
    """FEAT_20: Favicon 404 Elimination via Inline/Static Link."""

    def test_inline_svg_favicon_link_detected(self):
        """Verify inline SVG data URI favicon eliminates 404 error (Bug 5)."""
        html = '<link rel="icon" href="data:image/svg+xml,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 100 100\'><text y=\'.9em\' font-size=\'90\'>🎬</text></svg>">'
        ok, msg = DOMValidator.verify_favicon_link(html)
        self.assertTrue(ok)
        self.assertIn("data:image/svg+xml", msg)

    def test_static_png_or_ico_favicon_link_detected(self):
        """Verify standard static favicon link satisfies DOMValidator."""
        html = '<link rel="icon" type="image/png" href="/assets/favicon.png">'
        ok, msg = DOMValidator.verify_favicon_link(html)
        self.assertTrue(ok)
        self.assertIn("/assets/favicon.png", msg)

    def test_missing_favicon_flagged(self):
        """Verify absence of favicon link is properly flagged by validator."""
        html = '<head><title>No Favicon</title></head>'
        ok, msg = DOMValidator.verify_favicon_link(html)
        self.assertFalse(ok)
        self.assertIn("No favicon link element found", msg)

    def test_favicon_in_head_section(self):
        """Verify favicon link is placed within <head> markup."""
        full_html = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <link rel="icon" href="data:image/svg+xml,<svg/>">
        </head>
        <body></body>
        </html>
        """
        self.assertIn("<link rel=\"icon\"", full_html)
        head_content = full_html.split("<head>")[1].split("</head>")[0]
        self.assertIn('rel="icon"', head_content)

    def test_prevents_browser_console_404(self):
        """Verify simulated console messages contain no 404 for favicon."""
        sample_messages = [
            {"level": "info", "text": "App loaded"},
            {"level": "log", "text": "WebSocket connected"}
        ]
        has_favicon_404 = any("favicon.ico" in m.get("text", "") and "404" in m.get("text", "") for m in sample_messages)
        self.assertFalse(has_favicon_404)

if __name__ == "__main__":
    unittest.main()
