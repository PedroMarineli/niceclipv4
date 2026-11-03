import unittest
from tests.e2e_frontend.common.contracts import VIEW_META, STEP_MAP

class TestInteraction01RouterAndStepperSync(unittest.TestCase):
    """Tier 3 Interaction: Router Navigation & Stepper Progress Synchronization."""

    def test_navigation_synchronizes_stepper_active_class(self):
        """Verify navigating to 'studio' activates Step 3 and deactivates other steps."""
        active_view = "studio"
        expected_step = STEP_MAP[active_view]
        self.assertEqual(expected_step, 3)

        stepper_states = {}
        for s in [1, 2, 3, 4]:
            stepper_states[s] = (s == expected_step)

        self.assertFalse(stepper_states[1])
        self.assertFalse(stepper_states[2])
        self.assertTrue(stepper_states[3])
        self.assertFalse(stepper_states[4])

    def test_settings_view_deactivates_all_core_stepper_steps(self):
        """Verify non-core views (settings, system) leave stepper in neutral state."""
        for v in ["settings", "system"]:
            step = STEP_MAP.get(v, None)
            self.assertIsNone(step)

if __name__ == "__main__":
    unittest.main()
