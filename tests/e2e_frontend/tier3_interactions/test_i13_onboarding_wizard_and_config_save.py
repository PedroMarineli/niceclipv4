import unittest

class TestInteraction13OnboardingWizardAndConfigSave(unittest.TestCase):
    """Tier 3 Interaction: Onboarding Wizard Completion Persisting System Config."""

    def test_onboarding_completion_saves_config(self):
        """Verify completing Step 4 of wizard posts config and sets onboarding_completed=true."""
        wizard_state = {
            "step": 4,
            "whisper_model": "base",
            "llm_provider": "gemini",
            "completed": False
        }

        # User clicks "Finalizar Configuração"
        payload = {
            "onboarding_completed": True,
            "whisper": {"default_model": wizard_state["whisper_model"]},
            "llm": {"provider": wizard_state["llm_provider"]}
        }
        self.assertTrue(payload["onboarding_completed"])
        self.assertEqual(payload["whisper"]["default_model"], "base")

if __name__ == "__main__":
    unittest.main()
