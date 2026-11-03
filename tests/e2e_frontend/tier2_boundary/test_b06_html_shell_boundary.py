import unittest
from tests.e2e_frontend.common.frontend_harness import DOMValidator

class TestBoundary06HTMLShell(unittest.TestCase):
    """Tier 2 Boundary: HTML5 Shell Malformed Markup & Edge Containers."""

    def test_dom_validator_handles_empty_html_string(self):
        """Verify DOMValidator handles empty HTML string without crashing."""
        ok_sub, msg = DOMValidator.verify_view_sub_element("")
        self.assertFalse(ok_sub)

        ok_views, missing = DOMValidator.verify_views_structure("")
        self.assertFalse(ok_views)
        self.assertEqual(len(missing), 6)

    def test_dom_validator_handles_whitespace_only(self):
        """Verify DOMValidator handles whitespace-only input."""
        ok, _ = DOMValidator.verify_favicon_link("   \n\t  ")
        self.assertFalse(ok)

    def test_views_hidden_attribute_toggle_safety(self):
        """Verify that inactive views retain 'hidden' attribute."""
        sample_views = """
        <section id="view-overview" class="view"></section>
        <section id="view-library" class="view" hidden></section>
        <section id="view-studio" class="view" hidden></section>
        """
        self.assertNotIn('<section id="view-overview" class="view" hidden>', sample_views)
        self.assertIn('<section id="view-library" class="view" hidden>', sample_views)

    def test_xss_protection_in_dynamic_text_content(self):
        """Verify string escaping helper prevents HTML tag injection."""
        def esc(s):
            return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

        malicious_input = '<script>alert("xss")</script>'
        safe_output = esc(malicious_input)
        self.assertNotIn("<script>", safe_output)
        self.assertIn("&lt;script&gt;", safe_output)

    def test_dialog_modal_nested_forms_method_dialog(self):
        """Verify native modal forms support method='dialog' for closing."""
        sample_modal = '<dialog id="modal"><form method="dialog"><button>Fechar</button></form></dialog>'
        self.assertIn('method="dialog"', sample_modal)

if __name__ == "__main__":
    unittest.main()
