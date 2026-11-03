"""
Ingestion harness and validation engine for NiceClip v4.2 E2E tests.
Covers live stream rejection, codec verification (H.264+AAC), and Dockerfile inspection.
"""

from pathlib import Path
import re
from typing import Dict, Any, Tuple

class IngestionValidator:
    @staticmethod
    def evaluate_url_target(url: str, probe_meta: Dict[str, Any]) -> Tuple[bool, str]:
        """
        Evaluate if URL is an active live stream vs VOD.
        NiceClip v4.2 strictly rejects live streams in favor of 100% VOD/Upload.
        """
        is_live = probe_meta.get("is_live", False) or probe_meta.get("live_status") == "is_live"
        if is_live:
            return False, "Live streams em tempo real foram descontinuadas no v4.2. Por favor, aguarde o término da transmissão e envie o link do VOD."

        # Reject live URLs explicitly
        if "/live" in url or "youtube.com/live/" in url:
            if probe_meta.get("is_live", True):
                return False, "Live streams ativas não são suportadas. Use VODs concluídos ou arquivos MP4."

        return True, "VOD/Upload aceito para processamento determinístico"

    @staticmethod
    def get_ytdlp_args(video_url: str, cookies_path: str = None) -> list[str]:
        """Construct standard v4.2 yt-dlp argument array."""
        args = [
            "yt-dlp",
            "--no-playlist",
            "-f", "bestvideo+bestaudio/best",
            "--merge-output-format", "mp4",
            "--socket-timeout", "30",
            "--retries", "5",
        ]
        if cookies_path:
            args.extend(["--cookies", cookies_path])
        args.append(video_url)
        return args

    @staticmethod
    def validate_codec_normalization_command(cmd_args: list[str]) -> Tuple[bool, list[str]]:
        """Validate that normalization uses H.264 video, AAC audio, and faststart."""
        joined = " ".join(cmd_args)
        errors = []
        if "-c:v" not in cmd_args or not ("libx264" in cmd_args or "copy" in cmd_args):
            errors.append("Video codec must be normalized to libx264 (H.264)")
        if "-c:a" not in cmd_args or not ("aac" in cmd_args or "copy" in cmd_args):
            errors.append("Audio codec must be normalized to aac")
        if "+faststart" not in joined:
            errors.append("Must include -movflags +faststart for streaming/web playback")
        return len(errors) == 0, errors

    @staticmethod
    def check_dockerfile_nodejs(dockerfile_path: Path) -> Tuple[bool, str]:
        """Check if Dockerfile contains nodejs installation for yt-dlp sig deciphering."""
        if not dockerfile_path.exists():
            return False, f"Dockerfile not found at {dockerfile_path}"
        content = dockerfile_path.read_text(encoding="utf-8")
        has_node = bool(re.search(r"\bapk\s+add\b[^\n]*\bnodejs\b", content) or "nodejs" in content)
        if has_node:
            return True, "nodejs is configured in Dockerfile for signature deciphering"
        return False, "nodejs is missing from Dockerfile (required for yt-dlp signature deciphering)"
