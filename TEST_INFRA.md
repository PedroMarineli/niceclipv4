# E2E Test Infra: NiceClip Studio Frontend Refactor

## Test Philosophy
- Opaque-box, requirement-driven verification derived directly from `ORIGINAL_REQUEST.md` and user-facing specifications.
- Validates the live running application at `http://localhost:3000` served via Nginx and Docker.
- Verifies zero uncaught exceptions in Chrome DevTools console logs across all 6 views (`overview`, `library`, `studio`, `exports`, `settings`, `system`).
- Validates complete UI and interaction flows via Chrome DevTools and automated test scripts.

## Feature Inventory Mapping
| # | Feature Key | Feature Name | Tier 1 | Tier 2 | Tier 3 | Tier 4 |
|---|-------------|--------------|:------:|:------:|:------:|:------:|
| 1 | `FEAT_01` | Tab Navigation & Router | 5 | 5 | ✓ | ✓ |
| 2 | `FEAT_02` | Studio Start/End Number Inputs | 5 | 5 | ✓ | ✓ |
| 3 | `FEAT_03` | Hashtag Deduplication | 5 | 5 | ✓ | ✓ |
| 4 | `FEAT_04` | Optimized Video Loading & Range Requests | 5 | 5 | ✓ | ✓ |
| 5 | `FEAT_05` | Dark Luxury Obsidian Design System & Tokens | 5 | 5 | ✓ | ✓ |
| 6 | `FEAT_06` | Semantic HTML5 Shell & Header | 5 | 5 | ✓ | ✓ |
| 7 | `FEAT_07` | Modular JavaScript ES Architecture | 5 | 5 | ✓ | ✓ |
| 8 | `FEAT_08` | Overview View & Ingestion | 5 | 5 | ✓ | ✓ |
| 9 | `FEAT_09` | Library Grouped Lives & Viral Rings | 5 | 5 | ✓ | ✓ |
| 10 | `FEAT_10` | Studio 9:16 Phone Mockup | 5 | 5 | ✓ | ✓ |
| 11 | `FEAT_11` | Facecam Drag/Resize & Corner Presets | 5 | 5 | ✓ | ✓ |
| 12 | `FEAT_12` | Live Sync Audio Delay Calibration | 5 | 5 | ✓ | ✓ |
| 13 | `FEAT_13` | Dynamic Karaoke Subtitle Overlay & Presets | 5 | 5 | ✓ | ✓ |
| 14 | `FEAT_14` | Studio Timeline Scrubbing & Nudge | 5 | 5 | ✓ | ✓ |
| 15 | `FEAT_15` | Studio Render Action | 5 | 5 | ✓ | ✓ |
| 16 | `FEAT_16` | Exports Gallery & Downloads | 5 | 5 | ✓ | ✓ |
| 17 | `FEAT_17` | Settings View & LLM Test | 5 | 5 | ✓ | ✓ |
| 18 | `FEAT_18` | System Diagnostics & Cache | 5 | 5 | ✓ | ✓ |
| 19 | `FEAT_19` | Onboarding Wizard & Quick Modals | 5 | 5 | ✓ | ✓ |
| 20 | `FEAT_20` | Favicon 404 Elimination | 5 | 5 | ✓ | ✓ |
| 21 | `FEAT_21` | DevTools Console Zero Errors Audit | 5 | 5 | ✓ | ✓ |

## Test Architecture
- Directory: `tests/e2e_frontend/`
- Test Runner: Python standard library test runner using HTTP, WebSocket, and Chrome DevTools MCP automation.
- Pass/Fail Semantics: Exit code 0 if 100% tests pass and zero console errors recorded; non-zero on any assertion error.

## Real-World Application Scenarios (Tier 4)
| # | Scenario | Features Exercised | Complexity |
|---|----------|--------------------|------------|
| 1 | Complete 4-Step Creator Journey: Overview -> Library -> Studio -> Exports | F01, F06, F08, F09, F10, F16 | High |
| 2 | Studio 9:16 Fine-Tuning: Facecam alignment, Karaoke preset switch, Live Sync audio offset | F02, F10, F11, F12, F13, F14 | High |
| 3 | Library Rapid Search, Tier Filtering & Lazy Video Buffer verification | F03, F04, F09 | Medium |
| 4 | Settings & System Diagnostics: LLM test, Whisper config, Redis telemetry | F17, F18, F19 | Medium |
| 5 | Clean Tab Navigation with URL hash sync and zero browser console errors | F01, F20, F21 | High |

## Coverage Thresholds
- Tier 1: >= 5 per feature
- Tier 2: >= 5 per feature
- Tier 3: Pairwise coverage of major feature interactions
- Tier 4: >= 5 realistic application scenarios
