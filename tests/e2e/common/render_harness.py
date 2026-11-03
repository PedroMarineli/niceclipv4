"""
Render engine harness and filter-complex synthesizer for NiceClip v4.2 E2E tests.
Evaluates FFmpeg adelay/atrim filters, ASS subtitle timing synchronization, and encoder fallback.
"""

from typing import Dict, Any, List, Tuple
import math
from tests.e2e.common.contracts import CaptionWord

class RenderEngineSimulator:
    @staticmethod
    def build_audio_filter_chain(audio_offset_sec: float, normalize: bool = True) -> List[str]:
        """
        Synthesize audio filters based on AudioOffsetSec:
        - If offset > 0.005: adelay=%d:all=1 (delay in ms)
        - If offset < -0.005: atrim=start=%.3f,asetpts=PTS-STARTPTS,apad
        - If |offset| <= 0.005: no delay/trim filter applied
        - If normalize: loudnorm=I=-14:TP=-1.5:LRA=11 appended
        """
        filters = []
        if audio_offset_sec > 0.005:
            delay_ms = int(round(audio_offset_sec * 1000.0))
            filters.append(f"adelay={delay_ms}:all=1")
        elif audio_offset_sec < -0.005:
            trim_sec = abs(audio_offset_sec)
            filters.append(f"atrim=start={trim_sec:.3f},asetpts=PTS-STARTPTS,apad")

        if normalize:
            filters.append("loudnorm=I=-14:TP=-1.5:LRA=11")

        return filters

    @staticmethod
    def synchronize_caption_words(
        words: List[CaptionWord],
        audio_offset_sec: float,
        cold_open_offset_sec: float = 0.0
    ) -> List[CaptionWord]:
        """
        Synchronize caption words:
        - timeOffsetSec = coldOpenOffset + audioOffset
        - Words with duration <= 0.04s pruned
        - Word start clamped at >= 0.0s
        """
        total_offset = cold_open_offset_sec + audio_offset_sec
        synced = []
        for w in words:
            new_start = round(w.start + total_offset, 3)
            new_end = round(w.end + total_offset, 3)
            duration = round(new_end - new_start, 3)
            # Prune words with duration <= 0.04s
            if duration <= 0.04:
                continue
            # Clamp start to >= 0.0s
            if new_start < 0.0:
                new_start = 0.0
                if new_end <= new_start:
                    new_end = new_start + 0.10
            synced.append(CaptionWord(text=w.text, start=new_start, end=new_end, speaker=w.speaker))
        return synced

    @staticmethod
    def select_encoder(requested_engine: str, nvenc_available: bool = False) -> str:
        """
        Resolve video encoder with automatic fallback:
        - If requested 'h264_nvenc' but GPU unavailable -> 'libx264'
        - If requested 'auto' -> 'h264_nvenc' if available else 'libx264'
        - If requested 'libx264' -> 'libx264'
        """
        engine = (requested_engine or "auto").strip().lower()
        if engine == "h264_nvenc":
            if nvenc_available:
                return "h264_nvenc"
            return "libx264"
        elif engine == "auto":
            return "h264_nvenc" if nvenc_available else "libx264"
        return "libx264"
