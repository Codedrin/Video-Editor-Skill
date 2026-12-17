"""Auto-clipper: hanapin ang mga bahagi ng mahabang video na may potensyal mag-viral.

Bawat posibleng clip (nagsisimula at nagtatapos sa buong pangungusap) ay binibigyan ng
score 0-100 batay sa "Deagzz formula" (tingnan ang STYLE_GUIDE.md):

  hook     malakas na simula sa unang 3 segundo (tanong, gulat, "wait", malakas na boses)
  energy   lakas at galaw ng boses (sigaw, tawa, excitement)
  emotion  dami ng emosyonal na salita (panalo, problema, gulat, mabait)
  payoff   tumataas ang energy papunta sa dulo (twist o climax)
  pace     tuloy-tuloy ang salita, walang patay na bahagi
  motion   gumagalaw ang eksena (aksyon, cuts)
  length   pinakamainam na haba para sa Shorts (20-45s)
"""
from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .plan import EMOTIONAL, NEGATIVE, POSITIVE, _clean

STEP = 0.5  # resolution ng features (segundo)

HOOK_PATTERNS = [
    r"\bwait\b", r"\bno way\b", r"\boh my god\b", r"\bomg\b", r"\bbro\b", r"\bwhat\b", r"\blook\b",
    r"\bwatch\b", r"\byou won'?t believe\b", r"\bthis is\b", r"\bhow\b", r"\bwhy\b", r"\bnever\b",
    r"\bfirst time\b", r"\bguess\b", r"\bsecret\b", r"\bcrazy\b", r"\binsane\b", r"\bchat\b",
    r"\bgrabe\b", r"\bhala\b", r"\bteka\b", r"\btingnan\b", r"\bano\b", r"\bbakit\b", r"\bpaano\b",
    r"\bsino\b", r"\bsobra\b", r"\?",
]
LAUGH = re.compile(r"\b(ha){2,}|\bhaha+\b|\blol\b|\blmao\b", re.I)

WEIGHTS = {"hook": 0.24, "energy": 0.18, "emotion": 0.18, "payoff": 0.14, "pace": 0.10, "motion": 0.08, "length": 0.08}


@dataclass
class Clip:
    start: float
    end: float
    text: str
    score: float = 0.0
    parts: dict = field(default_factory=dict)
    reasons: list[str] = field(default_factory=list)


# ---------------------------------------------------------------- features
def loudness_curve(video: Path) -> np.ndarray:
    """RMS loudness (dB) bawat 0.5s."""
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", "-af",
         f"asetnsamples={int(16000 * STEP)},astats=metadata=1:reset=1,"
         "ametadata=print:key=lavfi.astats.Overall.RMS_level", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    vals = []
    for v in re.findall(r"RMS_level=(-?[0-9.]+|-inf)", out):
        vals.append(-90.0 if v == "-inf" else max(float(v), -90.0))
    return np.array(vals, dtype=np.float32)


def motion_curve(video: Path) -> np.ndarray:
    """Gaano kalaki ang galaw sa video bawat 0.5s (pagkakaiba ng magkasunod na frame)."""
    w, h = 64, 36
    raw = subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(video), "-vf",
         f"fps={1 / STEP},scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
        capture_output=True, check=True,
    ).stdout
    frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, h, w).astype(np.float32)
    if len(frames) < 2:
        return np.zeros(len(frames), dtype=np.float32)
    diff = np.abs(np.diff(frames, axis=0)).mean(axis=(1, 2))
    return np.concatenate([[0.0], diff]).astype(np.float32)


def _z(x: np.ndarray) -> np.ndarray:
    if len(x) == 0:
        return x
    sd = x.std()
    return (x - np.median(x)) / (sd if sd > 1e-6 else 1.0)


def _seg(curve: np.ndarray, a: float, b: float) -> np.ndarray:
    i, j = int(a / STEP), max(int(b / STEP), int(a / STEP) + 1)
    return curve[i:j] if i < len(curve) else np.zeros(1, dtype=np.float32)


def _sig(x: float) -> float:
    return float(1 / (1 + np.exp(-x)))


# ---------------------------------------------------------------- candidates
def sentences(words: list[dict]) -> list[list[dict]]:
    out, cur = [], []
    for w in words:
        cur.append(w)
        if w.get("eos") or re.search(r"[.!?]$", w["text"]):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def candidates(words: list[dict], min_len: float, max_len: float) -> list[Clip]:
    sents = sentences(words)
    out = []
    for i in range(len(sents)):
        start = max(sents[i][0]["start"] - 0.25, 0)
        for j in range(i, len(sents)):
            end = sents[j][-1]["end"] + 0.6
            d = end - start
            if d > max_len:
                break
            if d >= min_len:
                text = " ".join(w["text"] for s in sents[i:j + 1] for w in s)
                out.append(Clip(round(start, 2), round(end, 2), text))
    return out


# ---------------------------------------------------------------- scoring
def score_clip(c: Clip, words: list[dict], loud_z: np.ndarray, motion_z: np.ndarray) -> None:
    ws = [w for w in words if c.start <= w["start"] < c.end]
    d = c.end - c.start
    text = " ".join(w["text"] for w in ws).lower()
    first = " ".join(w["text"] for w in ws if w["start"] < c.start + 3).lower()
    cleaned = [_clean(w["text"]) for w in ws]

    # hook: salita sa unang 3s + lakas ng boses sa simula
    hook_hits = sum(1 for p in HOOK_PATTERNS if re.search(p, first))
    hook_loud = float(_seg(loud_z, c.start, c.start + 3).mean())
    hook = min(1.0, 0.35 * hook_hits) * 0.6 + _sig(hook_loud) * 0.4

    # energy: average at peaks ng loudness
    seg_l = _seg(loud_z, c.start, c.end)
    energy = 0.6 * _sig(float(seg_l.mean())) + 0.4 * min(1.0, float((seg_l > 1.0).mean()) * 2)

    # emotion: emosyonal na salita, tawa, tandang padamdam
    emo_words = sum(1 for w in cleaned if w in POSITIVE | NEGATIVE | EMOTIONAL)
    laughs = len(LAUGH.findall(text))
    excl = text.count("!")
    emotion = min(1.0, (emo_words + 2 * laughs + excl) / max(len(ws), 1) * 4)

    # payoff: mas malakas ang dulo kaysa simula
    cut = c.start + d * 0.6
    rise = float(_seg(loud_z, cut, c.end).max() - _seg(loud_z, c.start, cut).mean())
    payoff = _sig(rise - 0.5)

    # pace: 2-4 salita/segundo, walang mahabang katahimikan
    wps = len(ws) / d
    gaps = [b["start"] - a["end"] for a, b in zip(ws, ws[1:])]
    dead = sum(g for g in gaps if g > 1.5) / d
    pace = max(0.0, 1 - abs(wps - 3.0) / 3.0) * (1 - min(dead * 2, 1.0))

    motion = _sig(float(_seg(motion_z, c.start, c.end).mean()))

    length = 1.0 if 20 <= d <= 45 else max(0.0, 1 - min(abs(d - 20), abs(d - 45)) / 25)

    c.parts = {k: round(v, 3) for k, v in dict(hook=hook, energy=energy, emotion=emotion, payoff=payoff,
                                                 pace=pace, motion=motion, length=length).items()}
    c.score = round(100 * sum(WEIGHTS[k] * v for k, v in c.parts.items()), 1)

    r = []
    if hook >= 0.6:
        r.append(f"Malakas na hook sa simula: \"{first[:60]}\"")
    if energy >= 0.65:
        r.append("Mataas ang energy (sigaw, tawa o excitement)")
    if emotion >= 0.5:
        r.append("Maraming emosyonal na salita o reaksyon")
    if laughs:
        r.append("May tawanan")
    if payoff >= 0.65:
        r.append("Tumataas ang energy papunta sa dulo (may payoff o twist)")
    if pace >= 0.7:
        r.append("Tuloy-tuloy, walang patay na bahagi")
    if motion >= 0.65:
        r.append("Maraming galaw o aksyon sa video")
    c.reasons = r or ["Katamtamang potensyal"]


def pick(clips: list[Clip], n: int, min_gap: float = 2.0) -> list[Clip]:
    """Pinakamataas na score na hindi nagpapatong."""
    chosen: list[Clip] = []
    for c in sorted(clips, key=lambda c: -c.score):
        if all(c.end + min_gap <= o.start or c.start >= o.end + min_gap for o in chosen):
            chosen.append(c)
        if len(chosen) >= n:
            break
    return sorted(chosen, key=lambda c: -c.score)


def find_viral(video: Path, words: list[dict], n: int, min_len: float, max_len: float) -> list[Clip]:
    loud = loudness_curve(video)
    loud_z = _z(np.where(loud < -60, np.median(loud), loud))
    motion_z = _z(motion_curve(video))
    cands = candidates(words, min_len, max_len)
    print(f"  {len(cands)} na posibleng clip ang sinuri")
    for c in cands:
        score_clip(c, words, loud_z, motion_z)
    return pick(cands, n)
