"""Step 4: audio mix: boses + music (ducking) + SFX, tapos loudness normalize."""
from __future__ import annotations

from pathlib import Path

from .common import ROOT, run


def mix_audio(plan: dict, video: Path, out: Path) -> Path:
    total = plan["duration"]
    inputs = ["-i", str(video)]
    filters = ["[0:a]aresample=48000,volume=1.0,asplit=2[voice][sc]"]
    mix = ["[voice]"]
    idx = 1

    music = plan.get("music")
    if music and music.get("file"):
        inputs += ["-stream_loop", "-1", "-i", str(ROOT / music["file"])]
        vol = music.get("volume", 0.18)
        filters.append(
            f"[{idx}:a]aresample=48000,atrim=0:{total},volume={vol},"
            f"afade=t=out:st={max(total - 1.0, 0)}:d=1[m0]"
        )
        # ducking: humihina ang music kapag may nagsasalita
        filters.append("[m0][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[music]")
        mix.append("[music]")
        idx += 1
    else:
        filters[0] = "[0:a]aresample=48000[voice]"

    for i, s in enumerate(plan.get("sfx", [])):
        inputs += ["-i", str(ROOT / s["file"])]
        ms = int(s["time"] * 1000)
        filters.append(f"[{idx}:a]aresample=48000,volume={s.get('volume', 0.8)},adelay={ms}|{ms}[s{i}]")
        mix.append(f"[s{i}]")
        idx += 1

    filters.append(
        f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:dropout_transition=0,"
        f"atrim=0:{total},acompressor=threshold=0.125:ratio=3:attack=5:release=120,"
        f"loudnorm=I=-14:TP=-1.0:LRA=7,"
        f"afade=t=out:st={max(total - 0.5, 0)}:d=0.5[out]"
    )
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs,
         "-filter_complex", ";".join(filters), "-map", "[out]",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(out)])
    return out


def mux(video: Path, audio: Path, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video), "-i", str(audio),
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "copy", "-shortest",
         "-movflags", "+faststart", str(out)])
    return out
