import unittest
from tests.e2e_frontend.common.contracts import VIEW_NAMES, VIEW_META, STEP_MAP
from tests.e2e_frontend.common.frontend_harness import DOMValidator, JSValidator
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestFeature01TabNavigationRouter(unittest.TestCase):
    """FEAT_01: Tab Navigation & Defensive Router Contract."""

    def test_all_six_views_registered_in_view_meta(self):
        """Verify all 6 views exist in VIEW_META with title and subtitle."""
        self.assertEqual(len(VIEW_NAMES), 6)
        for view in VIEW_NAMES:
            self.assertIn(view, VIEW_META)
            title, sub = VIEW_META[view]
            self.assertTrue(len(title) > 0, f"View {view} missing title")
            self.assertTrue(len(sub) > 0, f"View {view} missing subtitle")

    def test_stepper_mapping_for_core_creator_journey(self):
        """Verify 4-step stepper progression maps overview->1, library->2, studio->3, exports->4."""
        self.assertEqual(STEP_MAP["overview"], 1)
        self.assertEqual(STEP_MAP["library"], 2)
        self.assertEqual(STEP_MAP["studio"], 3)
        self.assertEqual(STEP_MAP["exports"], 4)
        self.assertNotIn("settings", STEP_MAP)
        self.assertNotIn("system", STEP_MAP)

    def test_dom_validator_identifies_view_sub(self):
        """Verify DOMValidator detects presence of #viewSub element."""
        valid_markup = '<header class="topbar"><h1 id="viewTitle">Title</h1><p id="viewSub">Subtitle</p></header>'
        ok, msg = DOMValidator.verify_view_sub_element(valid_markup)
        self.assertTrue(ok)
        self.assertIn("#viewSub", msg)

        invalid_markup = '<header class="topbar"><h1 id="viewTitle">Title</h1></header>'
        ok_inv, _ = DOMValidator.verify_view_sub_element(invalid_markup)
        self.assertFalse(ok_inv)

    def test_router_null_safety_defensive_assignment(self):
        """Verify JSValidator detects defensive null-checks for #viewSub."""
        safe_js = """
        const subEl = $('#viewSub');
        if (subEl) subEl.textContent = VIEW_META[view][1];
        """
        ok, _ = JSValidator.verify_router_null_safety(safe_js)
        self.assertTrue(ok)

        safe_optional_js = "$('#viewSub')?.textContent = VIEW_META[view][1];"
        ok_opt, _ = JSValidator.verify_router_null_safety(safe_optional_js)
        self.assertTrue(ok_opt)

        unsafe_js = "$('#viewSub').textContent = VIEW_META[view][1];"
        ok_unsafe, _ = JSValidator.verify_router_null_safety(unsafe_js)
        self.assertFalse(ok_unsafe)

    def test_oracle_view_metadata_retrieval(self):
        """Verify FrontendOracle returns exact expected metadata for router view transitions."""
        title, sub, step = FrontendOracle.get_view_expected_meta("library")
        self.assertEqual(title, "Melhores Momentos")
        self.assertIn("Cortes virais", sub)
        self.assertEqual(step, 2)

        title_st, _, step_st = FrontendOracle.get_view_expected_meta("studio")
        self.assertEqual(title_st, "Estúdio 9:16")
        self.assertEqual(step_st, 3)

if __name__ == "__main__":
    unittest.main()
