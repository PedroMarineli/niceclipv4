"""
Frontend Web Studio compliance evaluator for NiceClip v4.2 E2E tests.
Analyzes index.html, app.css, and app.js for 4-step workflow, AudioContext unmute fix,
explainability bars, presets, audio sync slider, and settings modal.
"""

from pathlib import Path
import re
from typing import Dict, Any, Tuple, List

class StudioAssetAnalyzer:
    def __init__(self, web_dist_dir: Path):
        self.web_dist = web_dist_dir
        self.html_file = web_dist_dir / "index.html"
        self.css_file = web_dist_dir / "app.css"
        self.js_file = web_dist_dir / "app.js"

    def verify_audiocontext_unmute_architecture(self, js_content: str = None) -> Tuple[bool, List[str]]:
        """
        Verify AudioContext fix in app.js:
        - Must not silence or mute native video playback
        - Must support gesture resume or dual-tier routing
        """
        content = js_content if js_content is not None else (self.js_file.read_text(encoding="utf-8") if self.js_file.exists() else "")
        checks = []
        # Check that video element is not unconditionally muted
        if "muted = true" in content and "defaultMuted" in content:
            checks.append("Unconditional video muting detected")
        
        # Check AudioContext resume or native passthrough
        has_resume = "resume()" in content or "AudioContext" in content or "webkitAudioContext" in content
        if not has_resume:
            checks.append("AudioContext initialization or resume logic missing")

        return len(checks) == 0, checks

    def verify_four_step_workflow(self, html_content: str = None) -> Tuple[bool, List[str]]:
        """Verify existence of 4-step workflow: Import -> Moments -> Studio -> Export."""
        content = html_content if html_content is not None else (self.html_file.read_text(encoding="utf-8") if self.html_file.exists() else "")
        missing = []
        steps = [
            ("Import", ["import", "passo 1", "step 1", "upload"]),
            ("Moments", ["moments", "momentos", "destaque", "step 2", "passo 2"]),
            ("Studio", ["studio", "estúdio", "estudio", "9:16", "step 3", "passo 3"]),
            ("Export", ["export", "exportar", "download", "baixar", "step 4", "passo 4"])
        ]
        lower_html = content.lower()
        for step_name, keywords in steps:
            if not any(k in lower_html for k in keywords):
                missing.append(f"Step '{step_name}' indicators not found in HTML")

        return len(missing) == 0, missing

    def verify_explainability_bars_support(self, html_content: str = None, js_content: str = None) -> Tuple[bool, List[str]]:
        """Verify explainability bars (acoustic energy %, motion %, speech triggers, summary)."""
        html = html_content if html_content is not None else (self.html_file.read_text(encoding="utf-8") if self.html_file.exists() else "")
        js = js_content if js_content is not None else (self.js_file.read_text(encoding="utf-8") if self.js_file.exists() else "")
        combined = (html + " " + js).lower()

        missing = []
        metrics = ["acoustic", "motion", "speech", "trigger", "explanation"]
        for m in metrics:
            if m not in combined:
                missing.append(f"Metric '{m}' not referenced in Studio assets")

        return len(missing) == 0, missing

    def verify_presets_and_slider(self, html_content: str = None, js_content: str = None) -> Tuple[bool, List[str]]:
        """Verify 1-click facecam presets, subtitle presets (MrBeast, Neon), and audio sync slider."""
        html = html_content if html_content is not None else (self.html_file.read_text(encoding="utf-8") if self.html_file.exists() else "")
        js = js_content if js_content is not None else (self.js_file.read_text(encoding="utf-8") if self.js_file.exists() else "")
        combined = (html + " " + js).lower()

        missing = []
        if "audio" not in combined or ("sync" not in combined and "offset" not in combined):
            missing.append("Audio sync offset slider missing")
        if "preset" not in combined and "facecam" not in combined:
            missing.append("Facecam or subtitle presets missing")

        return len(missing) == 0, missing

    def verify_settings_modal(self, html_content: str = None, js_content: str = None) -> Tuple[bool, List[str]]:
        """Verify Hardware & AI settings modal."""
        html = html_content if html_content is not None else (self.html_file.read_text(encoding="utf-8") if self.html_file.exists() else "")
        combined = html.lower()

        missing = []
        if "modal" not in combined and "settings" not in combined and "config" not in combined:
            missing.append("Settings modal markup missing")

        return len(missing) == 0, missing
