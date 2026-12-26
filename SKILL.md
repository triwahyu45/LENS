---
name: lens
description: "PRIMARY Generative Hybrid Cinema & Real-to-Anime POV suite: 0-drop forensics, Keyframe-First Flow (Nano Banana/Veo/Omni) & Updream Seedance prompts, FFmpeg micro-FX, infinite loops & 3D turnarounds. Use when generating hybrid AI cinema clips, keyframe sheets, or seamless POV loops. NOT for code-driven MV/Remotion (studio), Katana JSON (director/samurai), Blender PBR (atelier), or VRM rigs (kagami)."
license: MIT
compatibility: Python 3.10+, FFmpeg 6.1+, yt-dlp, Pillow, NumPy
---

# LENS — Generative Hybrid Cinema & Real-to-Anime POV Suite

End-to-end production discipline for hybrid live-action POV × stylized 3D/anime AI video: forensic deconstruction, zero-waste Dual-Engine generation (**Google Flow** + **Updream CLI**), deterministic **FFmpeg** post-FX, seamless infinite loops, and multi-view 3D dataset extraction.

- **Sibling Boundaries:** **`STUDIO`** owns local code-driven video (HTML/Remotion/Three.js); **`DIRECTOR`/`SAMURAI`** own Katana `scene_spec.json` specs; **`ATELIER`** owns Blender PBR; **`KAGAMI`** owns VRoid/VRM rigging; **`SONIC`** owns TTS, `earshot` SFX, and `-14 LUFS` audio mastering.

---

## 5-Stage Zero-Waste Pipeline
- **Golden Starter**: [`templates/keyframe_shot_sheet.json`](templates/keyframe_shot_sheet.json) (character/wardrobe lock + keyframe-first shot sheet template).

1. **Forensics First (0-Drop Extraction):** Download reference via `yt-dlp`, extract every frame (`-vsync 0`) into numbered 5×5 contact sheets, and run per-frame telemetry (cuts, Laplacian sharpness, top/bottom luma, optical-flow cadence, color grade, and 0.25s STFT audio EQ). Never assume slow-mo, transitions, or source technique from casual playback. -> [`references/frame-forensics-rubric.md`](references/frame-forensics-rubric.md)
2. **Keyframe-First Lock (0 Video Credits):** Build a modular character/wardrobe sheet (`Head & Accessories` + `Base Outfit` + `Outerwear/Bottoms`) in Nano Banana / Seedream first. Audit anatomy, garment sleeves, side-locked accessories, and zero-outline 3D PBR shading before spending a single video credit.
3. **Physics-Accurate Clip Generation:** Split storyboard into native engine limits (`4s`/`6s`/`8s` Veo 3.1 Fast 720p or `4s`/`8s` Omni 1.2 Flash / Updream Seedance), lock `Single continuous unbroken shot`, use `First + Last Frame` interpolation for 180° turnarounds, and bake dreamy slow-mo natively in-model while deferring speed-ups (`2x`) and post-FX to FFmpeg. -> [`references/dual-engine-prompt-grammar.md`](references/dual-engine-prompt-grammar.md)
4. **Deterministic FFmpeg Micro-FX & Infinite Loop:** Render curved elliptical eyelid blinks, beat-synced Gaussian defocus pulses, safe-zone-lifted `0.5x` viewfinder UI, shutter flash thumbnails, circular disc bokeh racks, optical-flow `24->30fps` CFR conversion, and the **Eyelid-Blink Snooze Infinite Loop** + `0.50s` audio reverb wrap. -> [`references/ffmpeg-microfx-and-loops.md`](references/ffmpeg-microfx-and-loops.md)
5. **QA & 3D Dataset Harvest:** Run `scripts/verify_loop_seam.py`, inspect multi-frame contact sheets (`[REF | GEN]`), audit generative defects, and harvest clean 35–50mm turnaround frames (`front`, `3quarter`, `side`, `rear3quarter`, `back`). -> [`references/qa-and-defect-taxonomy.md`](references/qa-and-defect-taxonomy.md)

---

## Verified Commands, Env Vars & Delivery Gates

- **Auth & Profiles (Env Vars Only):**
  - Google Flow headless Chrome: `$AGY_PLAYWRIGHT_PROFILE` (`headless=True`, `channel="chrome"`).
  - Updream CLI: `$UPDREAM_API_KEY` (`updream auth status --human` to check free/paid credit balance before generating).
- **Zero-Drop Frame Extraction:** `ffmpeg -i ref.mp4 -vsync 0 frames/f%04d.png`
- **Delivery Verification (`<=59s` Shorts/Reels/TikTok):**
  `python -B scripts/verify_loop_seam.py --video <final.mp4> --max-duration 59`
  Must pass `1080x1920` (or `1920x1080`), strict `30`/`60fps` CFR, `h264`, `bt709`, `+faststart`, `-14.0 ± 1.0 LUFS`, `<= -1.0 dBTP`, and seamless loop seam (`Frame-N -> Frame-1`).

---

## Dead-Ends, Pitfalls & Verified Fixes

- **[Omni 1.2 Flash multi-shot cuts] ->** Default mode invents random scene cuts **->** Lead prompt with `In a single continuous unbroken shot. No scene cuts.`
- **[Quoted text in prompts] ->** Veo/Omni parses `"..."` as spoken dialogue or burned-in subtitles **->** Never quote props/numbers (write `silver number-3 hairclip`, never `"3"`); end with `Audio: <ambient> only, no dialogue, no music. No subtitles, no text overlays.`
- **[I2V safety-filter rejections] ->** `personGeneration` enforces `allow_adult`; words like `"girl"` or `"intimate"` trigger false blocks **->** Always specify `young adult` and positive physical/optical framing (`close-up eye-level POV`).
- **[Pink-elephant negative phrasing] ->** `"no crowd"` or `"no 2D outlines"` inside positive body triggers the forbidden element **->** Describe positively (`quiet empty street`, `smooth sculpted 3D PBR surfaces`); keep short `No ...` constraints at the tail only.
- **[Prompting UI/FX in video gen] ->** Camera grids (`0.5x`), AF boxes, flashes, and blink bars melt across frames **->** Generate 100% clean plates; composite all UI & micro-FX deterministically in FFmpeg.
- **[2D sheet outline/garment bleed] ->** Mixing an old 2D outlined or sleeveless reference sheet poisons 3D lineless output **->** Retire/quarantine legacy 2D sheets; chain only verified 3D lineless sheets.
- **[24fps -> 30fps pulldown judder] ->** Naive `fps=30` duplicates every 4th frame (visible 20% stutter) **->** Use optical-flow `24->30fps` interpolation verified artifact-free on contact sheets.
- **[FFmpeg `drawbox h=0` crash & 9:16 caption collision] ->** `drawbox` fails on zero-height bars and TikTok/Reels captions hide bottom-edge UI **->** Use pre-rendered curved elliptical PNG alpha masks + lift `0.5x` pills to `y ≈ 74% H` (`~1420px`) and thumbnails above `y = 1660px`.

---

## Token-Saving Shortcuts

- Draft keyframe turnaround anchors in low-cost image generators **0 video credits** before touching Veo/Seedance; use `720p` Fast/Lite + local Lanczos `1080p` upscale rather than paying 1080p/4K video credit multipliers.
- Deduplicate cached clips by hash/inspect 4-frame probes via read-only subagent before regenerating scenes.
- Keep `SKILL.md` lean; load `references/*.md` only for the active pipeline stage.

---

## Reference Sub-Modules

- [`references/frame-forensics-rubric.md`](references/frame-forensics-rubric.md) — 0-drop frame/sheet extraction, optical telemetry, slow-mo cadence proof, & 0.25s STFT audio forensics.
- [`references/dual-engine-prompt-grammar.md`](references/dual-engine-prompt-grammar.md) — 10 Credit-Saving Laws for Google Flow (`Nano Banana`, `Veo 3.1`, `Omni 1.2 Flash`) & Updream CLI (`Seedance`), First+Last interpolation, & 3D dataset turnarounds.
- [`references/ffmpeg-microfx-and-loops.md`](references/ffmpeg-microfx-and-loops.md) — Exact filter math for curved eyelid blinks, Gaussian blur pulses, 9:16 safe-zone `0.5x` UI, shutter flash fly-in, circular disc bokeh, & infinite snooze loop + audio reverb wrap.
- [`references/qa-and-defect-taxonomy.md`](references/qa-and-defect-taxonomy.md) — Generative artifact checklist, `[REF | GEN]` parity audit, & salvage/retry matrix.

---

## Quick Workflow

1. Extract reference frames (`ffmpeg -i ref.mp4 -vsync 0 frames/f%04d.png`) and inspect contact sheets before planning.
2. Fill [`templates/keyframe_shot_sheet.json`](templates/keyframe_shot_sheet.json) and lock character/wardrobe keyframes first (0 video credits).
3. Generate clean single-shot clips (`4s`/`6s`/`8s`) without prompted UI overlays or quoted text.
4. Composite micro-FX/loop in FFmpeg and pass `python -B scripts/verify_loop_seam.py --video out.mp4 --max-duration 59`.

## Example Prompt → Output

- *Prompt:* "Turn this 6s POV reference into a seamless 30fps loop with blink transition."
- *Output:* Filled `keyframe_shot_sheet.json`, clean Veo/Seedance prompt, FFmpeg micro-FX render, and `python -B scripts/verify_loop_seam.py --video out.mp4 --max-duration 59` passing.

## Mandatory Self-Audit

Before delivering any generated video or character bible:
1. Run `python -B scripts/verify_loop_seam.py --video <out.mp4> --max-duration 59` (compact JSON pass).
2. Extract a multi-frame contact sheet directly from the final `.mp4` (plus boundary frames `N-6..N` and `1..7`) and inspect via `read_file` for zero black dead-air, zero outline/sleeve drift, clean 5-finger hands, and safe-zone clearance.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. target look (`Real-to-Anime POV / Hybrid Cinema / Micro-FX`), keyframe model, and aspect ratio) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: LENS` (or `Skill: LENS (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code Projects)
- Auto `git init` + binary-safe `.gitignore` (raw `.mp4`, extracted frames, contact sheets, `.env*`) if missing, and create structured `git commit` (`feat:`/`fix:`/`chore:`) after every verified prompt/filter/QA script iteration.

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill LENS --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).