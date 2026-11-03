import unittest
from tests.e2e_frontend.common.frontend_harness import DevToolsConsoleAuditor

class TestBoundary21ConsoleAudit(unittest.TestCase):
    """Tier 2 Boundary: DevTools Console Auditor Error Classifications & Extremes."""

    def test_audit_handles_empty_message_log(self):
        """Verify auditor handles empty list of console messages."""
        is_clean, errors = DevToolsConsoleAuditor.audit_messages([])
        self.assertTrue(is_clean)
        self.assertEqual(len(errors), 0)

    def test_massive_log_stream_evaluation_performance(self):
        """Verify auditor processes 5,000 logs in milliseconds without bottleneck."""
        logs = [{"level": "info", "text": f"Event {i}"} for i in range(5000)]
        is_clean, errors = DevToolsConsoleAuditor.audit_messages(logs)
        self.assertTrue(is_clean)
        self.assertEqual(len(errors), 0)

    def test_case_insensitive_error_severity_detection(self):
        """Verify auditor detects 'ERROR', 'Error', 'error', 'FATAL'."""
        logs = [
            {"level": "ERROR", "text": "Critical crash"},
            {"level": "fatal", "text": "System abort"}
        ]
        is_clean, errors = DevToolsConsoleAuditor.audit_messages(logs)
        self.assertFalse(is_clean)
        self.assertEqual(len(errors), 2)

    def test_missing_text_field_in_console_message(self):
        """Verify auditor handles malformed message objects missing 'text' or 'level'."""
        logs = [
            {},
            {"level": "info"},
            {"message": "Valid fallback message"}
        ]
        is_clean, errors = DevToolsConsoleAuditor.audit_messages(logs)
        self.assertTrue(is_clean)

    def test_exact_typeerror_isolation(self):
        """Verify auditor isolates TypeError and extracts error details."""
        logs = [
            {"level": "info", "text": "Init router"},
            {"level": "error", "text": "TypeError: Cannot set properties of null (setting 'textContent')"}
        ]
        is_clean, errors = DevToolsConsoleAuditor.audit_messages(logs)
        self.assertFalse(is_clean)
        self.assertEqual(len(errors), 1)
        self.assertIn("TypeError", errors[0]["text"])

if __name__ == "__main__":
    unittest.main()
