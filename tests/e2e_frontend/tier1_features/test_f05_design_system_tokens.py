import unittest
from tests.e2e_frontend.common.contracts import DESIGN_TOKENS
from tests.e2e_frontend.common.frontend_harness import CSSValidator

class TestFeature05DesignSystemTokens(unittest.TestCase):
    """FEAT_05: Dark Luxury Obsidian Design System & Tokens."""

    def test_obsidian_palette_tokens_present(self):
        """Verify core carbon NLE background surface tokens."""
        self.assertEqual(DESIGN_TOKENS["--bg-0"], "#0A0B0F")
        self.assertEqual(DESIGN_TOKENS["--bg-1"], "#101218")
        self.assertEqual(DESIGN_TOKENS["--bg-2"], "#151821")
        self.assertEqual(DESIGN_TOKENS["--bg-3"], "#1D212D")

    def test_accent_color_tokens_present(self):
        """Verify high-contrast luxury accent color tokens."""
        self.assertEqual(DESIGN_TOKENS["--accent-indigo"], "#6366F1")
        self.assertEqual(DESIGN_TOKENS["--accent-violet"], "#8B5CF6")
        self.assertEqual(DESIGN_TOKENS["--accent-cyan"], "#06B6D4")
        self.assertEqual(DESIGN_TOKENS["--accent-gold"], "#F59E0B")

    def test_subtle_border_definition(self):
        """Verify border token uses translucent subtle glass divider."""
        self.assertEqual(DESIGN_TOKENS["--border-subtle"], "rgba(255, 255, 255, 0.08)")

    def test_css_validator_detects_dark_luxury_tokens(self):
        """Verify CSSValidator detects presence of tokens in CSS sheet."""
        sample_css = """
        :root {
            --bg-0: #0A0B0F;
            --bg-1: #101218;
            --bg-2: #151821;
            --bg-3: #1D212D;
            --accent-indigo: #6366F1;
            --accent-violet: #8B5CF6;
            --accent-cyan: #06B6D4;
            --accent-gold: #F59E0B;
            --border-subtle: rgba(255, 255, 255, 0.08);
        }
        """
        ok, missing = CSSValidator.verify_dark_luxury_tokens(sample_css)
        self.assertTrue(ok, f"Missing tokens: {missing}")

    def test_glassmorphism_blur_and_filter_support(self):
        """Verify CSSValidator confirms glassmorphic backdrop-filter styling."""
        sample_css = """
        .glass-card {
            background: rgba(18, 22, 34, 0.75);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border-subtle);
        }
        """
        ok, msg = CSSValidator.verify_glassmorphism(sample_css)
        self.assertTrue(ok)
        self.assertIn("backdrop-filter blur", msg)

if __name__ == "__main__":
    unittest.main()
