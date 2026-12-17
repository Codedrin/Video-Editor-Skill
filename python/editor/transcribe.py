"""Step 2: speech-to-text na may timing ng bawat salita (faster-whisper)."""
from __future__ import annotations

import re
from pathlib import Path

from .common import write_json


def transcribe(video: Path, out: Path, model: str = "small", language: str | None = None) -> list[dict]:
    from faster_whisper import WhisperModel

    print(f"  loading whisper model '{model}' ...")
    m = WhisperModel(model, device="cpu", compute_type="int8")
    segments, info = m.transcribe(
        str(video), word_timestamps=True, language=language, vad_filter=True,
    )
    print(f"  language: {info.language} ({info.language_probability:.0%})")
    words = []
    for seg in segments:
        for w in seg.words or []:
            text = w.word.strip()
            if text:
                words.append({"text": text, "start": round(w.start, 3), "end": round(w.end, 3)})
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
