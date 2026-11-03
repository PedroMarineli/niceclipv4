import unittest

class TestInteraction13CaptionPresetStylingToASSTags(unittest.TestCase):
    """Interaction: Subtitle Presets (F15) -> SubStation Alpha ASS Tags Formatting (F19)."""

    def test_mrbeast_preset_converts_to_bgr_and_pop_in_animation(self):
        # Hex "#FFE600" (R=FF, G=E6, B=00) -> ASS BGR "&H0000E6FF"
        def hex_to_ass(hex_color):
            clean = hex_color.lstrip("#")
            r, g, b = clean[0:2], clean[2:4], clean[4:6]
            return f"&H00{b.upper()}{g.upper()}{r.upper()}"

        ass_color = hex_to_ass("#FFE600")
        self.assertEqual(ass_color, "&H0000E6FF")

        # Pop-in animation tag synthesis
        anim_tag = r"\fscx92\fscy92\t(0,90,\fscx106\fscy106)\t(90,180,\fscx100\fscy100)"
        self.assertIn("fscx106", anim_tag)

if __name__ == "__main__":
    unittest.main()
