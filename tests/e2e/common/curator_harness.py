"""
Curator harness and explainability validator for NiceClip v4.2 E2E tests.
Enforces absence of clickbait AI titles and presence of factual explanation.
"""

import re
from typing import List, Dict, Any, Tuple
from tests.e2e.common.contracts import ViralExplanation, ClipMetadata, ClipData

CLICKBAIT_PATTERNS = [
    r"(?i)\bmomento\s+viral\b",
    r"(?i)\bvoc[eê]\s+n[aã]o\s+vai\s+acreditar\b",
    r"(?i)\bmelhor\s+jogada\s+do\s+mundo\b",
    r"(?i)\bchocante\b",
    r"(?i)\bsurpreendente\b",
    r"(?i)\binsano\s+demais\b",
    r"(?i)\bimposs[ií]vel\s+de\s+acontecer\b",
    r"(?i)\binacredit[aá]vel\b",
]

KEYWORD_REGEX = re.compile(
    r"(?i)\b(clutch|ace|penta|quadra|triple|capa|headshot|isolado|ganhamos|gg|"
    r"amassei|joguei muito|1v5|1v4|1v3|clipa|matou|matei|bala|nice|boa|"
    r"mentira|imposs[ií]vel|caraca|meu deus|n[aã]o acredito|insano|absurdo|morri|socorro|bizarro|bizarra|surreal|"
    r"segredo|verdade|nunca contei|hist[oó]ria|pol[eê]mica|treta|confesso|fofoca)\b"
)

TITLE_FORMAT_REGEX = re.compile(r"^Destaque\s+\d{2}\s+•\s+\[\d{2}:\d{2}\s+-\s+\d{2}:\d{2}\]$")

def check_no_clickbait(text: str) -> Tuple[bool, List[str]]:
    """Verify that text does not contain sensationalist/clickbait AI buzzwords."""
    violations = []
    for pattern in CLICKBAIT_PATTERNS:
        match = re.search(pattern, text)
        if match:
            violations.append(match.group(0))
    return len(violations) == 0, violations

def is_valid_title_format(title: str) -> bool:
    """Check if title matches 'Destaque %02d • [%02d:%02d - %02d:%02d]'."""
    return bool(TITLE_FORMAT_REGEX.match(title.strip()))

def derive_viral_explanation(
    rms_peak: float,
    max_stream_rms: float,
    motion_score: float,
    raw_transcript: str,
    climax_sec: float
) -> ViralExplanation:
    """
    Authoritative reference derivation for ViralExplanation:
    - AcousticEnergyPercent: normalized to max stream RMS [0..100]
    - VisualMotionPercent: visual movement intensity [0..100]
    - SpeechTriggers: keywords matching gamer highlights/reactions
    - ExplanationSummary: structured natural language explanation
    """
    if max_stream_rms > 0:
        acoustic_pct = round(min(100.0, max(0.0, (rms_peak / max_stream_rms) * 100.0)), 1)
    else:
        acoustic_pct = 0.0

    motion_pct = round(min(100.0, max(0.0, motion_score * 100.0)), 1)
    
    triggers = list(set([m.lower() for m in KEYWORD_REGEX.findall(raw_transcript)]))
    triggers.sort()

    mins = int(climax_sec // 60)
    secs = int(climax_sec % 60)
    time_str = f"{mins:02d}:{secs:02d}"

    if len(triggers) > 0:
        trig_str = f", fala ('{triggers[0]}')"
    else:
        trig_str = ""

    summary = (
        f"Pico acústico de {acoustic_pct:.0f}% aos {time_str} combinado com "
        f"{motion_pct:.0f}% de intensidade de movimento{trig_str}."
    )

    return ViralExplanation(
        acoustic_energy_percent=acoustic_pct,
        visual_motion_percent=motion_pct,
        speech_triggers=triggers,
        explanation_summary=summary
    )
