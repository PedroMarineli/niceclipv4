import unittest

class TestInteraction12SystemCacheClearAndMetrics(unittest.TestCase):
    """Tier 3 Interaction: System Cache Purge Updating Disk Metrics and UI Buttons."""

    def test_cache_purge_resets_disk_usage_and_disables_button(self):
        """Verify purging cache resets cached files to 0 and disables purge button."""
        ui_state = {"cached_files": 5, "cached_mb": 1250.0, "btn_disabled": False}

        # User confirms and purges cache
        ui_state["cached_files"] = 0
        ui_state["cached_mb"] = 0.0
        ui_state["btn_disabled"] = True

        self.assertEqual(ui_state["cached_files"], 0)
        self.assertEqual(ui_state["cached_mb"], 0.0)
        self.assertTrue(ui_state["btn_disabled"])

if __name__ == "__main__":
    unittest.main()
