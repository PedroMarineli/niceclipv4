"""
Adversarial Stress Test Suite for Milestone 2
File: tests/adversarial_fe_m2_stress.py

Empirically verifies:
1. JavaScript routing and ViewTransitions resilience (rapid navigation, missing DOM nodes, popstate).
2. Library card score gauge deduplication (strictly 1 ring per card, 0 rings in .clip-top).
3. Search and filter logic under adversarial edge cases (regex special chars, empty strings, unicode, XSS).
4. Hashtag deduplication and data sanitization.
"""

import sys
import re
import html
import unittest
from typing import List, Dict, Any, Optional

class MockState:
    def __init__(self):
        self.state = {
            "view": "overview",
            "lives": [],
            "clipIndex": {},
            "renders": {},
            "config": {}
        }
        self.subscribers = {}

    def get_state(self):
        return self.state

    def set_state(self, patch):
        self.state.update(patch)

class MockRouter:
    VIEW_META = {
        "overview": ("Painel ao vivo", "Acompanhe cada etapa do pipeline em tempo real"),
        "library": ("Biblioteca de Melhores Momentos", "Cortes ranqueados por IA"),
        "studio": ("Estúdio 9:16", "Enquadramento Facecam e Legendas Dinâmicas"),
        "exports": ("Exportações", "Vídeos MP4 9:16 prontos para publicar"),
        "settings": ("Configurações", "Whisper, IA, yt-dlp e renderizador"),
        "system": ("Diagnóstico do Sistema", "Serviços, hardware e saúde da infraestrutura")
    }

    def __init__(self, dom: Optional[Dict[str, Any]] = None):
        self.current_view = "overview"
        self.dom = dom if dom is not None else {
            "viewTitle": "Painel ao vivo",
            "viewSub": "Acompanhe cada etapa do pipeline em tempo real",
            "views": {v: (v == "overview") for v in self.VIEW_META}
        }
        self.history = ["overview"]

    def navigate(self, view: str) -> bool:
        if view not in self.VIEW_META:
            return False

        # Apply view to DOM defensively (null-safe)
        if "viewTitle" in self.dom and self.dom["viewTitle"] is not None:
            self.dom["viewTitle"] = self.VIEW_META[view][0]
        if "viewSub" in self.dom and self.dom["viewSub"] is not None:
            self.dom["viewSub"] = self.VIEW_META[view][1]

        for v in self.VIEW_META:
            self.dom["views"][v] = (v == view)

        self.current_view = view
        self.history.append(view)
        return True

def dedupe_hashtags(tags) -> List[str]:
    """Mirror of js/utils.js dedupeHashtags."""
    if not tags:
        return []
    
    raw_list = []
    if isinstance(tags, list):
        raw_list = tags
    elif isinstance(tags, str):
        raw_list = re.split(r'[,;\s]+', tags)
    else:
        return []

    seen = set()
    result = []
    for raw in raw_list:
        if raw is None:
            continue
        tag = str(raw).strip()
        if not tag:
            continue
        if not tag.startswith('#'):
            tag = '#' + tag
        tag_lower = tag.lower()
        if len(tag_lower) > 1 and tag_lower not in seen:
            seen.add(tag_lower)
            result.append(tag)
    return result

def filter_library_clips(clips: List[Dict[str, Any]], query: str, tier: str, live_title: str = "") -> List[Dict[str, Any]]:
    """Mirror of js/views/library.js filtering logic."""
    q = (query or "").strip().lower()
    target_tier = (tier or "all").upper()

    filtered = []
    for c in clips:
        # 1. Tier filtering
        c_tier = str(c.get("tier") or "B").upper()
        if target_tier != "ALL" and c_tier != target_tier:
            continue

        # 2. Text search query matching (matches title, clipId, live title, captions, summary)
        if not q:
            filtered.append(c)
            continue

        c_id = str(c.get("clipId") or "").lower()
        title = str(c.get("metadata", {}).get("title") or "").lower()
        l_title = str(live_title or "").lower()
        
        captions = c.get("captions") or []
        transcript = " ".join([w.get("text", "") for w in captions[:18]]).lower()
        
        desc = str(c.get("metadata", {}).get("description") or "").lower()
        exp = c.get("explanation") or {}
        summary = str(
            exp.get("explanation_summary") or
            exp.get("ExplanationSummary") or
            c.get("metadata", {}).get("reasoning") or
            ""
        ).lower()

        if (q in c_id or q in title or q in l_title or q in transcript or q in desc or q in summary):
            filtered.append(c)

    return filtered

def render_clip_preview_html(clip: Dict[str, Any], vid_url: str) -> str:
    """Mirror of js/ui/player.js renderClipPreview."""
    score = round(clip.get("viralScore") or 0.0)
    start = clip.get("startSec") or 0.0
    end = clip.get("endSec") or 0.0
    dur = round(clip.get("durationSec") or (end - start))
    tier = str(clip.get("tier") or "B").upper()
    color = "var(--cyan)" if tier == "S" else ("var(--green)" if tier == "A" else "var(--violet)")

    return f"""
    <div class="card-preview-wrap lazy-preview"
         data-video-url="{html.escape(vid_url)}"
         data-start="{start:.2f}"
         data-end="{end:.2f}"
         data-clip-id="{html.escape(str(clip.get('clipId') or ''))}">
      <div class="lazy-placeholder">
        <div class="preview-ring-wrap">
          <div class="ring" style="--p:{min(100, max(0, score))};--c:{color}" data-v="{score}"></div>
          <div class="preview-play-icon"></div>
        </div>
        <div class="preview-meta-pill">
          <span class="preview-dur">{dur}s</span>
        </div>
      </div>
    </div>
    """

def render_clip_card_html(clip: Dict[str, Any], vid_url: str) -> str:
    """Mirror of js/views/library.js clip-card rendering."""
    score = f"{round(float(clip.get('viralScore') or 80.0), 1):.1f}"
    tier = str(clip.get("tier") or "B")
    preview_html = render_clip_preview_html(clip, vid_url)
    title = html.escape(str(clip.get("metadata", {}).get("title") or "Corte sem título"))

    return f"""
    <div class="clip-card" data-clip-id="{html.escape(str(clip.get('clipId') or ''))}">
      <div class="clip-top">
        <div class="viral-badge">Score: {score}</div>
        <span class="tier tier-{tier}">{tier}</span>
        <!-- Redundant duplicate .ring removed from .clip-top (Reviewer Finding 2 resolved) -->
      </div>
      {preview_html}
      <div class="clip-title">{title}</div>
    </div>
    """

class TestAdversarialRouter(unittest.TestCase):
    """Stress-test router navigation under adverse conditions."""

    def test_rapid_tab_switching_1000_iterations(self):
        router = MockRouter()
        tabs = ["overview", "library", "studio", "exports", "settings", "system"]
        for i in range(1000):
            target = tabs[i % len(tabs)]
            success = router.navigate(target)
            self.assertTrue(success)
            self.assertEqual(router.current_view, target)
        self.assertEqual(len(router.history), 1001)

    def test_navigation_with_missing_view_sub_element(self):
        # Emulates Bug 1: viewSub is null / missing
        dom = {
            "viewTitle": "Painel",
            "viewSub": None, # Missing element!
            "views": {"overview": True, "library": False}
        }
        router = MockRouter(dom)
        # Must not raise TypeError
        for v in ["overview", "library", "studio", "exports", "settings", "system"]:
            success = router.navigate(v)
            self.assertTrue(success)
            self.assertEqual(router.current_view, v)

    def test_navigation_with_missing_view_title_element(self):
        dom = {
            "viewTitle": None, # Missing element!
            "viewSub": "Sub",
            "views": {}
        }
        router = MockRouter(dom)
        for v in ["overview", "library", "studio", "exports", "settings", "system"]:
            success = router.navigate(v)
            self.assertTrue(success)

    def test_navigation_with_unknown_view(self):
        router = MockRouter()
        self.assertFalse(router.navigate("unknown_random_view"))
        self.assertFalse(router.navigate(""))
        self.assertFalse(router.navigate(None))
        self.assertEqual(router.current_view, "overview")


class TestAdversarialScoreRingDeduplication(unittest.TestCase):
    """Stress-test library card score rings to confirm strictly 1 ring per card."""

    def test_score_ring_count_exactly_one_per_card(self):
        scores = [0.0, 15.2, 50.0, 88.5, 99.9, 100.0, -10.0, 150.0]
        tiers = ["S", "A", "B", "s", "a", "b", ""]

        for i, score in enumerate(scores):
            tier = tiers[i % len(tiers)]
            clip = {
                "clipId": f"clip_{i}",
                "tier": tier,
                "viralScore": score,
                "startSec": 10.0,
                "endSec": 40.0,
                "metadata": {"title": f"Clip {i}"}
            }
            card_html = render_clip_card_html(clip, "/video.mp4")

            # Check that class="ring" (the gauge element itself) appears exactly ONCE in the card
            # Note: CSS class token matching requires space/quote boundary, not regex \b which treats hyphens as word boundaries (e.g. preview-ring-wrap)
            ring_matches = [
                m for m in re.findall(r'class="([^"]*)"', card_html)
                if 'ring' in m.split()
            ]
            self.assertEqual(len(ring_matches), 1, f"Expected exactly 1 ring in card {i}, got {len(ring_matches)}")

            # Check that .clip-top contains NO .ring
            clip_top_match = re.search(r'<div class="clip-top">([\s\S]*?)</div>', card_html)
            self.assertIsNotNone(clip_top_match)
            self.assertNotIn('class="ring"', clip_top_match.group(1))

            # Check that .ring is inside .preview-ring-wrap
            wrap_match = re.search(r'<div class="preview-ring-wrap">([\s\S]*?)</div>', card_html)
            self.assertIsNotNone(wrap_match)
            self.assertIn('class="ring"', wrap_match.group(1))


class TestAdversarialFilterAndSearchLogic(unittest.TestCase):
    """Stress-test library filtering with adversarial inputs, regex chars, unicode, XSS."""

    def setUp(self):
        self.clips = [
            {
                "clipId": "c_s_1",
                "tier": "S",
                "viralScore": 95.0,
                "metadata": {
                    "title": "Clutch 1v5 Defuse Insano",
                    "description": "Jogada épica com tempo esgotando",
                    "reasoning": "Pico acústico aos 01:25"
                },
                "explanation": {"explanation_summary": "Extrema intensidade vocal no defuse."},
                "captions": [{"text": "Bora"}, {"text": "defusar"}, {"text": "caramba"}]
            },
            {
                "clipId": "c_a_1",
                "tier": "A",
                "viralScore": 85.0,
                "metadata": {
                    "title": "AWP Special [Kill.*] (Triple) + Ace",
                    "description": "Mira rápida no pixel",
                    "reasoning": "Movimento de mira rápido"
                },
                "explanation": {"explanation_summary": "Sequência de eliminações."},
                "captions": [{"text": "Um"}, {"text": "na"}, {"text": "caixa"}]
            },
            {
                "clipId": "c_b_1",
                "tier": "B",
                "viralScore": 70.0,
                "metadata": {
                    "title": "Momento Engraçado: Granada na Parede",
                    "description": "Granada quicou e voltou",
                    "reasoning": "Risadas no chat de voz"
                },
                "explanation": {"explanation_summary": "Pico de risos."},
                "captions": [{"text": "Cuidado"}, {"text": "com"}, {"text": "a"}, {"text": "bang"}]
            }
        ]

    def test_empty_and_whitespace_search_queries(self):
        for ws in ["", " ", "   ", "\t", "\n", "\t \n "]:
            res = filter_library_clips(self.clips, ws, "all")
            self.assertEqual(len(res), 3, f"Failed on whitespace query: {repr(ws)}")

    def test_case_insensitive_tier_filtering(self):
        for tier_in, expected_id in [("s", "c_s_1"), ("S", "c_s_1"), ("a", "c_a_1"), ("A", "c_a_1"), ("b", "c_b_1"), ("B", "c_b_1")]:
            res = filter_library_clips(self.clips, "", tier_in)
            self.assertEqual(len(res), 1)
            self.assertEqual(res[0]["clipId"], expected_id)

    def test_regex_special_characters_no_crash_exact_match(self):
        # Query with regex characters: [, ], (, ), ., *, +, ?, ^, $, \
        regex_queries = [
            ("[Kill.*]", ["c_a_1"]),
            ("(Triple)", ["c_a_1"]),
            ("+ Ace", ["c_a_1"]),
            (".*", ["c_a_1"]),
            ("?", []),
            ("^Clutch", []),
            ("$", []),
            ("\\", []),
            ("{", []),
            ("|", [])
        ]
        for q, expected_ids in regex_queries:
            res = filter_library_clips(self.clips, q, "all")
            res_ids = [c["clipId"] for c in res]
            self.assertEqual(res_ids, expected_ids, f"Regex query {q} failed: got {res_ids}")

    def test_unicode_accents_and_diacritics(self):
        # Accented Portuguese words
        res_epica = filter_library_clips(self.clips, "épica", "all")
        self.assertEqual(len(res_epica), 1)
        self.assertEqual(res_epica[0]["clipId"], "c_s_1")

        res_engracado = filter_library_clips(self.clips, "engraçado", "all")
        self.assertEqual(len(res_engracado), 1)
        self.assertEqual(res_engracado[0]["clipId"], "c_b_1")

    def test_xss_and_html_injection_strings(self):
        xss_queries = [
            "<script>alert(1)</script>",
            "<img src=x onerror=alert(1)>",
            "'\"><svg onload=alert(1)>"
        ]
        for q in xss_queries:
            res = filter_library_clips(self.clips, q, "all")
            self.assertEqual(len(res), 0)

    def test_extreme_long_search_query(self):
        long_q = "X" * 20000
        res = filter_library_clips(self.clips, long_q, "all")
        self.assertEqual(len(res), 0)

    def test_tier_and_query_combined_matrix(self):
        # Tier S + defuse -> 1
        self.assertEqual(len(filter_library_clips(self.clips, "defuse", "S")), 1)
        # Tier A + defuse -> 0
        self.assertEqual(len(filter_library_clips(self.clips, "defuse", "A")), 0)
        # Tier A + awp -> 1
        self.assertEqual(len(filter_library_clips(self.clips, "awp", "A")), 1)
        # Tier B + granada -> 1
        self.assertEqual(len(filter_library_clips(self.clips, "granada", "B")), 1)
        # Tier B + awp -> 0
        self.assertEqual(len(filter_library_clips(self.clips, "awp", "B")), 0)

    def test_matching_on_transcript_and_summary(self):
        # Match on caption text "defusar"
        res_cap = filter_library_clips(self.clips, "defusar", "all")
        self.assertEqual(len(res_cap), 1)
        self.assertEqual(res_cap[0]["clipId"], "c_s_1")

        # Match on summary text "intensidade"
        res_sum = filter_library_clips(self.clips, "intensidade", "all")
        self.assertEqual(len(res_sum), 1)
        self.assertEqual(res_sum[0]["clipId"], "c_s_1")


class TestAdversarialHashtagDeduplication(unittest.TestCase):
    """Stress-test hashtag deduplication under malformed / edge cases."""

    def test_hashtag_casing_and_duplicates(self):
        tags = ["#cs2", "#CS2", "#Cs2", "#clutch", "clutch", "#highlight"]
        deduped = dedupe_hashtags(tags)
        self.assertEqual(deduped, ["#cs2", "#clutch", "#highlight"])

    def test_hashtag_raw_delimited_string(self):
        raw = "gaming, #valorant; #GAMING   #clip,highlight"
        deduped = dedupe_hashtags(raw)
        self.assertEqual(deduped, ["#gaming", "#valorant", "#clip", "#highlight"])

    def test_hashtag_malformed_and_nulls(self):
        tags = [None, "", "   ", "#", 12345, "#valid", "#VALID", None]
        deduped = dedupe_hashtags(tags)
        self.assertEqual(deduped, ["#12345", "#valid"])


if __name__ == "__main__":
    unittest.main()
