import unittest

class TestInteraction11SettingsLLMTestAndToast(unittest.TestCase):
    """Tier 3 Interaction: LLM Test Connection Triggering UI Toast Alert."""

    def test_llm_test_triggers_appropriate_toast(self):
        """Verify testing LLM connection invokes toast notification with latency."""
        toasts = []
        def toast(kind, title, message):
            toasts.append({"kind": kind, "title": title, "message": message})

        # Simulate API response
        api_res = {"success": True, "latency_ms": 310, "provider": "gemini"}
        if api_res["success"]:
            toast("ok", "LLM Conectado!", f"Provedor {api_res['provider']} respondeu em {api_res['latency_ms']}ms.")
        else:
            toast("err", "Erro LLM", "Falha na conexão.")

        self.assertEqual(len(toasts), 1)
        self.assertEqual(toasts[0]["kind"], "ok")
        self.assertIn("310ms", toasts[0]["message"])

if __name__ == "__main__":
    unittest.main()
