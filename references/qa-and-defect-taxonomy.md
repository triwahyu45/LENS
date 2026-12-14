# Generative QA & Defect Taxonomy

## 1. Keyframe & Raw Video Defect Checklist
Inspect every generated keyframe and a 4-frame contact sheet of every raw AI clip before compositing:

| Defect | Cause | Action |
| :--- | :--- | :--- |
| **2D black ink outline bleed** | Legacy 2D sheet mixed into references or weak 3D PBR phrasing | Purge 2D sheet from inputs; regenerate from verified 3D lineless anchor |
| **Sleeveless / open-armpit drift** | Ambiguous inner-top wording (`tank top`, `camisole`) | Lock `proper relaxed short-sleeve T-shirt covering shoulders and upper arms` |
| **Accessory side-flip** | Hairclip jumps left<->right during turns | Enforce `pinned strictly on left temple` + supply `First + Last Frame` turnaround |
| **Fused / 6-finger hands** | Rapid hand motion or multi-beat prompt | Simplify to 1 static/slow hand gesture; mask or trim bad frames |
| **Gibberish background signs** | Unconstrained storefront/street text | Keep signs out-of-focus (`shallow DOF`) or specify exact short text without quotes |
| **AI-melted `0.5x` UI** | Asking video gen to render camera HUD | Strip HUD from prompt; composite crisp vector RGBA UI in FFmpeg |
| **Unexpected scene cut** | Default Omni multi-shot behavior | Prepend `In a single continuous unbroken shot. No scene cuts.` |
| **Unwanted subtitles / lip-flap** | Quotes in prompt or empty audio clause | Remove quotes; add `Audio: <ambient> only, no dialogue. No subtitles.` |

---

## 2. Final Delivery QA Gate (`[REF | GEN]` Parity)
1. **Container & Loudness (`verify_loop_seam.py`):**
   - `1080×1920` (or `1920×1080`), strict `30`/`60fps` CFR, `h264`, `yuv420p`, `bt709`, `+faststart`, duration `<= 59.0s`.
   - Integrated loudness `-14.0 ± 1.0 LUFS`, True Peak `<= -1.0 dBTP`.
2. **Loop Boundary Audit:**
   - Extract `Frame N-5..N` and `Frame 1..6` and inspect visually: confirm `Frame N` is `#000000` (or seamless bokeh match), `Frame 1` is opening cleanly (`>= 10%` slit, no multi-frame black dead-air), and color warmth bridges smoothly across the blink.
3. **9:16 Safe-Zone Audit:**
   - Verify `0.5x | 1 | 3` zoom pills (`y ≈ 74% H`) and shutter thumbnail (`y <= 1660px`) clear platform caption/like overlays cleanly.
4. **Cadence Audit:**
   - Scrub motion-heavy and slow-mo segments on contact sheets to verify zero 24->30fps 3:2 pulldown stutter and zero optical-flow hair tearing.
