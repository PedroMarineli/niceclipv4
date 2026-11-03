import unittest
from tests.e2e.common.contracts import ClipData, ViralExplanation

class TestInteraction11DualSchemaUnmarshalingRoundtrip(unittest.TestCase):
    """Interaction: CamelCase / snake_case contract conversion across Go, Python, and JS (F1, F2, F10)."""

    def test_full_roundtrip_between_snake_and_camel(self):
        # 1. Python produces snake_case
        exp_py = ViralExplanation(88.0, 72.0, ["capa"], "Highlight do dia")
        clip_py = ClipData("clip_101", 10.0, 40.0, 85.0, exp_py, audio_offset_sec=0.15)
        snake_payload = clip_py.to_dict(camel=False)

        # 2. Go microservice parses snake_case and emits camelCase for Frontend
        clip_go = ClipData.from_dict(snake_payload)
        camel_payload = clip_go.to_dict(camel=True)

        # 3. Frontend JS consumes camelCase
        self.assertIn("acousticEnergyPercent", camel_payload["explanation"])
        self.assertIn("audioOffsetSec", camel_payload)
        self.assertEqual(camel_payload["audioOffsetSec"], 0.15)

        # 4. Frontend updates and sends back
        camel_payload["audioOffsetSec"] = 0.30
        clip_back = ClipData.from_dict(camel_payload)
        self.assertEqual(clip_back.audio_offset_sec, 0.30)

if __name__ == "__main__":
    unittest.main()
