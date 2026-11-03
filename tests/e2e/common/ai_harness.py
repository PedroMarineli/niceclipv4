"""
AI Worker harness and hardware configuration evaluator for NiceClip v4.2 E2E tests.
Covers Faster-Whisper dynamic model selection, CPU int8 quantization, and CUDA detection.
"""

from typing import Dict, Any, Tuple

SUPPORTED_WHISPER_MODELS = {"tiny", "base", "small", "medium"}

class AIWorkerConfigEvaluator:
    @staticmethod
    def resolve_model_size(requested_model: str, default_model: str = "base") -> Tuple[str, bool]:
        """
        Validate and resolve Whisper model size.
        Returns (resolved_model, was_valid).
        """
        cleaned = requested_model.strip().lower() if requested_model else ""
        if cleaned in SUPPORTED_WHISPER_MODELS:
            return cleaned, True
        # Fallback to default
        def_cleaned = default_model.strip().lower() if default_model else "base"
        if def_cleaned in SUPPORTED_WHISPER_MODELS:
            return def_cleaned, False
        return "base", False

    @staticmethod
    def resolve_compute_device(
        cuda_device_count: int,
        device_preference: str = "auto"
    ) -> Dict[str, str]:
        """
        Resolve device and compute_type according to NiceClip v4.2 specs:
        - If CUDA available (device_count > 0) and preference != 'cpu' -> ('cuda', 'float16')
        - If no CUDA (device_count == 0) or preference == 'cpu' -> ('cpu', 'int8')
        """
        pref = (device_preference or "auto").strip().lower()
        if pref == "cpu" or cuda_device_count <= 0:
            return {
                "device": "cpu",
                "compute_type": "int8",
                "reason": "CPU execution with int8 quantization for non-GPU or explicit CPU preference"
            }
        
        return {
            "device": "cuda",
            "compute_type": "float16",
            "reason": f"CUDA acceleration auto-detected ({cuda_device_count} GPU device(s) found)"
        }
