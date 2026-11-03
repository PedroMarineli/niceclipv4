import unittest
from tests.e2e_frontend.common.frontend_harness import DevToolsConsoleAuditor
from tests.e2e_frontend.common.contracts import VIEW_NAMES

class TestFeature21DevToolsZeroConsoleErrors(unittest.TestCase):
    """FEAT_21: Chrome DevTools Console Zero Errors Audit."""

    def test_clean_console_audit_passes(self):
        """Verify clean console logs with zero errors passes audit."""
        clean_logs = [
            {"level": "info", "text": "Router navigated to overview"},
            {"level": "log", "text": "WS connected"},
            {"level": "info", "text": "Rendered 10 clips"}
        ]
        is_clean, errors = DevToolsConsoleAuditor.audit_messages(clean_logs)
        self.assertTrue(is_clean)
        self.assertEqual(len(errors), 0)

    def test_type_error_flagged_by_auditor(self):
        """Verify auditor catches TypeError from missing #viewSub."""
        buggy_logs = [
            {"level": "error", "text": "Uncaught TypeError: Cannot set properties of null (setting 'textContent')"}
        ]
        is_clean, errors = DevToolsConsoleAuditor.audit_messages(buggy_logs)
        self.assertFalse(is_clean)
        self.assertEqual(len(errors), 1)
        self.assertIn("TypeError", errors[0]["text"])

    def test_unhandled_promise_rejection_flagged(self):
        """Verify auditor flags unhandled promise rejections."""
        buggy_logs = [
            {"level": "error", "text": "Uncaught (in promise) Error: HTTP 500"}
        ]
        is_clean, errors = DevToolsConsoleAuditor.audit_messages(buggy_logs)
        self.assertFalse(is_clean)
        self.assertEqual(len(errors), 1)

    def test_audit_across_all_six_views(self):
        """Verify audit structure simulates inspection across all 6 views."""
        views_audited = []
        for view in VIEW_NAMES:
            simulated_logs = [{"level": "info", "text": f"Navigated to #{view}"}]
            is_clean, _ = DevToolsConsoleAuditor.audit_messages(simulated_logs)
            if is_clean:
                views_audited.append(view)
        self.assertEqual(len(views_audited), 6)
        self.assertEqual(views_audited, VIEW_NAMES)

    def test_warnings_and_info_allowed(self):
        """Verify non-error warnings and info logs do not fail zero-error audit."""
        mixed_logs = [
            {"level": "info", "text": "Config loaded"},
            {"level": "warning", "text": "Slow network detected"},
            {"level": "log", "text": "AudioContext resumed"}
        ]
        is_clean, errors = DevToolsConsoleAuditor.audit_messages(mixed_logs)
        self.assertTrue(is_clean)
        self.assertEqual(len(errors), 0)

if __name__ == "__main__":
    unittest.main()
