# Deterministic FFmpeg Micro-FX & Seamless Infinite Loops

## 1. 24fps -> 30/60fps Clean CFR Rule
Generative clips (Veo 3.1 / Omni) output `24fps`. **Never** apply naive `fps=30` frame-duplication (creates 20% 3:2 pulldown stutter).
- Upscale `720p -> 1080p` via `scale=1080:1920:flags=lanczos` + subtle sensor grain matching (`noise=alls=3:allf=t`).
- Interpolate `24 -> 30fps` cleanly via optical flow (`minterpolate` or RIFE), then inspect contact sheets around hands and hair edges before assembly.
- Always enforce BT.709 color (`scale=in_color_matrix=bt601:out_color_matrix=bt709` when converting full-range captures; tag `-colorspace bt709 -color_primaries bt709 -color_trc bt709`), `yuv420p`, and `-movflags +faststart`.

---

## 2. Curved Elliptical Eyelid Blink (Zero `drawbox h=0` Crashes)
Authentic POV blinks are **curved almond/elliptical apertures** (corners close faster than the center, soft `~3–4%` height feathering) coupled with progressive Gaussian defocus as the opening narrows.

Pre-render supersampled RGBA alpha-mask PNGs per transition frame with Pillow/NumPy using:
$$y_{\text{half}}(x, p) = H_{\text{half}} \cdot p \cdot \left(1 - 0.4 \cdot \left(\frac{x - W/2}{W/2}\right)^2\right)$$
where $p \in [0, 1]$ is eyelid openness (`1.0` = open, `0.0` = closed black) and coupled blur radius is $\sigma(p) = 20 \cdot (1 - p)^2$.

Three canonical timing presets at `30fps` (double frame counts for `60fps`):
- **Full Blink (`8f`):** `5f` close (`p: 1.0 -> 0.16`) -> `2f` `#000000` -> `1f` dark blurred open -> `1.0`.
- **Open-Only Reveal (`5f`):** Hard cut directly to `p = 0.10` slit on new scene -> `4f` ease-out open to `1.0`.
- **Zero-Black Slit Match-Cut (`8f`):** `3f` close (`p: 1.0 -> 0.40`) -> hard cut at `p = 0.08` blurred slit (zero solid black frame) -> `4f` open to `1.0`.

---

## 3. Signature Camera & Dream Micro-FX

### A. Beat-Synced Full-Frame Gaussian Defocus Pulse
- Duration: `9–19 frames` (`0.30–0.63s` @ 30fps), snapping razor-sharp on a musical onset (`±30ms`).
- Curve: Smooth $\sin^2$ bell peaking at $\sigma = 12\text{–}16\text{px}$.
- **Crucial detail:** When diegetic `0.5x` camera UI is active, composite the UI **before** applying the defocus pulse so the UI blurs organically with the scene.

### B. 9:16 Safe-Zone Diegetic `0.5x` Camera Viewfinder UI
- Composite cleanly as transparent RGBA PNG overlays (never baked into AI video):
  - Thin `1px` white `3×3` rule-of-thirds grid with subtle barrel curvature (`~70%` opacity).
  - Bottom zoom pills (`0.5x` yellow active | `1` | `3` white) lifted into **`y ≈ 73–75% H`** (`~1420px` on `1080×1920`) so Reels/TikTok captions never cover them.
  - Dynamic yellow rounded-rectangle AF face-tracking box tracked to subject face coordinates.

### C. Sneaky Camera Shutter Flash + Fly-In Thumbnail (`17f` @ 30fps)
1. `2f` white wash ramp (`25% -> 65%` opacity, lifted blacks) + iOS shutter click SFX (`-6 dB` peak).
2. `2f` off-white peak (`~95%` `#EFEFEF`), locking freeze-frame `f_snap`.
3. `2f` flash decay (`70% -> 25%`) while `f_snap` shrinks and flies to `30%` width in bottom-left safe zone (above `y = 1660px` on `1080×1920`).
4. `10f` steady thumbnail hold -> `1f` soft shrink-fade exit.

### D. Gamma-Linear Circular Disc Bokeh Rack-Focus (`17f` @ 30fps)
For night lights/fireworks climax cuts, convert sRGB -> linear light (`gamma 2.2`), convolve with a circular disc kernel decaying `r = 42px -> 0px` (`ease-out`) over `17` frames, and convert back to sRGB (avoids muddy Gaussian haze and produces crisp glowing highlight orbs).

### E. Whip-Pan Smear Match-Cut & Dip-to-Black
- **Whip-Pan:** `2f` horizontal directional motion blur accelerating out of Shot A -> hard cut mid-smear -> `3f` decelerating horizontal blur into Shot B (optional `1f` micro-rebound overshoot).
- **Dip-to-Black:** Symmetric `4–5f` fade down -> `1f` `#000000` nadir -> `5–7f` fade up, optionally paired with a `280 Hz` low-pass muffled EQ dip in audio.

---

## 4. Seamless "Eyelid-Blink Snooze Infinite Loop"
Eliminates the `~1.0s` dark dead-air opening/closing penalty that hurts short-form retention:

1. **Closing Tail (`18f` / `0.60s` @ 30fps):**
   - `N-17 .. N-6` (`12f`): Ramp dreamy Gaussian defocus (`σ: 0 -> 14px`) + `+6` warm golden-peach highlight shift (bridges night/cool palettes into a warm dawn/sunset opener).
   - `N-6 .. N-1` (`6f`): Curved elliptical eyelid mask closes `100% -> 50% -> 12%` down to **exactly 1 single `#000000` frame on `Frame N`** (zero extra black padding!).
2. **Opening Head (`7f` / `0.23s` @ 30fps):**
   - **`Frame 1`** begins immediately at **`10%` horizontal eyelid slit** (`σ = 12px`)—no black intro frames—opening smoothly (`25% -> 55% -> 82% -> 100%`) while focus snaps sharp (`σ -> 0`).
   - On loop wrap (`Frame N -> Frame 1`), platforms merge closing + opening into **one continuous `0.40s` natural POV blink**.
3. **Click-Free Audio Loop Wrap:**
   - Trim music exactly on a musical downbeat bar boundary (`<= 58.8s`).
   - Slice `0.50s` of decaying song reverb *after* the out-point and `amix` it softly under `0.00s–0.50s` of the intro so resonance flows across the loop seam.
   - Apply `8ms` cosine fade-in at `0.00s` and `8ms` cosine fade-out at exact end; normalize master to **`-14.0 LUFS`**, **`-1.0 dBTP`**, `48 kHz` Stereo AAC `192 kbps`.
