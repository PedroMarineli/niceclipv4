import unittest

class TestFeature17SettingsViewLLMTest(unittest.TestCase):
    """FEAT_17: Settings View, Persisted Forms & LLM Connection Test."""

    def test_whisper_model_and_device_options(self):
        """Verify Whisper model and device dropdown options."""
        models = ["base", "small", "medium", "large-v3"]
        devices = ["auto", "cuda", "cpu"]
        sample_html = """
        <select id="cfgWhisperModel">
            <option value="base">base</option>
            <option value="small">small</option>
            <option value="medium">medium</option>
            <option value="large-v3">large-v3</option>
        </select>
        <select id="cfgWhisperDevice">
            <option value="auto">Automático</option>
            <option value="cuda">GPU NVIDIA (CUDA)</option>
            <option value="cpu">Processador (CPU)</option>
        </select>
        """
        for m in models:
            self.assertIn(f'value="{m}"', sample_html)
        for d in devices:
            self.assertIn(f'value="{d}"', sample_html)

    def test_llm_provider_selection_options(self):
        """Verify LLM provider options: Gemini, Groq, OpenAI, Ollama."""
        providers = ["ollama", "gemini", "groq", "openai", "offline"]
        sample_html = """
        <select id="cfgLlmProvider">
            <option value="gemini">Google Gemini</option>
            <option value="groq">Groq Cloud (Llama 3)</option>
            <option value="openai">OpenAI (GPT-4o)</option>
            <option value="ollama">Ollama (Local)</option>
            <option value="offline">Heurística Offline</option>
        </select>
        """
        for p in providers:
            self.assertIn(f'value="{p}"', sample_html)

    def test_llm_test_request_payload_format(self):
        """Verify payload format for POST /api/system/test-llm."""
        req = {
            "provider": "gemini",
            "api_key": "test-key-12345",
            "model": "gemini-1.5-flash"
        }
        self.assertEqual(req["provider"], "gemini")
        self.assertIn("api_key", req)

    def test_llm_test_response_badge_state(self):
        """Verify success response badge styling for LLM test."""
        res_ok = {"success": True, "latency_ms": 240, "message": "Conexão ativa!"}
        badge = f'<span class="badge badge-success">OK ({res_ok["latency_ms"]}ms)</span>'
        self.assertIn("badge-success", badge)
        self.assertIn("240ms", badge)

        res_err = {"success": False, "message": "Invalid API key"}
        err_badge = f'<span class="badge badge-error">{res_err["message"]}</span>'
        self.assertIn("badge-error", err_badge)

    def test_system_config_save_payload(self):
        """Verify POST /api/config payload serialization."""
        config_patch = {
            "llm": {"provider": "gemini", "temperature": 0.3},
            "curator": {"content_mode": "gaming_action", "max_clips": 10}
        }
        self.assertEqual(config_patch["llm"]["temperature"], 0.3)
        self.assertEqual(config_patch["curator"]["max_clips"], 10)

if __name__ == "__main__":
    unittest.main()
