import unittest
import urllib.parse
from tests.e2e_frontend.common.frontend_harness import DOMValidator

class TestBoundary20Favicon(unittest.TestCase):
    """Tier 2 Boundary: Favicon URI Encoding, Corrupt Link Attributes & Fallbacks."""

    def test_url_encoded_svg_favicon_data_uri(self):
        """Verify URL-encoded SVG favicon string parses properly."""
        raw_svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="#6366F1"/></svg>'
        encoded = "data:image/svg+xml," + urllib.parse.quote(raw_svg)
        link = f'<link rel="icon" href="{encoded}">'
        ok, msg = DOMValidator.verify_favicon_link(link)
        self.assertTrue(ok)
        self.assertIn("data:image/svg+xml", msg)

    def test_empty_href_favicon_flagged(self):
        """Verify favicon link with empty href is rejected."""
        link = '<link rel="icon" href="">'
        ok, _ = DOMValidator.verify_favicon_link(link)
        self.assertFalse(ok)

    def test_missing_href_attribute_flagged(self):
        """Verify favicon link missing href attribute is rejected."""
        link = '<link rel="icon">'
        ok, _ = DOMValidator.verify_favicon_link(link)
        self.assertFalse(ok)

    def test_shortcut_icon_variant_accepted(self):
        """Verify rel='shortcut icon' is accepted by validator."""
        link = '<link rel="shortcut icon" href="/favicon.png">'
        ok, _ = DOMValidator.verify_favicon_link(link)
        self.assertTrue(ok)

    def test_case_insensitive_rel_attribute(self):
        """Verify uppercase REL='ICON' is recognized."""
        link = '<link REL="ICON" href="/favicon.ico">'
        ok, _ = DOMValidator.verify_favicon_link(link)
        self.assertTrue(ok)

if __name__ == "__main__":
    unittest.main()
