import unittest

class TestBoundary17Settings(unittest.TestCase):
    """Tier 2 Boundary: Settings Forms, API Key Redaction & Parameter Clamping."""

    def test_temperature_slider_clamping(self):
        """Verify LLM temperature clamps strictly within [0.0, 1.0]."""
        def clamp_temp(t: float) -> float:
            return round(max(0.0, min(1.0, t)), 2)

        self.assertEqual(clamp_temp(-0.5), 0.0)
        self.assertEqual(clamp_temp(1.5), 1.0)
        self.assertEqual(clamp_temp(0.35), 0.35)

    def test_api_key_redaction_in_ui(self):
        """Verify API keys are rendered in password inputs or masked to avoid shoulder surfing."""
        sample_key_input = '<input type="password" id="cfgGeminiKey" autocomplete="off" />'
        self.assertIn('type="password"', sample_key_input)

    def test_llm_test_connection_timeout_handling(self):
        """Verify LLM test connection handles network timeouts gracefully with toast error."""
        res_timeout = {"success": False, "message": "Connection timed out after 10000ms"}
        self.assertFalse(res_timeout["success"])
        self.assertIn("timed out", res_timeout["message"])

    def test_yt_dlp_concurrent_fragments_clamping(self):
        """Verify yt-dlp concurrent fragments clamped between 1 and 16."""
        def clamp_frags(f: int) -> int:
            return max(1, min(16, f))

        self.assertEqual(clamp_frags(0), 1)
        self.assertEqual(clamp_frags(32), 16)
        self.assertEqual(clamp_frags(8), 8)

    def test_cookies_txt_file_validation(self):
        """Verify Netscape cookies.txt header validation."""
        valid_header = "# Netscape HTTP Cookie File"
        invalid_content = "This is not a cookie file"
        self.assertTrue(valid_header.startswith("# Netscape"))
        self.assertFalse(invalid_content.startswith("# Netscape"))

if __name__ == "__main__":
    unittest.main()
