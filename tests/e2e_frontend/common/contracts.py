"""
Frontend Interface Contracts & Authoritative Models for NiceClip v4.2.
Derived directly from ORIGINAL_REQUEST.md, PROJECT.md, and TEST_INFRA.md.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional, Tuple
import math

# -----------------------------------------------------------------------------
# FEAT_01: View & Router Contracts
# -----------------------------------------------------------------------------
VIEW_NAMES = ["overview", "library", "studio", "exports", "settings", "system"]

VIEW_META = {
    "overview": ("Painel ao vivo", "Ingestão de VOD, monitor de pipeline e eventos em tempo real"),
    "library": ("Melhores Momentos", "Cortes virais detectados por IA prontos para edição"),
    "studio": ("Estúdio 9:16", "Edição vertical, Facecam, Live Sync e legendas dinâmicas"),
    "exports": ("Exportações", "Galeria de cortes verticais 1080x1920 prontos para publicação"),
    "settings": ("Configurações", "Modelos de IA, chaves de API, yt-dlp e preferências"),
    "system": ("Sistema & Diagnósticos", "Saúde dos serviços, filas Redis, hardware e cache"),
}

STEP_MAP = {
    "overview": 1,
    "library": 2,
    "studio": 3,
    "exports": 4,
}

# -----------------------------------------------------------------------------
# FEAT_03: Hashtag Deduplication Algorithm (Authoritative Oracle)
# -----------------------------------------------------------------------------
def dedupe_hashtags(tags: Any) -> List[str]:
    """
    Deduplicates and normalizes hashtags according to FEAT_03 spec.
    - Strips whitespace.
    - Ensures single leading '#'.
    - Case-insensitive comparison using Set.
    - Preserves order of first appearance.
    - Handles null/undefined/non-iterable inputs gracefully.
    """
    if not tags:
        return []
    if isinstance(tags, str):
        # Allow comma or space separated strings as input
        tags = [t.strip() for t in tags.replace(",", " ").split() if t.strip()]
    elif not isinstance(tags, (list, tuple, set)):
        return []

    seen = set()
    result = []
    for item in tags:
        if item is None:
            continue
        cleaned = str(item).strip()
        if not cleaned:
            continue
        # Ensure starts with #
        if not cleaned.startswith("#"):
            cleaned = "#" + cleaned
        # Normalize double ## if present
        while cleaned.startswith("##"):
            cleaned = cleaned[1:]
        key = cleaned.lower()
        if key not in seen and len(key) > 1:
            seen.add(key)
            result.append(cleaned)
    return result


# -----------------------------------------------------------------------------
# FEAT_02: Studio Numeric Time Inputs Validation & Nudge
# -----------------------------------------------------------------------------
def validate_number_input_step(val_str: str, step: str) -> bool:
    """
    Simulates HTML5 validity.stepMismatch rule.
    If step == 'any', any float is valid.
    If step == '0.1', values like 4196.43 fail (stepMismatch = True).
    If step == '0.01', values with up to 2 decimal places pass.
    """
    if step.lower() == "any":
        return True
    try:
        val = float(val_str)
        s = float(step)
        if s <= 0:
            return False
        # Calculate remainder with floating point tolerance
        rem = round(val % s, 6)
        return math.isclose(rem, 0.0, abs_tol=1e-5) or math.isclose(rem, s, abs_tol=1e-5)
    except (ValueError, TypeError):
        return False


def apply_nudge(current_val: float, delta: float, min_val: float = 0.0) -> float:
    """Applies numeric nudge step (e.g. -0.5s or +0.5s) returning sanitized 2-decimal float."""
    return round(max(min_val, current_val + delta), 2)


# -----------------------------------------------------------------------------
# FEAT_05: Dark Luxury Obsidian Design System Tokens
# -----------------------------------------------------------------------------
DESIGN_TOKENS = {
    "--bg-0": "#0B0D14",
    "--bg-1": "#121622",
    "--bg-2": "#192030",
    "--bg-3": "#222B42",
    "--accent-indigo": "#6366F1",
    "--accent-violet": "#8B5CF6",
    "--accent-cyan": "#06B6D4",
    "--accent-gold": "#F59E0B",
    "--border-subtle": "rgba(255, 255, 255, 0.08)",
}

# -----------------------------------------------------------------------------
# FEAT_11: Facecam Bounding Box Contracts & Clamping
# -----------------------------------------------------------------------------
FACECAM_PRESETS = {
    "top-left": {"x": 0.02, "y": 0.02, "width": 0.30, "height": 0.30},
    "top-right": {"x": 0.68, "y": 0.02, "width": 0.30, "height": 0.30},
    "bottom-left": {"x": 0.02, "y": 0.68, "width": 0.30, "height": 0.30},
    "bottom-right": {"x": 0.68, "y": 0.68, "width": 0.30, "height": 0.30},
}

def clamp_facecam_box(x: float, y: float, w: float, h: float) -> Tuple[float, float, float, float]:
    """Clamps Facecam coordinates within [0.0, 1.0] unit bounds."""
    w = max(0.05, min(1.0, w))
    h = max(0.05, min(1.0, h))
    x = max(0.0, min(1.0 - w, x))
    y = max(0.0, min(1.0 - h, y))
    return round(x, 4), round(y, 4), round(w, 4), round(h, 4)


# -----------------------------------------------------------------------------
# FEAT_12: Live Sync Web Audio Delay Calibration
# -----------------------------------------------------------------------------
AUDIO_SYNC_PRESETS = [0.0, 1.5, 2.5, 3.0]

def resolve_audio_routing(offset_sec: float) -> Dict[str, Any]:
    """
    Determines whether Web Audio DelayNode is required or native passthrough.
    |offset| < 0.01: native passthrough (no DelayNode overhead).
    offset >= 0.01: Web Audio DelayNode active with clamped delay.
    """
    clamped_offset = max(-2.0, min(6.0, offset_sec))
    use_delay_node = abs(clamped_offset) >= 0.01
    return {
        "offset": round(clamped_offset, 2),
        "useDelayNode": use_delay_node,
        "mode": "web_audio_delay" if use_delay_node else "native_passthrough"
    }


# -----------------------------------------------------------------------------
# FEAT_13: Dynamic Karaoke Subtitle Overlay Presets
# -----------------------------------------------------------------------------
SUBTITLE_PRESETS = {
    "mrbeast": {
        "name": "MrBeast",
        "fontFamily": "Montserrat",
        "primaryColor": "#FFFFFF",
        "highlightColor": "#FFE600",
        "strokeColor": "#000000",
        "strokeWidth": 8,
        "animationType": "pop-in"
    },
    "neon": {
        "name": "Neon",
        "fontFamily": "Poppins",
        "primaryColor": "#00FFCC",
        "highlightColor": "#FF007F",
        "strokeColor": "#000000",
        "strokeWidth": 6,
        "animationType": "glow"
    },
    "clean": {
        "name": "Clean",
        "fontFamily": "Inter",
        "primaryColor": "#FFFFFF",
        "highlightColor": "#38BDF8",
        "strokeColor": "#000000",
        "strokeWidth": 4,
        "animationType": "fade"
    },
    "bold": {
        "name": "Bold",
        "fontFamily": "Impact",
        "primaryColor": "#FFFFFF",
        "highlightColor": "#EF4444",
        "strokeColor": "#000000",
        "strokeWidth": 10,
        "animationType": "pop-in"
    }
}

# -----------------------------------------------------------------------------
# FEAT_15: Studio Render Request Contract
# -----------------------------------------------------------------------------
@dataclass
class StudioRenderPayload:
    clipId: str
    startSec: float
    endSec: float
    audioOffsetSec: float = 0.0
    useBlurBg: bool = True
    audioNormalize: bool = True
    subtitlePreset: str = "mrbeast"
    facecamBox: Optional[Dict[str, float]] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "clipId": self.clipId,
            "startSec": round(self.startSec, 2),
            "endSec": round(self.endSec, 2),
            "audioOffsetSec": round(self.audioOffsetSec, 2),
            "useBlurBg": self.useBlurBg,
            "audioNormalize": self.audioNormalize,
            "subtitlePreset": self.subtitlePreset,
            "facecamBox": self.facecamBox
        }
