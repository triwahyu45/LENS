# LENS — Generative Hybrid Cinema & Real-to-Anime POV Suite

![LENS preview](social-preview.jpg)

A project-agnostic production skill for **hybrid live-action POV × stylized 3D/anime AI filmmaking**:

- **Zero-Drop Frame & Audio Forensics:** Extract every frame (`-vsync 0`), generate 5×5 timestamped contact sheets, and measure per-frame cuts, Laplacian focus pulses, curved eyelid blinks, optical-flow slow-mo cadence (`dup%` / `blend_ratio`), color science (`Sat%`, `p05`/`p99`, `R/B` warmth), and 0.25s STFT audio EQ dips / broadband whooshes.
- **Credit-Saving Dual-Engine Prompting:** Keyframe-First workflows for **Google Flow** (`Nano Banana`, `Veo 3.1 Fast/Lite`, `Omni 1.2 Flash`) and **Updream CLI** (`Seedance 2.0/2.5`, `Seedream`), `First + Last Frame` interpolation, `allow_adult` safety phrasing, and anti-subtitle rules.
- **Deterministic FFmpeg Micro-FX & Infinite Loops:** Curved elliptical almond eyelid masks, beat-synced Gaussian defocus pulses, 9:16 safe-zone `0.5x` viewfinder UI, shutter-flash fly-in thumbnails, gamma-linear circular disc bokeh racks, and the **Eyelid-Blink Snooze Infinite Loop** + `0.50s` audio reverb wrap.
- **Multi-View 3D Dataset Extraction:** Harvest clean 35–50mm turnaround frames (`front`, `3quarter`, `side`, `rear3quarter`, `back`) directly from generated clips.

## Installation

Install as part of the [`triwahyu45/ARSENAL`](https://github.com/triwahyu45/ARSENAL) skill suite or clone directly into your agent's global `skills/lens` directory.

## Verification Gate

```bash
python -B scripts/verify_loop_seam.py --video output.mp4 --max-duration 59
```

## License

MIT — see [`LICENSE`](LICENSE).

## Optional Support (Global & Indonesia)

All ARSENAL skills are **100% free & open source (MIT License)**. If this skill saved you time or helped your project, any optional tip genuinely helps keep it maintained and free for everyone!

| Platform | Best For | Payment Methods |
| :--- | :--- | :--- |
| **Direct QRIS** | **Indonesia · 0% Fee (Scan below)** | All m-Banking & E-Wallets (GoPay · DANA · OVO · ShopeePay) |
| [**SociaBuzz TRIBE**](https://sociabuzz.com/triwahyu45/tribe) | **Global / International** | PayPal · Visa · Mastercard · Amex · UnionPay · Apple Pay · Google Pay |
| [**Trakteer**](https://trakteer.id/triwahyu45) | **Indonesia** | QRIS · GoPay · DANA · OVO · Bank Transfer |
| [**Saweria**](https://saweria.co/triwahyu45) | **Indonesia** | QRIS · GoPay · DANA · OVO · ShopeePay · Virtual Account |

<p align="center">
  <img src="https://raw.githubusercontent.com/triwahyu45/ARSENAL/main/docs/assets/qris-detronics.png" width="220" alt="Direct QRIS DETRONICS ID - ELECTRONICS NMID ID1026581652942" /><br />
  <sub><b>DETRONICS ID - ELECTRONICS</b> · NMID: <code>ID1026581652942</code> · <a href="https://raw.githubusercontent.com/triwahyu45/ARSENAL/main/docs/assets/qris-detronics.png">Download QRIS</a></sub>
</p>

More skills, live demos & audio: [**ARSENAL Launcher**](https://triwahyu45.github.io/ARSENAL/#support-hub) · [**GitHub Hub**](https://github.com/triwahyu45/ARSENAL)
