"""
Authoritative Expected Output Oracle for NiceClip v4.2 Frontend E2E Tests.
Derived from ORIGINAL_REQUEST.md, PROJECT.md, and TEST_INFRA.md.
"""

from typing import Dict, Any, List, Tuple
from tests.e2e_frontend.common.contracts import (
    VIEW_META, STEP_MAP, DESIGN_TOKENS, FACECAM_PRESETS,
    SUBTITLE_PRESETS, dedupe_hashtags, validate_number_input_step,
    clamp_facecam_box, resolve_audio_routing
)

class FrontendOracle:
    """Authoritative reference oracle for all frontend features."""

    @staticmethod
    def get_view_expected_meta(view_name: str) -> Tuple[str, str, int]:
        """Returns (title, subtitle, step_number) for a given view."""
        if view_name not in VIEW_META:
            raise ValueError(f"Unknown view: {view_name}")
        title, sub = VIEW_META[view_name]
        step = STEP_MAP.get(view_name, 0)
        return title, sub, step

    @staticmethod
    def is_step_mismatch_expected(val_str: str, step_attr: str) -> bool:
        """
        Oracle for HTML5 step validation:
        Returns True if the browser would flag stepMismatch (i.e. invalid input).
        """
        valid = validate_number_input_step(val_str, step_attr)
        return not valid

    @staticmethod
    def dedupe_tags(tags: Any) -> List[str]:
        """Oracle for hashtag deduplication."""
        return dedupe_hashtags(tags)

    @staticmethod
    def get_clamped_facecam(x: float, y: float, w: float, h: float) -> Tuple[float, float, float, float]:
        """Oracle for Facecam box clamping."""
        return clamp_facecam_box(x, y, w, h)

    @staticmethod
    def get_facecam_preset(preset_name: str) -> Dict[str, float]:
        """Oracle for 1-click Facecam corner presets."""
        if preset_name not in FACECAM_PRESETS:
            raise KeyError(f"Preset {preset_name} not found")
        return dict(FACECAM_PRESETS[preset_name])

    @staticmethod
    def get_audio_sync_routing(offset_sec: float) -> Dict[str, Any]:
        """Oracle for Web Audio DelayNode routing decision."""
        return resolve_audio_routing(offset_sec)

    @staticmethod
    def get_subtitle_preset(preset_key: str) -> Dict[str, Any]:
        """Oracle for Karaoke subtitle presets."""
        if preset_key not in SUBTITLE_PRESETS:
            raise KeyError(f"Subtitle preset {preset_key} not found")
        return dict(SUBTITLE_PRESETS[preset_key])

    @staticmethod
    def calculate_playhead_percent(current_time: float, start_sec: float, end_sec: float) -> float:
        """Calculates timeline playhead progress percentage (0.0 to 100.0)."""
        duration = end_sec - start_sec
        if duration <= 0:
            return 0.0
        pct = ((current_time - start_sec) / duration) * 100.0
        return round(max(0.0, min(100.0, pct)), 2)

    @staticmethod
    def filter_clips(clips: List[Dict[str, Any]], query: str, tier: str) -> List[Dict[str, Any]]:
        """Oracle for Library real-time search & tier filtering."""
        q = (query or "").strip().lower()
        t = (tier or "all").upper()

        results = []
        for c in clips:
            c_tier = str(c.get("tier", "")).upper()
            if t != "ALL" and c_tier != t:
                continue

            # Text search matches clipId, title, or explanation
            c_id = str(c.get("clipId", "")).lower()
            title = str(c.get("metadata", {}).get("title", "")).lower()
            summary = str(c.get("explanation", {}).get("explanationSummary", "")).lower()

            if not q or (q in c_id or q in title or q in summary):
                results.append(c)

        return results
