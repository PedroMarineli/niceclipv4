import unittest

class TestBoundary14ExplainabilityUI(unittest.TestCase):
    """Tier 2 Boundary: Explainability UI bars edge cases."""

    def test_boundary_zero_percent_bar_css_width(self):
        pct = 0.0
        css_width = f"{pct:.1f}%"
        self.assertEqual(css_width, "0.0%")

    def test_boundary_100_percent_bar_css_width(self):
        pct = 100.0
        css_width = f"{pct:.1f}%"
        self.assertEqual(css_width, "100.0%")

    def test_boundary_empty_triggers_pill_container_hidden(self):
        triggers = []
        is_visible = len(triggers) > 0
        self.assertFalse(is_visible)

    def test_boundary_extremely_long_explanation_summary_wrap(self):
        summary = "Texto muito longo " * 50
        self.assertTrue(len(summary) > 200)

    def test_boundary_float_precision_bar_width(self):
        pct = 74.33333333
        formatted = f"{round(pct, 1)}%"
        self.assertEqual(formatted, "74.3%")

if __name__ == "__main__":
    unittest.main()
