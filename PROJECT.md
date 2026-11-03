# Project: NiceClip Studio Frontend Refactor

## Architecture
The NiceClip Studio frontend in `flutter-niceclip-studio/web_dist/` is a production-grade Web application served statically via Nginx on port 3000, connecting directly to `go-niceclip-gateway` on port 8000 (REST) and `ws://localhost:8000/api/ws/events` (WebSockets).

```mermaid
flowchart TD
    Browser["Creator Browser (http://localhost:3000)"]
    
    subgraph Frontend ["flutter-niceclip-studio/web_dist/ (Static Nginx :3000)"]
        Index["index.html (Semantic HTML5 Shell)"]
        AppCSS["app.css (Dark Luxury Obsidian Design System)"]
        
        subgraph JS ["ES Modules (js/)"]
            Main["main.js (Bootloader)"]
            Router["router.js (Defensive Tab Router & Stepper)"]
            State["state.js (Reactive Store & Subscribers)"]
            API["api.js (REST Fetch Client)"]
            WS["ws.js (WebSocket Client with Backoff Reconnect)"]
            Utils["utils.js (Sanitizers, Time Formats, Dedupe)"]
            
            subgraph UI ["ui/"]
                Toast["toast.js (Floating Alerts)"]
                Modal["modal.js (Native Dialogs)"]
                Player["player.js (Lazy Preview & Socket Pool Optimizer)"]
            end
            
            subgraph Views ["views/"]
                VOverview["overview.js (Import VOD, Dropzone, Pipeline)"]
                VLibrary["library.js (Grouped Lives, Viral Rings, Filters)"]
                VStudio["studio.js (9:16 Phone Mockup, Facecam, Audio Live Sync, Karaokê, Timeline)"]
                VExports["exports.js (Rendered 9:16 Gallery, Player, Downloads)"]
                VSettings["settings.js (Whisper, LLM Test, yt-dlp)"]
                VSystem["system.js (Hardware Diagnostics, Redis, Cache)"]
            end
        end
    end
    
    subgraph Gateway ["go-niceclip-gateway (:8000)"]
        REST["REST API (35 Endpoints)"]
        WSHub["WebSocket Hub (/api/ws/events)"]
        MediaStream["Media Streamer (/media/*, HTTP 206 Partial Content)"]
    end
    
    Browser --> Index
    Index --> AppCSS
    Index --> Main
    Main --> Router
    Main --> WS
    WS -->|WebSocket| WSHub
    API -->|Fetch CORS| REST
    Player -->|HTTP 206 Range| MediaStream
```

## Feature Inventory
| # | Feature | Description | Milestone | Source |
|---|---------|-------------|-----------|--------|
| 1 | Navigation Break Fix (`#viewSub`) | Fix `TypeError: Cannot set properties of null (setting 'textContent')` by adding `#viewSub` in `index.html` and defensive routing in `router.js` | M1 | ORIGINAL_REQUEST §R1, Codebase Explorer |
| 2 | Studio Start/End Input Format Fix | Fix `validity.stepMismatch` by setting `step="any"`/`step="0.01"` and formatted numbers (`.toFixed(2)`) | M1 | ORIGINAL_REQUEST §R1, Codebase Explorer |
| 3 | Hashtag Deduplication | Normalization and deduplication utility (`dedupeHashtags`) using case-insensitive `Set` | M1 | ORIGINAL_REQUEST §R1, Codebase Explorer |
| 4 | Range Connection Saturation Fix | Lazy video loading, `preload="none"`, and `IntersectionObserver` / hover preview preventing HTTP 206 saturation and scroll freeze | M1 | ORIGINAL_REQUEST §R1, Codebase Explorer |
| 5 | Dark Luxury Obsidian Design System | Palette (`--bg-0: #0B0D14`, `--bg-1: #121622`), glassmorphism (`backdrop-filter: blur(16px)`), subtle borders (`rgba(255,255,255,0.08)`), accents | M2 | ORIGINAL_REQUEST §R2, Spec Miner |
| 6 | Semantic HTML5 Shell Overhaul | Overhaul `index.html` with modern semantic structure, topbar, 4-step stepper, 6 view containers, toasts, and dialogs | M2 | ORIGINAL_REQUEST §R2, Spec Miner |
| 7 | Modular JavaScript Core Architecture | Decoupled ES module architecture (`config.js`, `utils.js`, `state.js`, `api.js`, `ws.js`, `router.js`, `ui/`, `main.js`) | M1 | ORIGINAL_REQUEST §R2, Codebase Explorer |
| 8 | Overview View Implementation | Clean import section (VOD URL / Dropzone upload), real-time pipeline status cards, metrics, and WS event feed | M2 | ORIGINAL_REQUEST §R2, Spec Miner |
| 9 | Library View Implementation | Clip cards grouped by live session, animated circular viral score gauge, deduplicated tags, real-time search & tier (S/A/B) filters | M2 | ORIGINAL_REQUEST §R2, Spec Miner |
| 10 | Studio 9:16 Phone Mockup Frame | Realistic smartphone frame preview with bezel, notch/camera, and 9:16 vertical ratio | M3 | ORIGINAL_REQUEST §R2, Spec Miner |
| 11 | Interactive Facecam Crop Tool | Draggable/resizable canvas bounding box, boundary clamping, 4 corner quick-alignment presets, and apply-to-all-clips | M3 | ORIGINAL_REQUEST §R2, Spec Miner |
| 12 | Live Sync Web Audio Delay Calibration | Calibrated audio delay (-2.0s to +6.0s, presets 0s, +1.5s, +2.5s, +3.0s Live Sync) via Web Audio API `AudioContext` & `DelayNode` | M3 | ORIGINAL_REQUEST §R2, Spec Miner |
| 13 | Dynamic Karaoke Subtitle Overlay | Karaoke overlay supporting presets (`MrBeast`, `Neon`, `Clean`, `Bold`), word-level sync, pop-in animation, and high contrast | M3 | ORIGINAL_REQUEST §R2, Spec Miner |
| 14 | Interactive Studio Timeline | Scrubbing timeline, RMS waveform, playhead drag, word-level click seeking, precision nudge controls (-0.5s / +0.5s) | M3 | ORIGINAL_REQUEST §R2, Spec Miner |
| 15 | Studio Background Render Trigger | Submit vertical 9:16 render (`POST /api/clips/:id/render?async=true`) with progress tracking | M3 | ORIGINAL_REQUEST §R2, Spec Miner |
| 16 | Exports Gallery View | Gallery of completed 9:16 vertical videos, playable inline preview player, and direct download links | M2 | ORIGINAL_REQUEST §R2, Spec Miner |
| 17 | Settings View Implementation | Persisted configuration forms (Whisper models, LLM connection test, yt-dlp, curation thresholds) | M2 | ORIGINAL_REQUEST §R2, Backend Explorer |
| 18 | System View Implementation | Service health indicators, Redis queue depth bars, disk cache purger, hardware diagnostics | M2 | ORIGINAL_REQUEST §R2, Backend Explorer |
| 19 | Modals (Onboarding & Quick Settings) | Setup wizard 4-step modal and quick hardware/AI dialog using native `<dialog>` | M2 | ORIGINAL_REQUEST §R2, Spec Miner |
| 20 | Favicon 404 Resolution | Inline SVG favicon link eliminating 404 console errors | M1 | Spec Miner |
| 21 | Zero Console Errors Verification | Chrome DevTools inspection across all 6 views with zero uncaught exceptions | M4 | ORIGINAL_REQUEST §R3 |
| 22 | Studio Playback & Facecam Sync Verification | Validation of video playback, Facecam alignment, and Web Audio sync in browser | M4 | ORIGINAL_REQUEST §R3 |
| 23 | Subtitle Preset Switching Verification | Verification of MrBeast, Neon, Clean, and Bold styles rendering in DOM | M4 | ORIGINAL_REQUEST §R3 |
| 24 | Studio Timeline Scrubbing Verification | Validation of timeline scrubber, playhead drag, and nudge buttons | M4 | ORIGINAL_REQUEST §R3 |
| 25 | Library Filtering & Search Verification | Validation of text search, tier chips (S/A/B), and live group toggles | M4 | ORIGINAL_REQUEST §R3 |
| 26 | Exports Display & Download Verification | Validation of exports cards, inline player, and download actions | M4 | ORIGINAL_REQUEST §R3 |
| 27 | Visual Design & Responsive Layout Audit | Chrome DevTools screenshot audit confirming Dark Luxury Obsidian styling | M4 | ORIGINAL_REQUEST §R3 |

## Milestones
| # | Name | Scope | Dependencies | Status | Key Outputs |
|---|------|-------|-------------|--------|-------------|
| M1 | Functional Bug Fixes & Modular JS Core Architecture | `web_dist/js/config.js`, `utils.js`, `state.js`, `api.js`, `ws.js`, `router.js`, `ui/toast.js`, `ui/modal.js`, `ui/player.js`, `main.js`, and `views/*` | none | DONE | 16 ES modules created, R1 bugs 1-5 fixed, 16/16 node checks passed, 231/231 E2E tests passed, Auditor CLEAN, Challengers/Reviewers APPROVE |
| M2 | Dark Luxury Obsidian Design System & Core Views | `web_dist/index.html`, `app.css`, `js/views/overview.js`, `library.js`, `exports.js`, `settings.js`, `system.js` | M1 | DONE | Obsidian tokens (#0B0D14, #121622), semantic HTML5 shell, core views deployed, container synced, duplicate ring removed, 231/231 E2E tests pass, 0 console errors, Auditor CLEAN, Challengers/Reviewers APPROVE |
| M3 | Studio 9:16 Interactive Tools & Live Sync Engine | `web_dist/js/views/studio.js`, phone frame, Facecam crop, Live Sync audio delay, karaoke subtitles, timeline | M1, M2 | IN_PROGRESS | |
| M4 | E2E Browser Verification & DevTools Hardening | Browser automation, Chrome DevTools console audit, screenshot capture, interactive flow validation | M1, M2, M3, TEST_READY | PLANNED | |

## Interface Contracts

### Router Contract (`js/router.js`)
- `navigate(viewName, afterCallback)`:
  - Updates navigation buttons `.nav-btn` and stepper indicator `.step-btn`.
  - Safely sets `#viewTitle.textContent = VIEW_META[viewName][0]`.
  - Defensively sets `#viewSub.textContent = VIEW_META[viewName][1]` (checks if `#viewSub` exists).
  - Toggles `hidden` attribute across all `.view` sections.
  - Slashes hash in `location.hash`.
  - Executes `afterCallback?.()`.

### State Contract (`js/state.js`)
- `getState()`: Returns immutable or deep copy snapshot of application state.
- `setState(patch)`: Merges partial state patch and notifies registered subscribers.
- `subscribe(sliceKey, callback)`: Registers reactive change listener for specific state keys (`view`, `lives`, `clipIndex`, `studio`, `exports`, `jobs`, `config`, `snapshot`).

### Video Player Optimizer (`js/ui/player.js`)
- Card previews in Library do NOT set `src` or use `preload="metadata"` by default.
- Cards mount lightweight poster image or placeholder with viral score ring.
- Video stream (`src="${vidUrl}#t=${start},${end}"`) is attached only on pointer hover or user click.
- On mouse leave or card unmount: video is paused, `src` cleared, and `video.load()` called to immediately release socket and decoder resources.

### Facecam Crop Contract (`js/views/studio.js`)
- Facecam coordinates: normalized `0.0 <= x <= 1.0`, `0.0 <= y <= 1.0`, `0.0 < width <= 1.0`, `0.0 < height <= 1.0`.
- Preset corners:
  - Top-Left: `x: 0.02, y: 0.02, width: 0.30, height: 0.30`
  - Top-Right: `x: 0.68, y: 0.02, width: 0.30, height: 0.30`
  - Bottom-Left: `x: 0.02, y: 0.68, width: 0.30, height: 0.30`
  - Bottom-Right: `x: 0.68, y: 0.68, width: 0.30, height: 0.30`
- Boundary clamping: `Math.min(1 - width, Math.max(0, x))`.

### Live Sync Web Audio Contract (`js/views/studio.js`)
- Video element maintains `crossorigin="anonymous"`.
- When `|audioOffsetSec| < 0.01`: Native audio plays directly through video element.
- When `audioOffsetSec >= 0.01`: Audio routed through `AudioContext.createMediaElementSource(video)` -> `DelayNode.delayTime.value = offset` -> `audioCtx.destination`.

## Code Layout
- `flutter-niceclip-studio/web_dist/js/config.js`, `utils.js`, `state.js`, `api.js`, `ws.js`, `router.js`, `ui/*`, `main.js`: Owned by M1 Worker.
- `flutter-niceclip-studio/web_dist/index.html`, `app.css`, `js/views/overview.js`, `library.js`, `exports.js`, `settings.js`, `system.js`: Owned by M2 Worker.
- `flutter-niceclip-studio/web_dist/js/views/studio.js`: Owned by M3 Worker.
- `tests/e2e_frontend/`: Owned by E2E Testing Track & M4.
