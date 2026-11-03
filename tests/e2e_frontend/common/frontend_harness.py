"""
Frontend Verification Harness for NiceClip v4.2 E2E Tests.
Provides HTML/CSS/JS analyzers, DOM validators, and DevTools console auditors.
"""

from pathlib import Path
import re
import urllib.request
import urllib.error
import json
from typing import Dict, Any, Tuple, List, Optional
from tests.e2e_frontend.common.contracts import (
    VIEW_NAMES, VIEW_META, STEP_MAP, DESIGN_TOKENS, FACECAM_PRESETS,
    SUBTITLE_PRESETS, dedupe_hashtags, validate_number_input_step,
    clamp_facecam_box, resolve_audio_routing
)

class FrontendAssetInspector:
    """Inspects frontend files under flutter-niceclip-studio/web_dist/ or simulated payloads."""

    def __init__(self, web_dist_dir: Optional[Path] = None):
        if web_dist_dir is None:
            # Locate relative to repo root
            self.web_dist = Path(__file__).resolve().parent.parent.parent.parent / "flutter-niceclip-studio" / "web_dist"
        else:
            self.web_dist = Path(web_dist_dir)

        self.html_file = self.web_dist / "index.html"
        self.css_file = self.web_dist / "app.css"
        self.js_file = self.web_dist / "app.js"
        self.js_dir = self.web_dist / "js"

    def read_html(self) -> str:
        if self.html_file.exists():
            return self.html_file.read_text(encoding="utf-8")
        return ""

    def read_css(self) -> str:
        if self.css_file.exists():
            return self.css_file.read_text(encoding="utf-8")
        return ""

    def read_all_js(self) -> Dict[str, str]:
        results = {}
        if self.js_file.exists():
            results["app.js"] = self.js_file.read_text(encoding="utf-8")
        if self.js_dir.exists():
            for f in self.js_dir.rglob("*.js"):
                rel_path = f.relative_to(self.web_dist).as_posix()
                results[rel_path] = f.read_text(encoding="utf-8")
        return results


class DOMValidator:
    """Validates DOM structure against requirements in ORIGINAL_REQUEST.md & PROJECT.md."""

    @staticmethod
    def verify_view_sub_element(html_content: str) -> Tuple[bool, str]:
        """Verifies presence of #viewSub in HTML markup to prevent TypeError."""
        pattern = r'id=["\']viewSub["\']'
        if re.search(pattern, html_content):
            return True, "Found #viewSub in HTML"
        return False, "Missing #viewSub element in HTML markup"

    @staticmethod
    def verify_views_structure(html_content: str) -> Tuple[bool, List[str]]:
        """Verifies that all 6 views are defined in DOM."""
        missing = []
        for view in VIEW_NAMES:
            # Check for id="view-<view>" or id="<view>" or data-view="<view>"
            pat = rf'(id=["\'](view-)?{view}["\']|data-view=["\']{view}["\'])'
            if not re.search(pat, html_content):
                missing.append(view)
        return len(missing) == 0, missing

    @staticmethod
    def verify_stepper_structure(html_content: str) -> Tuple[bool, List[str]]:
        """Verifies 4-step stepper bar elements."""
        missing = []
        for step_num in [1, 2, 3, 4]:
            pat = rf'(step[-_ ]?{step_num}|data-step=["\']{step_num}["\'])'
            if not re.search(pat, html_content, re.IGNORECASE):
                missing.append(f"Step {step_num}")
        return len(missing) == 0, missing

    @staticmethod
    def verify_phone_mockup_markup(html_content: str) -> Tuple[bool, str]:
        """Verifies Studio 9:16 phone frame container markup."""
        patterns = [r'phone-mockup', r'phone-frame', r'studio-916', r'preview-phone', r'aspect-ratio:\s*9\s*/\s*16']
        for pat in patterns:
            if re.search(pat, html_content, re.IGNORECASE):
                return True, f"Found phone mockup pattern: {pat}"
        return False, "Studio phone mockup container markup not found"

    @staticmethod
    def verify_dialog_modals(html_content: str) -> Tuple[bool, List[str]]:
        """Verifies presence of native <dialog> elements for onboarding and settings."""
        missing = []
        if not re.search(r'<dialog[^>]*id=["\']onboardingModal["\']', html_content, re.IGNORECASE):
            # Check if any onboarding dialog/modal exists
            if not re.search(r'id=["\'][^"\']*onboarding[^"\']*["\']', html_content, re.IGNORECASE):
                missing.append("onboardingModal")
        if not re.search(r'id=["\'][^"\']*settings[-_]?modal[^"\']*["\']', html_content, re.IGNORECASE):
            missing.append("settingsModal")
        return len(missing) == 0, missing

    @staticmethod
    def verify_favicon_link(html_content: str) -> Tuple[bool, str]:
        """Verifies presence of valid favicon link to eliminate 404."""
        pat = r'<link[^>]*rel=["\'](icon|shortcut icon)["\'][^>]*href=["\']([^"\']+)["\']'
        m = re.search(pat, html_content, re.IGNORECASE)
        if m:
            return True, f"Found favicon link with href: {m.group(2)}"
        return False, "No favicon link element found in HTML head"


class CSSValidator:
    """Validates CSS Design System Tokens and Layouts."""

    @staticmethod
    def verify_dark_luxury_tokens(css_content: str) -> Tuple[bool, List[str]]:
        """Verifies presence of obsidian color tokens and dark luxury accents."""
        missing = []
        for token, val in DESIGN_TOKENS.items():
            if token not in css_content:
                missing.append(token)
        return len(missing) == 0, missing

    @staticmethod
    def verify_glassmorphism(css_content: str) -> Tuple[bool, str]:
        """Verifies backdrop-filter and glassmorphic styling."""
        if "backdrop-filter" in css_content and "blur" in css_content:
            return True, "Glassmorphism backdrop-filter blur found"
        return False, "backdrop-filter blur missing in CSS"


class JSValidator:
    """Validates JavaScript logic and module contracts."""

    @staticmethod
    def verify_router_null_safety(js_code: str) -> Tuple[bool, str]:
        """Verifies defensive check when setting #viewSub."""
        # Must either check existence or use optional chaining / null check
        patterns = [
            r'if\s*\(\s*\$?\(\s*[\'"]#viewSub[\'"]\s*\)\s*\)',
            r'subEl\s*\?\.\s*textContent',
            r'if\s*\(\s*subEl\s*\)',
            r'if\s*\(\s*viewSub\s*\)',
            r'viewSub\s*&&\s*\(viewSub\.textContent',
            r'\$?\(\s*[\'"]#viewSub[\'"]\s*\)\s*\?\.textContent'
        ]
        for pat in patterns:
            if re.search(pat, js_code):
                return True, f"Defensive check found matching: {pat}"
        return False, "Missing null-safety defensive check for #viewSub"

    @staticmethod
    def verify_input_step_attributes(js_or_html: str) -> Tuple[bool, str]:
        """Verifies that number inputs use step='any' or step='0.01' instead of step='0.1'."""
        if re.search(r'step=["\'](any|0\.01)["\']', js_or_html):
            return True, "Valid non-restricting step attribute found ('any' or '0.01')"
        return False, "Inputs still restricted with step='0.1' or missing valid step"

    @staticmethod
    def verify_video_lazy_loading(js_or_html: str) -> Tuple[bool, str]:
        """Verifies preload='none' or on-demand stream attachment to prevent HTTP 206 saturation."""
        if 'preload="none"' in js_or_html or "preload='none'" in js_or_html:
            return True, "preload='none' verified"
        if "IntersectionObserver" in js_or_html or "mouseenter" in js_or_html:
            return True, "Dynamic on-demand video stream loading verified"
        return False, "Video elements lack lazy loading / preload='none'"


class DevToolsConsoleAuditor:
    """Audits browser console messages for errors."""

    @staticmethod
    def audit_messages(messages: List[Dict[str, Any]]) -> Tuple[bool, List[Dict[str, Any]]]:
        """
        Filters messages for severity 'error'.
        Returns (is_clean, error_list).
        """
        errors = []
        for msg in messages:
            level = str(msg.get("level", "")).lower()
            text = str(msg.get("text", "") or msg.get("message", ""))
            if level in ("error", "fatal") or "Uncaught" in text:
                errors.append(msg)
        return len(errors) == 0, errors
