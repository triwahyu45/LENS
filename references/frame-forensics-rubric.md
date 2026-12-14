# Frame-by-Frame Optical & Audio Forensics Rubric

## 1. Zero-Drop Extraction & Contact Sheets
Never rely on `fps=2` sampling alone—short blinks (`3–8 frames`), 1-frame splices, and shutter flashes vanish between sampled frames.

1. **Metadata probe:** `ffprobe -v quiet -print_format json -show_format -show_streams ref.mp4` -> record exact `width`, `height`, `avg_frame_rate`, `r_frame_rate`, `nb_frames`, `codec_name`, `color_space`, `duration`.
2. **Zero-drop PNG extraction:** `ffmpeg -i ref.mp4 -vsync 0 frames/f%04d.png` (confirm `count(PNG) == nb_frames`).
3. **Labeled 5×5 contact sheets:** Tile 25 frames per JPEG (`sheet_01.jpg..`) with top-left `fXXXX XX.XXs` labels so visual analysts can cross-reference exact frames against telemetry without guessing timestamps.
4. **Full-res anomaly zoom:** Always inspect native PNGs around every cut boundary, blink, flash, blur dip, and slow-mo ramp.

---

## 2. Quantitative Per-Frame Telemetry
Compute per-frame metrics across all `1..N` frames into `telemetry.json`:

| Metric | Measurement | Reveals |
| :--- | :--- | :--- |
| `frame_diff` (MAD) & `hist_diff` | Frame-to-frame pixel & histogram delta | Hard cuts, cross-dissolves, flashes, occlusion false positives (birds/hands passing lens) |
| `laplacian_var` | Edge-energy sharpness | Motion blur, rack-focus, AF breathing, full-frame post-FX Gaussian blur pulses |
| `luma_mean`, `top_15_luma`, `bot_15_luma`, `center_luma` | Banded luminance | Curved eyelid blinks (`top/bot < 15` while `center` bright), dip-to-black nadirs, shutter flashes |
| `flow_mag` (Farneback optical flow) | Motion velocity | Handheld sway, whip-pans (`> 6x` median), stillness holds vs genuine slow-motion |
| **Slow-Mo Cadence Proof** | `dup%` (`diff < 0.25`), `even/odd` ratio, `blend_ratio` | Proves native smooth slow-mo (`0% dup`, `blend ~0.65`) vs stepped 15/12fps (`~50% dup`) vs linear frame-blending |
| **Color Grade Fingerprint** | `HSV Saturation %`, `p05` shadow floor, `p99` highlight ceiling, `R/B` warmth ratio | Distinguishes filmic lifted blacks (`p05 ≈ 15–25`) & soft highlight roll-off (`p99 ≈ 205`) from crushed contrast |

---

## 3. Deep Audio Forensics (0.25s Multi-Band STFT)
1. Extract 48 kHz stereo PCM WAV (`ffmpeg -i ref.mp4 -vn -ar 48000 -ac 2 ref.wav`) + `ebur128` integrated LUFS / True Peak.
2. Compute 0.25s windows across 4 bands: Sub-bass (`20–120 Hz`), Low-mid (`120–400 Hz`), Vocal-mid (`400–3 kHz`), Air/Presence (`3k–16 kHz`), plus Spectral Centroid & 85% Rolloff:
   - **Muffled / "Dreamy" Low-Pass EQ Dips:** Rolloff plunges to `~270–320 Hz` with air energy dropping `< -40 dB` before blackout/memory transitions.
   - **Broadband Whoosh / Shutter / Impact Bursts:** Instant `+10..+19 dB` air-band jump synced within `±120ms` of blinks, flashes, or blackout exits.
   - **Beat Sync Audit:** Measure cut offset to onset peaks (`±120ms`) vs phrase/reverb-tail cuts.

---

## 4. Visual Shot Forensics Checklist (Per Beat)
For every distinct visual shot, log:
1. **Source Technique Proof:** Live-action + AI V2V swap (garbled signs, morph seams, occluded real hands/shadows) vs pure I2V vs 3D compositing.
2. **Micro-Acting & Props:** Eye contact, natural blinks, handoffs, wind direction on hair/fabric.
3. **Optics & Camera:** POV height, framing (`ECU`/`CU`/`MCU`), focal length eq. (`13–14mm` ultrawide vs `24–28mm` wide vs `35–50mm` portrait), aperture/DOF, shutter blur, halation/flare.
4. **Lighting & Grade:** Key/rim/fill temperatures (`2600K` tungsten vs `6500K` skylight), contact shadows, saturation & black floor.
5. **Post-FX & UI:** Curved `0.5x` viewfinder overlays, AF boxes, flash thumbnails, blink curves, blur pulses, and cross-dissolves.
