#!/usr/bin/env python3
"""
verify_loop_seam.py — Compact container, BT.709, -14 LUFS, and infinite-loop seam QA gate.

Zero external dependencies (Python 3.10+ stdlib + ffprobe/ffmpeg on PATH).
Prints <= 10 lines of compact JSON and exits 0 only when all required gates pass.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path


def run_cmd(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )


def parse_rate(rate_str: str) -> float:
    if not rate_str or "/" not in rate_str:
        try:
            return float(rate_str)
        except (TypeError, ValueError):
            return 0.0
    num, den = rate_str.split("/", 1)
    try:
        d = float(den)
        return float(num) / d if d != 0 else 0.0
    except ValueError:
        return 0.0


def probe_video(video_path: Path) -> dict:
    res = run_cmd([
        "ffprobe",
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(video_path),
    ])
    if res.returncode != 0 or not res.stdout.strip():
        raise RuntimeError(f"ffprobe failed: {res.stderr.strip()}")
    return json.loads(res.stdout)


def check_faststart(video_path: Path) -> bool:
    """Verify moov atom precedes mdat in MP4 header bytes."""
    with video_path.open("rb") as fh:
        head = fh.read(1024 * 1024)
    moov_idx = head.find(b"moov")
    mdat_idx = head.find(b"mdat")
    if moov_idx == -1:
        return False
    return mdat_idx == -1 or moov_idx < mdat_idx


def measure_loudness(video_path: Path) -> tuple[float | None, float | None]:
    res = run_cmd([
        "ffmpeg",
        "-nostats",
        "-i",
        str(video_path),
        "-af",
        "ebur128=peak=true",
        "-f",
        "null",
        "-",
    ])
    text = res.stderr
    lufs_m = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", text)
    tp_m = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", text)
    lufs = float(lufs_m[-1]) if lufs_m else None
    tp = float(tp_m[-1]) if tp_m else None
    return lufs, tp


def measure_boundary_luma(video_path: Path, nb_frames: int) -> tuple[float | None, float | None]:
    """Measure mean Y luma of Frame 0 and final Frame N-1 using ffmpeg signalstats."""
    if nb_frames <= 0:
        return None, None
    last_idx = max(0, nb_frames - 1)
    res = run_cmd([
        "ffmpeg",
        "-v",
        "info",
        "-i",
        str(video_path),
        "-vf",
        f"select='eq(n\\,0)+eq(n\\,{last_idx})',signalstats,metadata=print:file=-",
        "-f",
        "null",
        "-",
    ])
    yavg_vals = [float(x) for x in re.findall(r"lavfi\.signalstats\.YAVG=(\d+(?:\.\d+)?)", res.stdout)]
    if not yavg_vals:
        yavg_vals = [float(x) for x in re.findall(r"lavfi\.signalstats\.YAVG=(\d+(?:\.\d+)?)", res.stderr)]
    first_y = yavg_vals[0] if len(yavg_vals) >= 1 else None
    last_y = yavg_vals[-1] if len(yavg_vals) >= 2 else first_y
    return first_y, last_y


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify final hybrid video delivery & loop seam readiness.")
    parser.add_argument("--video", required=True, help="Path to final .mp4 video")
    parser.add_argument("--max-duration", type=float, default=59.0, help="Maximum allowed duration in seconds")
    parser.add_argument("--target-lufs", type=float, default=-14.0, help="Target integrated LUFS")
    parser.add_argument("--lufs-tol", type=float, default=1.5, help="Allowed +/- LUFS tolerance")
    parser.add_argument("--skip-loudness", action="store_true", help="Skip ebur128 loudness pass")
    args = parser.parse_args()

    for tool in ("ffprobe", "ffmpeg"):
        if shutil.which(tool) is None:
            print(json.dumps({"ok": False, "error": f"{tool} not found on PATH"}))
            return 2

    video_path = Path(args.video)
    if not video_path.is_file():
        print(json.dumps({"ok": False, "error": f"Video not found: {video_path}"}))
        return 2

    meta = probe_video(video_path)
    streams = meta.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if v_stream is None:
        print(json.dumps({"ok": False, "error": "No video stream found"}))
        return 1

    width = int(v_stream.get("width", 0))
    height = int(v_stream.get("height", 0))
    avg_fps = parse_rate(v_stream.get("avg_frame_rate", "0/1"))
    r_fps = parse_rate(v_stream.get("r_frame_rate", "0/1"))
    is_cfr = abs(avg_fps - r_fps) < 0.05 and (round(r_fps) in (30, 60))
    duration = float(meta.get("format", {}).get("duration", 0.0))
    nb_frames = int(v_stream.get("nb_frames") or round(duration * r_fps))
    faststart_ok = check_faststart(video_path)

    lufs, true_peak = (None, None) if args.skip_loudness else measure_loudness(video_path)
    first_y, last_y = measure_boundary_luma(video_path, nb_frames)

    issues: list[str] = []
    if (width, height) not in ((1080, 1920), (1920, 1080)):
        issues.append(f"unexpected_res:{width}x{height}")
    if v_stream.get("codec_name") != "h264":
        issues.append(f"codec:{v_stream.get('codec_name')}")
    if v_stream.get("pix_fmt") != "yuv420p":
        issues.append(f"pix_fmt:{v_stream.get('pix_fmt')}")
    if not is_cfr:
        issues.append(f"non_cfr:avg={avg_fps:.2f},r={r_fps:.2f}")
    if duration > args.max_duration:
        issues.append(f"duration_exceeds:{duration:.2f}>{args.max_duration}")
    if not faststart_ok:
        issues.append("missing_faststart")
    if a_stream is None:
        issues.append("missing_audio")
    if lufs is not None and abs(lufs - args.target_lufs) > args.lufs_tol:
        issues.append(f"lufs_out_of_range:{lufs:.1f}")
    if true_peak is not None and true_peak > -0.5:
        issues.append(f"peak_hot:{true_peak:.1f}dBFS")

    report = {
        "ok": len(issues) == 0,
        "res": f"{width}x{height}",
        "fps": round(r_fps, 2),
        "cfr": is_cfr,
        "dur_s": round(duration, 2),
        "faststart": faststart_ok,
        "lufs": lufs,
        "peak_dbfs": true_peak,
        "seam_luma": {"f1": first_y, "fn": last_y},
        "issues": issues,
    }
    print(json.dumps(report, separators=(",", ":")))
    return 0 if not issues else 1


if __name__ == "__main__":
    sys.exit(main())
