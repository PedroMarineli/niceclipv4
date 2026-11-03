import unittest
from tests.e2e_frontend.common.contracts import validate_number_input_step, apply_nudge
from tests.e2e_frontend.common.frontend_harness import JSValidator
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestFeature02StudioNumberInputs(unittest.TestCase):
    """FEAT_02: Studio Start/End Number Inputs & Step Validation."""

    def test_step_mismatch_with_restricted_step(self):
        """Verify that step='0.1' invalidates fractional timestamp 4196.43 (Bug 2)."""
        is_mismatch = FrontendOracle.is_step_mismatch_expected("4196.43", "0.1")
        self.assertTrue(is_mismatch, "4196.43 should mismatch step='0.1'")

    def test_step_valid_with_step_any(self):
        """Verify that step='any' allows any fractional timestamp without stepMismatch."""
        is_mismatch = FrontendOracle.is_step_mismatch_expected("4196.43", "any")
        self.assertFalse(is_mismatch, "4196.43 must not mismatch step='any'")

    def test_step_valid_with_step_two_decimals(self):
        """Verify that step='0.01' accepts 2-decimal floats."""
        is_mismatch = FrontendOracle.is_step_mismatch_expected("4214.89", "0.01")
        self.assertFalse(is_mismatch, "4214.89 must be valid for step='0.01'")

    def test_precision_nudge_start_and_end(self):
        """Verify precision nudge operations cleanly calculate 2-decimal offsets."""
        start = 10.00
        start_plus = apply_nudge(start, 0.5)
        self.assertEqual(start_plus, 10.50)

        start_minus = apply_nudge(start_plus, -0.5)
        self.assertEqual(start_minus, 10.00)

        clamped_zero = apply_nudge(0.20, -0.5)
        self.assertEqual(clamped_zero, 0.00)

    def test_js_validator_verifies_non_restricting_step(self):
        """Verify JSValidator confirms valid input step attributes in code."""
        code_fixed = '<input id="stStart" type="number" step="any" min="0" />'
        ok, _ = JSValidator.verify_input_step_attributes(code_fixed)
        self.assertTrue(ok)

        code_fixed_001 = '<input id="stEnd" type="number" step="0.01" min="0" />'
        ok2, _ = JSValidator.verify_input_step_attributes(code_fixed_001)
        self.assertTrue(ok2)

if __name__ == "__main__":
    unittest.main()
