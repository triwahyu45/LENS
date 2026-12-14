# Dual-Engine Prompt Grammar (Google Flow & Updream CLI)

## 1. The 10 Credit-Saving Laws

1. **Keyframe-First (0 Video Credits Wasted):** Generate and QA static keyframes in an image model (**Nano Banana** or **Seedream**) using locked character/wardrobe sheets *before* running any video generation. Reject 2D outline bleed or extra fingers at image stage.
2. **Prefer 720p Fast/Lite + Local Upscale:** In Veo 3.1, selecting `1080p`/`4K` or multi-image `referenceImages` forces `8s` duration and multiplies credit burn. Generate `720p` (`4s` or `6s`) in Fast/Lite mode and Lanczos-upscale to `1080p` locally with subtle smartphone sensor grain.
3. **Front-Load `Single Continuous Shot`:** Gemini Omni 1.2 Flash cuts into multiple random shots by default. Always open with: `In a single continuous unbroken handheld shot. No scene cuts.`
4. **One Action + One Camera Move Per Clip:** Veo 3.1 weights opening tokens highest. Combining 3 story beats or conflicting camera moves (`dolly in while rapid panning`) causes limb morphing and wasted renders.
5. **First + Last Frame Interpolation for 180° Motion:** When start and end poses differ substantially (back-to-front turn, hand-grab to tilt-up, pour to clink), generate *both* endpoints as consistent stills and use `First + Last Frame` (`<= 10s` max).
6. **Never Generate UI or Post-FX In-Model:** Never ask video models to draw `0.5x` camera grids, AF boxes, white flashes, or eyelid blink bars—they warp and melt across frames. Generate 100% clean plates; composite FX deterministically in FFmpeg.
7. **Zero Quotation Marks (`"`) Around Props/Text:** Veo and Omni parse `"..."` as spoken dialogue or burned-in subtitles. Write `silver number-3 hairclip`, never `"3"`. Always specify ambient audio only (`Audio: quiet ocean waves and breeze only, no dialogue, no music. No subtitles, no text overlays.`).
8. **Strict `allow_adult` & Positive Phrasing:** Always describe characters as `young adult` and avoid trigger words like `"girl"`, `"teen"`, or `"intimate"`. Avoid pink-elephant negatives (`"no crowd"`) in the positive description body.
9. **Explicit 3D-in-Live-Action Blend Tokens:** Anchor both sides so the world never turns into cartoon and the character never loses stylization:
   `lineless 3D stylized anime young adult woman (Unreal Engine 5 PBR shading, smooth sculpted edges, zero 2D black outlines) seamlessly integrated into authentic live-action handheld smartphone footage, with real-world directional light bounce and physical contact shadows.`
10. **Native Slow-Mo vs FFmpeg Post-Speed:** Generate slow-motion (`silky dreamy slow motion`) **natively in-model** whenever hair, rain, wind, cloth, or fireworks move slowly (prevents optical-flow tearing). Defer speed-ups (`2x` whip-dash), beat trims (`±5–10%`), and `4–6%` subpixel push-ins to FFmpeg.

---

## 2. Engine-Specific Syntax & Limits

### Google Flow (`Nano Banana`, `Veo 3.1`, `Omni 1.2 Flash`)
- **Veo 3.1:** `4s`, `6s`, `8s` (`8s` forced for `1080p`/`4K` or `referenceImages`); native `24fps`; `personGeneration="allow_adult"` for I2V/Interpolation.
- **Omni 1.2 Flash:** `3s–15s` (`3s–10s` for First+Last Frame interpolation); binds images via natural language order in `input` (never legacy `<FIRST_FRAME>` XML tags).
- **Prompt Slot Order:**
  `[1. Continuous Shot, Lens Focal Length & Camera Motion] + [2. Identity & Wardrobe Lock + 3D-in-Real Blend] + [3. Single Action & Micro-Acting] + [4. Lighting Temperature, Rim Light, Contact Shadows & Optics] + [5. Ambient Audio & Clean Tail]`

### Updream CLI (`updream.cn` — `Seedance` / `Seedream`)
- **Auth & Credit Check:** Store key in `$UPDREAM_API_KEY`; inspect balance and model rates via `updream auth status --human` before submitting renders.
- **Free Tier Caveat:** Free outputs may stamp a top-left `Created in updream` watermark—keep critical framing inside safe margins or use Pro/clean tiers for production masters.
- **Strength:** Excellent real-world V2V character replacement and Seedance multi-beat consistency when paired with clean front/side/back character turnaround anchors.

---

## 3. Multi-View 3D Dataset Extraction SOP
To double every video shoot as a clean multi-view 3D character reference bank:
1. **Separate Optical Roles:** Exclude `13–14mm` (`0.5x`) ultrawide shots from 3D datasets (perspective distortion warps facial proportions). Harvest only **`35–50mm` normal/portrait** clips and neutral indoor (`5000K`) or soft dusk clips.
2. **Design 180° Turnaround Clips:** Pair a `Back` keyframe (`First Frame`) and `Front / 3/4` keyframe (`Last Frame`) to force smooth rotation through `back -> rear3quarter -> side -> 3quarter -> front`.
3. **Export Clean Frames:** Extract non-blurred (`laplacian_var > 0.8 * median`), unoccluded frames into `dataset_3d/{front,3quarter,side,rear3quarter,back}/`.
