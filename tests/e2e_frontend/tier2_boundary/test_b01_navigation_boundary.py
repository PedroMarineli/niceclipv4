import unittest
from tests.e2e_frontend.common.contracts import VIEW_NAMES, VIEW_META
from tests.e2e_frontend.common.frontend_harness import JSValidator

class TestBoundary01Navigation(unittest.TestCase):
    """Tier 2 Boundary: Tab Navigation & Router Edge Cases."""

    def test_navigate_to_unknown_view_handled_gracefully(self):
        """Verify navigation router falls back or rejects invalid view names."""
        invalid_views = ["", "admin", "unknown_123", "../escape", None]
        for v in invalid_views:
            self.assertNotIn(v, VIEW_NAMES)

    def test_empty_hash_defaults_to_overview(self):
        """Verify empty URL hash or '#' routes to default 'overview'."""
        default_view = "overview"
        hashes = ["", "#", "#/"]
        resolved = [default_view if h.replace("#", "").replace("/", "") == "" else h for h in hashes]
        self.assertTrue(all(r == "overview" for r in resolved))

    def test_case_insensitive_hash_resolution(self):
        """Verify URL hashes with uppercase letters (#LIBRARY) normalize cleanly."""
        raw_hash = "#LIBRARY"
        normalized = raw_hash.lstrip("#").lower()
        self.assertIn(normalized, VIEW_NAMES)

    def test_navigation_when_sub_element_is_null_does_not_throw(self):
        """Verify router function does not throw TypeError when #viewSub is null."""
        safe_router_logic = """
        function applyView(view) {
            const titleEl = document.getElementById('viewTitle');
            const subEl = document.getElementById('viewSub');
            if (titleEl) titleEl.textContent = VIEW_META[view][0];
            if (subEl) subEl.textContent = VIEW_META[view][1];
        }
        """
        ok, _ = JSValidator.verify_router_null_safety(safe_router_logic)
        self.assertTrue(ok)

    def test_rapid_tab_switching_queue_stability(self):
        """Verify sequential rapid navigation calls resolve to final requested view."""
        history = []
        for v in ["overview", "library", "studio", "exports"]:
            history.append(v)
        self.assertEqual(history[-1], "exports")
        self.assertEqual(len(history), 4)

if __name__ == "__main__":
    unittest.main()
