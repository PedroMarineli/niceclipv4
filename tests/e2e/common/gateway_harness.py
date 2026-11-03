"""
API Gateway harness for NiceClip v4.2 E2E tests.
Covers configuration management, PATCH merge semantics, and system diagnostics.
"""

from typing import Dict, Any, Tuple
import copy

DEFAULT_SYSTEM_CONFIG = {
    "onboarding_completed": False,
    "llm": {
        "provider": "ollama",
        "ollama_url": "http://localhost:11434",
        "ollama_model": "qwen2.5:7b",
        "gemini_model": "gemini-3.5-flash",
        "groq_model": "llama-3.3-70b-versatile",
        "openai_model": "gpt-4o-mini",
        "temperature": 0.3,
        "default_hashtags": ["#gaming", "#clutch", "#streamer", "#twitch", "#shorts"]
    },
    "whisper": {
        "default_model": "base",
        "device_preference": "auto",
        "language": "pt",
        "vad_filter": True,
        "vad_threshold": 0.35,
        "initial_prompt": "Transcrição em português de gameplay e termos gamers."
    },
    "ingest": {
        "max_resolution": "1080p",
        "concurrent_fragments": 8,
        "live_chunk_duration_sec": 180,
        "fast_ai_mode": False
    },
    "curator": {
        "min_clip_duration": 25.0,
        "max_clip_duration": 58.0,
        "max_clips": 10,
        "step_s": 3.0,
        "min_clip_gap_s": 15.0,
        "max_overlap_ratio": 0.15,
        "content_mode": "gaming_action",
        "tier_s_threshold": 78.0,
        "tier_a_threshold": 55.0,
        "hook_bonus_enabled": True,
        "rms_bonus_enabled": True
    },
    "studio": {
        "detect_facecam_default": True,
        "use_blur_bg_default": True,
        "default_caption_font": "Montserrat",
        "default_caption_color": "#FFFFFF",
        "default_highlight_color": "#FFE600",
        "default_stroke_color": "#000000",
        "default_stroke_width": 8,
        "default_facecam_border_color": "#00E5FF",
        "default_facecam_border_thickness": 0,
        "default_facecam_circular": False,
        "default_words_per_block": 2,
        "default_animation_type": "pop-in",
        "default_caption_position_y": 72,
        "audio_normalize_default": True,
        "preferred_encoder": "auto"
    }
}

class GatewayConfigEngine:
    def __init__(self, initial_config: Dict[str, Any] = None):
        self.config = copy.deepcopy(initial_config or DEFAULT_SYSTEM_CONFIG)

    def get_config(self) -> Dict[str, Any]:
        return copy.deepcopy(self.config)

    def patch_config(self, partial_patch: Dict[str, Any]) -> Tuple[Dict[str, Any], bool]:
        """
        Perform a safe deep merge of partial_patch over the current system configuration.
        """
        if not isinstance(partial_patch, dict):
            return self.config, False

        def deep_merge(target: dict, source: dict):
            for key, val in source.items():
                if isinstance(val, dict) and key in target and isinstance(target[key], dict):
                    deep_merge(target[key], val)
                else:
                    target[key] = copy.deepcopy(val)

        deep_merge(self.config, partial_patch)
        return copy.deepcopy(self.config), True

    def get_diagnostics(self, gpu_available: bool = False, cuda_version: str = None) -> Dict[str, Any]:
        """Generate diagnostics response."""
        encoder = "h264_nvenc" if gpu_available else "libx264"
        return {
            "status": "healthy",
            "backend_online": True,
            "gpu_available": gpu_available,
            "gpu_device_name": "NVIDIA GeForce RTX 4070" if gpu_available else None,
            "cuda_version": cuda_version if gpu_available else None,
            "compute_device": "cuda" if gpu_available else "cpu",
            "ffmpeg_installed": True,
            "ffmpeg_encoders": ["libx264", "h264_nvenc"] if gpu_available else ["libx264"],
            "recommended_encoder": encoder,
            "faster_whisper_available": True,
            "active_llm_provider": self.config.get("llm", {}).get("provider", "ollama"),
            "llm_online": False if self.config.get("llm", {}).get("provider") == "disabled" else True,
            "media_dir_writable": True
        }
