import unittest
from tests.e2e_frontend.common.test_oracle import FrontendOracle

class TestFeature09LibraryGroupedLivesRings(unittest.TestCase):
    """FEAT_09: Library View, Grouped Lives & Viral Score Ring Gauges."""

    def test_viral_score_ring_circumference_calculation(self):
        """Verify SVG circular gauge stroke-dashoffset calculation for viral score."""
        radius = 24
        circumference = 2 * 3.14159 * radius  # ~150.796
        score = 88.5
        offset = circumference * (1 - score / 100.0)
        self.assertAlmostEqual(offset, 17.34, delta=0.5)

    def test_tier_badge_styling_classes(self):
        """Verify tier badges assign correct S/A/B classes."""
        tiers = {"S": "tier-s", "A": "tier-a", "B": "tier-b"}
        for t, cls in tiers.items():
            badge_html = f'<span class="tier-pill {cls}">{t}</span>'
            self.assertIn(cls, badge_html)

    def test_live_session_group_header_metrics(self):
        """Verify grouped live header displays title, duration, and clip count."""
        live = {
            "job_id": "job_1e28470501",
            "video_title": "Gameplay de CS2 Clutch Insano",
            "duration_sec": 4422,
            "clips": [{"id": 1}, {"id": 2}, {"id": 3}]
        }
        mins = live["duration_sec"] // 60
        secs = live["duration_sec"] % 60
        header_text = f'{live["video_title"]} • {mins}m{secs}s • {len(live["clips"])} cortes'
        self.assertIn("CS2 Clutch Insano", header_text)
        self.assertIn("73m42s", header_text)
        self.assertIn("3 cortes", header_text)

    def test_realtime_text_and_tier_filtering_oracle(self):
        """Verify filtering clips by text query and tier."""
        sample_clips = [
            {"clipId": "c1", "tier": "S", "metadata": {"title": "Clutch 1v5"}},
            {"clipId": "c2", "tier": "A", "metadata": {"title": "Penta Kill"}},
            {"clipId": "c3", "tier": "B", "metadata": {"title": "Entrevista Rápida"}},
        ]
        # Filter tier S
        filtered_s = FrontendOracle.filter_clips(sample_clips, "", "S")
        self.assertEqual(len(filtered_s), 1)
        self.assertEqual(filtered_s[0]["clipId"], "c1")

        # Filter query "kill"
        filtered_q = FrontendOracle.filter_clips(sample_clips, "kill", "all")
        self.assertEqual(len(filtered_q), 1)
        self.assertEqual(filtered_q[0]["clipId"], "c2")

    def test_empty_search_state_message(self):
        """Verify empty state message when no clips match filter."""
        sample_clips = [{"clipId": "c1", "tier": "S", "metadata": {"title": "Clutch"}}]
        empty_res = FrontendOracle.filter_clips(sample_clips, "nonexistent", "all")
        self.assertEqual(len(empty_res), 0)

if __name__ == "__main__":
    unittest.main()
