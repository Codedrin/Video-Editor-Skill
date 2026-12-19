"""Step 1: ihanda ang raw video(s) -> 1080x1920, 30fps, may color grade, pinagdugtong."""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np

from .common import ffprobe_json, has_audio, run


def face_track(src: Path, trim: tuple[float, float] | None, step: float = 0.5) -> list[tuple[float, float]]:
    """Hanapin ang X (0..1) ng pinakamalaking mukha bawat 0.5s, naka-smooth para hindi magalaw ang camera."""
    import cv2

    vs = next(s for s in ffprobe_json(src)["streams"] if s["codec_type"] == "video")
    sw, sh = int(vs["width"]), int(vs["height"])
    h = 360
    w = int(round(sw * h / sh / 2) * 2)
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error"]
    if trim:
        cmd += ["-ss", f"{trim[0]}", "-to", f"{trim[1]}"]
    cmd += ["-i", str(src), "-vf", f"fps={1 / step},scale={w}:{h},format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w)
    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    xs: list[float | None] = []
    for f in frames:
        faces = cascade.detectMultiScale(f, 1.1, 5, minSize=(24, 24))
        if len(faces):
            x, y, fw, fh = max(faces, key=lambda r: r[2] * r[3])
            xs.append((x + fw / 2) / w)
        else:
            xs.append(None)
    known = [i for i, x in enumerate(xs) if x is not None]
    if not known:
        return [(i * step, 0.5) for i in range(len(xs))]
    arr = np.interp(range(len(xs)), known, [xs[i] for i in known])
    k = 7  # ~3.5s na smoothing
    pad = np.pad(arr, (k // 2, k // 2), mode="edge")
    smooth = np.convolve(pad, np.ones(k) / k, mode="valid")
    # deadzone: huwag gumalaw para sa maliliit na pagbabago
    out, cur = [], float(smooth[0])
    for v in smooth:
        if abs(v - cur) > 0.06:
            cur += (v - cur) * 0.5
        out.append(cur)
    return [(i * step, x) for i, x in enumerate(out)]


def _face_filter(src: Path, cfg: dict, trim, cmd_file: Path) -> str | None:
    """Crop na sumusunod sa mukha (gaya ng Opus Clip auto-reframe)."""
    w, h = cfg["output_resolution"]
    vs = next(s for s in ffprobe_json(src)["streams"] if s["codec_type"] == "video")
    sw, sh = int(vs["width"]), int(vs["height"])
    scaled_w = int(round(sw * h / sh / 2) * 2)
    if scaled_w <= w:
        return None  # portrait na ang video, sapat na ang normal na crop
    track = face_track(src, trim)
    lines = []
    for t, fx in track:
        x = int(min(max(fx * scaled_w - w / 2, 0), scaled_w - w))
        lines.append(f"{t:.2f} crop@face x {x};")
    cmd_file.write_text("\n".join(lines))
    x0 = lines[0].split(" x ")[1].rstrip(";") if lines else (scaled_w - w) // 2
    return f"scale={scaled_w}:{h},sendcmd=f='{cmd_file}',crop@face={w}:{h}:{x0}:0"


def _grade_filter(cfg: dict, fit: str, face: str | None = None) -> str:
    w, h = cfg["output_resolution"]
    fps = cfg.get("output_fps", 30)
    g = cfg.get("color_grade", {})
    grade = (
        f"eq=contrast={g.get('contrast', 1.12)}:saturation={g.get('saturation', 1.25)}"
        f":brightness={g.get('brightness', 0.0)},"
        f"unsharp=5:5:{g.get('sharpen', 0.8)}:5:5:0.0,"
        f"vignette=angle=PI/6"
    )
    if fit == "blur":
        # Buong frame ay kita, may malabong background sa likod (para sa landscape)
        return (
            f"split[a][b];"
            f"[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=30:3,eq=brightness=-0.15[bg];"
            f"[b]scale={w}:{h}:force_original_aspect_ratio=decrease[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2,fps={fps},setsar=1,{grade},format=yuv420p"
        )
    if face:
        return f"{face},fps={fps},setsar=1,{grade},format=yuv420p"
    # crop: punuin ang 9:16 (default, gaya ng Deagzz)
    return (
        f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
        f"fps={fps},setsar=1,{grade},format=yuv420p"
    )


def prep_one(src: Path, dst: Path, cfg: dict, fit: str, trim: tuple[float, float] | None,
             hold_end: float = 0.0) -> None:
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    if trim:
        cmd += ["-ss", f"{trim[0]}", "-to", f"{trim[1]}"]
    cmd += ["-i", src]
    face = _face_filter(src, cfg, trim, dst.with_suffix(".facecmd.txt")) if fit == "face" else None
    if fit == "face" and face is None:
        fit = "crop"
    if not has_audio(src):
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest"]
    cmd += [
        "-filter_complex", f"[0:v]{_grade_filter(cfg, fit, face)}"
        + (f",tpad=stop_mode=clone:stop_duration={hold_end}" if hold_end > 0 else "") + "[v]",
        "-map", "[v]", "-map", "0:a?" if has_audio(src) else "1:a",
        *(["-af", f"apad=pad_dur={hold_end}"] if hold_end > 0 else []),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        dst,
    ]
    run(cmd)


def prep(sources: list[Path], out: Path, cfg: dict, fit: str = "crop",
         trim: tuple[float, float] | None = None, hold_end: float = 0.0) -> Path:
    """hold_end: i-freeze ang huling frame nang ilang segundo (para sa ending na hindi tatakpan ang huling salita)."""
    out.parent.mkdir(parents=True, exist_ok=True)
    if len(sources) == 1:
        prep_one(sources[0], out, cfg, fit, trim, hold_end)
        return out
    parts = []
    for i, s in enumerate(sources):
        p = out.parent / f"part_{i:02d}.mp4"
        prep_one(s, p, cfg, fit, None)
        parts.append(p)
    lst = out.parent / "parts.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0",
         "-i", lst, "-c", "copy", out])
    return out
