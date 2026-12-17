"""Step 1: ihanda ang raw video(s) -> 1080x1920, 30fps, may color grade, pinagdugtong."""
from __future__ import annotations

from pathlib import Path

from .common import has_audio, run


def _grade_filter(cfg: dict, fit: str) -> str:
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
    # crop: punuin ang 9:16 (default, gaya ng Deagzz)
    return (
        f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
        f"fps={fps},setsar=1,{grade},format=yuv420p"
    )


def prep_one(src: Path, dst: Path, cfg: dict, fit: str, trim: tuple[float, float] | None) -> None:
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    if trim:
        cmd += ["-ss", f"{trim[0]}", "-to", f"{trim[1]}"]
    cmd += ["-i", src]
    if not has_audio(src):
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-shortest"]
    cmd += [
        "-filter_complex", f"[0:v]{_grade_filter(cfg, fit)}[v]",
        "-map", "[v]", "-map", "0:a?" if has_audio(src) else "1:a",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        dst,
    ]
    run(cmd)


def prep(sources: list[Path], out: Path, cfg: dict, fit: str = "crop",
         trim: tuple[float, float] | None = None) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    if len(sources) == 1:
        prep_one(sources[0], out, cfg, fit, trim)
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
