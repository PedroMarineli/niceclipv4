import unittest
from tests.e2e_frontend.common.contracts import apply_nudge, validate_number_input_step

class TestInteraction06TimelineNudgeAndInputFormat(unittest.TestCase):
    """Tier 3 Interaction: Nudge Buttons Updating Numeric Input Elements Without Invalidation."""

    def test_nudge_updates_input_and_remains_valid(self):
        """Verify nudging 4196.43 by +0.50s gives 4196.93 and retains valid input state."""
        initial_val = 4196.43
        # Ensure initial value is valid with step='any'
        self.assertTrue(validate_number_input_step(str(initial_val), "any"))

        # User clicks +0.5s nudge
        new_val = apply_nudge(initial_val, 0.50)
        self.assertEqual(new_val, 4196.93)
        self.assertTrue(validate_number_input_step(str(new_val), "any"))
        self.assertTrue(validate_number_input_step(f"{new_val:.2f}", "0.01"))

if __name__ == "__main__":
    unittest.main()
