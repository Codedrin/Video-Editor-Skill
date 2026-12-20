"""Step 2: speech-to-text na may timing ng bawat salita (faster-whisper)."""
from __future__ import annotations

import re
import subprocess

import numpy as np
from pathlib import Path

from .common import write_json


CHUNK = 20 * 60  # mahahabang stream: paisa-isang 20-minutong chunk para hindi maubos ang memory


def _duration(video: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def _audio(video: Path, start: float | None = None, length: float | None = None) -> np.ndarray:
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error"]
    if start is not None:
        cmd += ["-ss", f"{start:.3f}", "-t", f"{length:.3f}"]
    cmd += ["-i", str(video), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, check=True, capture_output=True).stdout, dtype=np.float32)


def transcribe(video: Path, out: Path, model: str = "small", language: str | None = None) -> list[dict]:
    from faster_whisper import WhisperModel

    print(f"  loading whisper model '{model}' ...")
    m = WhisperModel(model, device="cpu", compute_type="int8")
    dur = _duration(video)
    # ffmpeg ang magde-decode ng audio (iwas sa problema ng PyAV version)
    spans = [(None, None)] if dur <= CHUNK * 1.5 else [(t, CHUNK) for t in np.arange(0, dur, CHUNK)]
    words = []
    for k, (start, length) in enumerate(spans):
        off = float(start or 0)
        if len(spans) > 1:
            print(f"  chunk {k + 1}/{len(spans)} ({off / 60:.0f}-{min(dur, off + CHUNK) / 60:.0f} min)", flush=True)
        samples = _audio(video, start, length)
        segments, info = m.transcribe(
            samples, word_timestamps=True, language=language, vad_filter=True,
        )
        if k == 0:
            print(f"  language: {info.language} ({info.language_probability:.0%})")
            language = language or info.language  # pareho ang wika sa lahat ng chunk
        for seg in segments:
            seg_words = [w for w in (seg.words or []) if w.word.strip()]
            for i, w in enumerate(seg_words):
                item = {"text": w.word.strip(), "start": round(w.start + off, 3), "end": round(w.end + off, 3)}
                if i == len(seg_words) - 1:
                    item["eos"] = True  # dulo ng pangungusap/segment
                words.append(item)
        del samples
        if len(spans) > 1:  # progreso (hindi gagamitin ng clip.py hangga't hindi tapos)
            write_json(out.with_suffix(".partial.json"), words)
    write_json(out, words)
    return words


_SRT_TIME = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)")


def _t(s: str) -> float:
    h, m, sec, ms = map(int, _SRT_TIME.match(s.strip()).groups())
    return h * 3600 + m * 60 + sec + ms / 1000


def words_from_srt(srt: Path, out: Path) -> list[dict]:
    """Kapag walang whisper: gumamit ng .srt at hatiin nang pantay ang oras sa bawat salita."""
    words = []
    for block in re.split(r"\n\s*\n", srt.read_text(encoding="utf-8").strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        timing = next((l for l in lines if "-->" in l), None)
        if not timing:
            continue
        a, b = (_t(x) for x in timing.split("-->"))
        text = " ".join(lines[lines.index(timing) + 1:]).split()
        step = (b - a) / max(len(text), 1)
        for i, t in enumerate(text):
            words.append({"text": t, "start": round(a + i * step, 3), "end": round(a + (i + 1) * step, 3)})
    write_json(out, words)
    return words
