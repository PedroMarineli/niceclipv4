"""
Shared contracts and data schemas for NiceClip v4.2 E2E test suite.
Supports dual camelCase and snake_case serialization/deserialization.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
import json
import math

@dataclass
class ViralExplanation:
    acoustic_energy_percent: float
    visual_motion_percent: float
    speech_triggers: List[str]
    explanation_summary: str

    def to_dict(self, camel: bool = True) -> Dict[str, Any]:
        if camel:
            return {
                "acousticEnergyPercent": round(self.acoustic_energy_percent, 2),
                "visualMotionPercent": round(self.visual_motion_percent, 2),
                "speechTriggers": list(self.speech_triggers),
                "explanationSummary": self.explanation_summary
            }
        return {
            "acoustic_energy_percent": round(self.acoustic_energy_percent, 2),
            "visual_motion_percent": round(self.visual_motion_percent, 2),
            "speech_triggers": list(self.speech_triggers),
            "explanation_summary": self.explanation_summary
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ViralExplanation":
        if not isinstance(data, dict):
            raise ValueError("Input data must be a dictionary")
        
        # Dual-case key resolution
        acoustic = data.get("acousticEnergyPercent", data.get("acoustic_energy_percent", 0.0))
        motion = data.get("visualMotionPercent", data.get("visual_motion_percent", 0.0))
        triggers = data.get("speechTriggers", data.get("speech_triggers", []))
        summary = data.get("explanationSummary", data.get("explanation_summary", ""))

        # Type conversion and validation
        acoustic = float(acoustic)
        motion = float(motion)
        if not isinstance(triggers, list):
            triggers = []
        triggers = [str(t) for t in triggers]
        summary = str(summary)

        # Clamping checks
        acoustic = max(0.0, min(100.0, acoustic))
        motion = max(0.0, min(100.0, motion))

        return cls(
            acoustic_energy_percent=acoustic,
            visual_motion_percent=motion,
            speech_triggers=triggers,
            explanation_summary=summary
        )


@dataclass
class CaptionWord:
    text: str
    start: float
    end: float
    speaker: Optional[str] = None

    def duration(self) -> float:
        return max(0.0, self.end - self.start)

    def to_dict(self) -> Dict[str, Any]:
        d = {"text": self.text, "start": self.start, "end": self.end}
        if self.speaker:
            d["speaker"] = self.speaker
        return d

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CaptionWord":
        return cls(
            text=str(data.get("text", "")),
            start=float(data.get("start", 0.0)),
            end=float(data.get("end", 0.0)),
            speaker=data.get("speaker")
        )


@dataclass
class FacecamBox:
    x: float
    y: float
    width: float
    height: float

    def to_dict(self) -> Dict[str, Any]:
        return {"x": self.x, "y": self.y, "width": self.width, "height": self.height}

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "FacecamBox":
        return cls(
            x=float(data.get("x", 0.0)),
            y=float(data.get("y", 0.0)),
            width=float(data.get("width", 0.0)),
            height=float(data.get("height", 0.0))
        )


@dataclass
class ClipMetadata:
    title: str
    description: str
    hashtags: List[str] = field(default_factory=lambda: ["#shorts", "#gaming", "#viral"])
    category: str = "gaming"
    reasoning: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        d = {
            "title": self.title,
            "description": self.description,
            "hashtags": self.hashtags,
            "category": self.category
        }
        if self.reasoning is not None:
            d["reasoning"] = self.reasoning
        return d

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ClipMetadata":
        return cls(
            title=str(data.get("title", "")),
            description=str(data.get("description", "")),
            hashtags=list(data.get("hashtags", ["#shorts", "#gaming", "#viral"])),
            category=str(data.get("category", "gaming")),
            reasoning=data.get("reasoning")
        )


@dataclass
class ClipData:
    clip_id: str
    start_sec: float
    end_sec: float
    viral_score: float
    explanation: ViralExplanation
    tier: str = "S"
    job_id: str = "job_default"
    live_title: str = "VOD Stream"
    created_at: float = 0.0
    duration_sec: float = 0.0
    audio_offset_sec: float = 0.0
    raw_video_url: str = "/media/test_vod.mp4"
    metadata: Optional[ClipMetadata] = None
    captions: List[CaptionWord] = field(default_factory=list)
    effects: List[Dict[str, Any]] = field(default_factory=list)
    tracking: Dict[str, Any] = field(default_factory=lambda: {"has_facecam": False, "layout_type": "standard"})

    def __post_init__(self):
        if self.duration_sec <= 0.0 and self.end_sec > self.start_sec:
            self.duration_sec = round(self.end_sec - self.start_sec, 2)
        if self.metadata is None:
            self.metadata = ClipMetadata(
                title=f"Destaque 01 • [{int(self.start_sec//60):02d}:{int(self.start_sec%60):02d} - {int(self.end_sec//60):02d}:{int(self.end_sec%60):02d}]",
                description=f"Momento em destaque com score viral {self.viral_score:.1f}."
            )

    def to_dict(self, camel: bool = True) -> Dict[str, Any]:
        if camel:
            return {
                "clipId": self.clip_id,
                "jobId": self.job_id,
                "liveTitle": self.live_title,
                "createdAt": self.created_at,
                "tier": self.tier,
                "viralScore": round(self.viral_score, 1),
                "startSec": round(self.start_sec, 2),
                "endSec": round(self.end_sec, 2),
                "durationSec": round(self.duration_sec, 2),
                "audioOffsetSec": round(self.audio_offset_sec, 3),
                "rawVideoUrl": self.raw_video_url,
                "explanation": self.explanation.to_dict(camel=True),
                "metadata": self.metadata.to_dict() if self.metadata else {},
                "tracking": self.tracking,
                "captions": [c.to_dict() for c in self.captions],
                "effects": self.effects
            }
        return {
            "clip_id": self.clip_id,
            "job_id": self.job_id,
            "live_title": self.live_title,
            "created_at": self.created_at,
            "tier": self.tier,
            "viral_score": round(self.viral_score, 1),
            "start_sec": round(self.start_sec, 2),
            "end_sec": round(self.end_sec, 2),
            "duration_sec": round(self.duration_sec, 2),
            "audio_offset_sec": round(self.audio_offset_sec, 3),
            "raw_video_url": self.raw_video_url,
            "explanation": self.explanation.to_dict(camel=False),
            "metadata": self.metadata.to_dict() if self.metadata else {},
            "tracking": self.tracking,
            "captions": [c.to_dict() for c in self.captions],
            "effects": self.effects
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ClipData":
        clip_id = data.get("clipId", data.get("clip_id", ""))
        start_sec = float(data.get("startSec", data.get("start_sec", 0.0)))
        end_sec = float(data.get("endSec", data.get("end_sec", 0.0)))
        score = float(data.get("viralScore", data.get("viral_score", 0.0)))
        tier = str(data.get("tier", "S"))
        offset = float(data.get("audioOffsetSec", data.get("audio_offset_sec", 0.0)))
        raw_url = str(data.get("rawVideoUrl", data.get("raw_video_url", "/media/test_vod.mp4")))
        
        exp_raw = data.get("explanation")
        if isinstance(exp_raw, dict):
            explanation = ViralExplanation.from_dict(exp_raw)
        else:
            explanation = ViralExplanation(0.0, 0.0, [], "Sem explicação")

        meta_raw = data.get("metadata", {})
        meta = ClipMetadata.from_dict(meta_raw) if isinstance(meta_raw, dict) else None

        captions_raw = data.get("captions", [])
        captions = [CaptionWord.from_dict(c) for c in captions_raw if isinstance(c, dict)]

        effects = list(data.get("effects", []))
        tracking = dict(data.get("tracking", {"has_facecam": False, "layout_type": "standard"}))

        return cls(
            clip_id=clip_id,
            start_sec=start_sec,
            end_sec=end_sec,
            viral_score=score,
            explanation=explanation,
            tier=tier,
            audio_offset_sec=offset,
            raw_video_url=raw_url,
            metadata=meta,
            captions=captions,
            effects=effects,
            tracking=tracking
        )


def validate_clip_data_contract(data: Dict[str, Any]) -> tuple[bool, Optional[str]]:
    """Opaque-box validator for ClipData schema compliance."""
    if not isinstance(data, dict):
        return False, "ClipData must be a JSON object"
    
    # Must have clipId / clip_id
    if not ("clipId" in data or "clip_id" in data):
        return False, "Missing required key 'clipId' / 'clip_id'"

    # Must have explanation
    if "explanation" not in data or not isinstance(data["explanation"], dict):
        return False, "Missing required object 'explanation'"

    exp = data["explanation"]
    has_acoustic = "acousticEnergyPercent" in exp or "acoustic_energy_percent" in exp
    has_motion = "visualMotionPercent" in exp or "visual_motion_percent" in exp
    has_triggers = "speechTriggers" in exp or "speech_triggers" in exp
    has_summary = "explanationSummary" in exp or "explanation_summary" in exp

    if not (has_acoustic and has_motion and has_triggers and has_summary):
        return False, "Explanation missing one or more of the 4 required metric fields"

    # Triggers must be a list
    triggers = exp.get("speechTriggers", exp.get("speech_triggers"))
    if not isinstance(triggers, list):
        return False, "speechTriggers must be a list"

    return True, None
