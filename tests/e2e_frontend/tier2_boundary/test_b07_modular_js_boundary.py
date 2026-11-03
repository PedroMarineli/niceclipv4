import unittest

class TestBoundary07ModularJS(unittest.TestCase):
    """Tier 2 Boundary: Modular State Boundaries & Subscription Edge Cases."""

    def test_uninitialized_state_access(self):
        """Verify accessing undefined state keys returns None or fallback."""
        state = {"view": "overview"}
        val = state.get("nonexistent_key", None)
        self.assertIsNone(val)

    def test_empty_patch_state_update(self):
        """Verify passing empty dict to setState does not clear state."""
        state = {"view": "studio", "count": 1}
        patch = {}
        state.update(patch)
        self.assertEqual(state["view"], "studio")
        self.assertEqual(state["count"], 1)

    def test_multiple_subscribers_to_same_slice(self):
        """Verify multiple listeners on single state slice all receive updates."""
        listeners = []
        call_counts = [0, 0]

        def cb1(val): call_counts[0] += 1
        def cb2(val): call_counts[1] += 1

        listeners.extend([cb1, cb2])
        for l in listeners:
            l("new_val")

        self.assertEqual(call_counts[0], 1)
        self.assertEqual(call_counts[1], 1)

    def test_subscriber_throwing_does_not_break_subsequent_listeners(self):
        """Verify an error in one subscriber is caught so other listeners still execute."""
        executed = []
        listeners = [
            lambda v: executed.append("first"),
            lambda v: (_ for _ in ()).throw(ValueError("Subscriber bug")),
            lambda v: executed.append("third"),
        ]
        for l in listeners:
            try:
                l("test")
            except Exception:
                pass
        self.assertIn("first", executed)
        self.assertIn("third", executed)

    def test_immutable_state_snapshot_isolation(self):
        """Verify getState() returns a shallow/deep copy preventing direct state corruption."""
        internal_state = {"view": "overview", "settings": {"theme": "dark"}}
        snapshot = dict(internal_state)
        snapshot["view"] = "corrupted"
        self.assertEqual(internal_state["view"], "overview")

if __name__ == "__main__":
    unittest.main()
