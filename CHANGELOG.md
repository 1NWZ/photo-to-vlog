# Changelog

## 0.3.0 — 2026-12-15

- Shortened the default vlog to 6 seconds and the supported range to 5–8 seconds.
- Updated shot pacing, the optional fal runner, examples, and evaluation cases for the shorter clips. Live video and audio quality remain untested.

## 0.2.0 — 2026-12-15

- Made the rendered vlog the default deliverable. The skill passes the shot plan to a connected video model and waits for a finished video.
- Added an optional, public fal/Kling runner with native audio, a resumable queue receipt, and MP4 duration and track checks.
- Kept prompt-only output for explicit requests and added render workflow scenarios and offline tests. Live video and audio quality remain untested.

## 0.1.0 — 2026-12-15

- Added the portable Agent Skills entry point for an 8–15 second single-photo vlog prompt with shot timing, continuity anchors, camera directions, music, and scene sounds.
- Added English and Simplified Chinese documentation, an MIT license, five reference guides, and three original, text-only examples.
- Added 12 evaluation cases with prompt pass criteria and a separate rubric for future video verification.
- Video model rendering and audio quality remain untested.
