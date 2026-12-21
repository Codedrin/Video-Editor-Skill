"""Step 4: audio mix: boses + music (ducking) + SFX, tapos loudness normalize."""
from __future__ import annotations

from pathlib import Path

from .common import ROOT, run


def _speech_intervals(plan: dict, pad: float = 0.15, merge: float = 0.5) -> list[tuple[float, float]]:
    """Mga oras na may nagsasalita (galing sa normal captions), para sa ducking ng music."""
    iv = sorted(
        (w["start"] - pad, w["end"] + pad)
        for c in plan.get("captions", []) if c.get("style", "normal") == "normal"
        for line in c["lines"] for w in line
    )
    out: list[list[float]] = []
    for a, b in iv:
        if out and a - out[-1][1] <= merge:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([max(a, 0), b])
    return [(a, b) for a, b in out]


def mix_audio(plan: dict, video: Path, out: Path) -> Path:
    total = plan["duration"]
    inputs = ["-i", str(video)]
    filters = ["[0:a]aresample=48000[voice]"]
    mix = ["[voice]"]
    idx = 1

    music = plan.get("music")
    if music and music.get("file"):
        seek = max(music.get("start", 0.0), 0.0)
        delay = max(music.get("delay", 0.0), 0.0)  # music magsisimula sa t=delay (para tumama ang drop)
        loop = ["-stream_loop", "-1"] if music.get("loop", True) else []
        inputs += ["-ss", f"{seek}", *loop, "-i", str(ROOT / music["file"])]
        vol = music.get("volume", 0.18)
        duck = music.get("duck", 0.35)  # gaano kalakas ang music habang may nagsasalita (0.35 = 35%)
        speech = _speech_intervals(plan)
        expr = "+".join(f"between(t,{a:.2f},{b:.2f})" for a, b in speech) or "0"
        ms = int(delay * 1000)
        # opsyonal: "end" = oras sa video kung kailan puputulin ang kanta (hal. tapos ng chorus line), mabilis na fade
        mend = min(music.get("end", total), total)
        fo = 0.15 if music.get("end") else 1.0
        filters.append(
            f"[{idx}:a]aresample=48000,atrim=0:{max(mend - delay, 0.1)},asetpts=PTS-STARTPTS,"
            + (f"adelay={ms}|{ms}," if ms else "")
            + f"volume={vol},volume='if({expr},{duck},1)':eval=frame,"
            f"afade=t=in:st={delay}:d=0.3,afade=t=out:st={max(mend - fo, 0)}:d={fo}[music]"
        )
        mix.append("[music]")
        idx += 1

    for i, s in enumerate(plan.get("sfx", [])):
        inputs += ["-i", str(ROOT / s["file"])]
        ms = int(s["time"] * 1000)
        # opsyonal: "seek" (simula sa loob ng file) at "dur" (putulin + mabilis na fade) para eksakto sa eksena
        cut = ""
        if s.get("seek") or s.get("dur"):
            a0 = s.get("seek", 0.0)
            cut = f"atrim={a0}" + (f":{a0 + s['dur']}" if s.get("dur") else "") + ",asetpts=PTS-STARTPTS,"
            if s.get("dur"):
                cut += f"afade=t=out:st={max(s['dur'] - 0.06, 0)}:d=0.06,"
        filters.append(f"[{idx}:a]{cut}aresample=48000,volume={s.get('volume', 0.8)},adelay={ms}|{ms}[s{i}]")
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
