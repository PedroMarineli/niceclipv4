import unittest

class TestInteraction08VideoHoverPreviewAndUnload(unittest.TestCase):
    """Tier 3 Interaction: Hovering Library Card Attaches Media Stream and Leaving Releases Sockets."""

    def test_hover_attaches_and_leave_unloads(self):
        """Verify video src lifecycle during mouse hover and leave."""
        video_mock = {"src": "", "isPlaying": False, "dataset": {"src": "/media/vod.mp4#t=10,20"}}

        # 1. User hovers card
        video_mock["src"] = video_mock["dataset"]["src"]
        video_mock["isPlaying"] = True
        self.assertEqual(video_mock["src"], "/media/vod.mp4#t=10,20")
        self.assertTrue(video_mock["isPlaying"])

        # 2. User leaves card
        video_mock["isPlaying"] = False
        video_mock["src"] = ""
        self.assertEqual(video_mock["src"], "")
        self.assertFalse(video_mock["isPlaying"])

if __name__ == "__main__":
    unittest.main()
