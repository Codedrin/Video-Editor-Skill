"""Hatiin ang isang SFX compilation (audio o video) sa hiwa-hiwalay na sound effects.

Step 1 (chop):   python3 python/sfx_chop.py chop <compilation.mp4|mp3> [--min-silence 0.25] [--db -40]
   -> sounds/sfx/_chop/<NN>.wav + segments.json + preview.png (+ frames.png kung video:
      madalas nakasulat sa screen ang pangalan ng SFX)
Step 2 (name):   i-edit ang "name" sa sounds/sfx/_chop/segments.json (hal. "impact_vine-boom"),
                 o "skip" para itapon, tapos:
                 python3 python/sfx_chop.py apply
   -> sounds/sfx/<name>_NN.wav, at buburahin ang _chop/
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from editor.common import SFX_DIR  # noqa: E402

CHOP = SFX_DIR / "_chop"
SR = 48000


def _decode(src: Path) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-vn", "-ac", "2", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


def _segments(x: np.ndarray, db: float, min_sil: float, min_len: float) -> list[tuple[float, float]]:
    mono = np.abs(x).max(1)
    hop = int(SR * 0.01)
    n = len(mono) // hop
    env = 20 * np.log10(mono[:n * hop].reshape(n, hop).max(1) + 1e-9)
    loud = env > db
    segs, start, quiet = [], None, 0
    gap = int(min_sil / 0.01)
    for i, on in enumerate(loud):
        if on:
            if start is None:
                start = i
            quiet = 0
        elif start is not None:
            quiet += 1
            if quiet >= gap:
                segs.append((start, i - quiet + 1))
                start, quiet = None, 0
    if start is not None:
        segs.append((start, n))
    return [(a * 0.01, b * 0.01) for a, b in segs if (b - a) * 0.01 >= min_len]


def _features(y: np.ndarray) -> dict:
    m = y.mean(1)
    dur = len(m) / SR
    peak = float(np.abs(m).max() + 1e-9)
    env = np.abs(m)
    attack = float(np.argmax(env > 0.5 * peak) / SR)
    w = 2048
    frames = [m[i:i + w] for i in range(0, max(len(m) - w, 1), w // 2)] or [np.pad(m, (0, w - len(m)))]
    freqs = np.fft.rfftfreq(w, 1 / SR)
    cents, flat, rms = [], [], []
    for f in frames:
        f = np.pad(f, (0, w - len(f)))
        S = np.abs(np.fft.rfft(f * np.hanning(w))) + 1e-9
        cents.append(float((freqs * S).sum() / S.sum()))
        flat.append(float(np.exp(np.log(S).mean()) / S.mean()))
        rms.append(float(np.sqrt((f ** 2).mean())))
    rms = np.array(rms)
    wts = rms / (rms.sum() + 1e-9)
    cent = float((np.array(cents) * wts).sum())
    noise = float((np.array(flat) * wts).sum())
    half = len(rms) // 2 or 1
    trend = float(np.log((rms[half:].mean() + 1e-9) / (rms[:half].mean() + 1e-9)))  # >0 = lumalakas (riser)
    cslope = float(np.polyfit(np.arange(len(cents)), cents, 1)[0]) if len(cents) > 2 else 0.0
    # gaano karaming hiwalay na tama (typing/clicks)
    hop = int(SR * 0.01)
    e = env[:len(env) // hop * hop].reshape(-1, hop).max(1)
    hits = int(((e[1:] > 0.4 * peak) & (e[:-1] <= 0.4 * peak)).sum())
    return dict(duration=round(dur, 3), peak_db=round(20 * np.log10(peak), 1), attack=round(attack, 3),
                centroid=round(cent), noisiness=round(noise, 3), trend=round(trend, 2),
                centroid_slope=round(cslope, 1), hits=hits)


def _guess(f: dict) -> str:
    """Hula lang ito, base sa tunog. Ang huling pangalan ay pipiliin pa rin pagkatapos makita/marinig."""
    d, c, nz, atk = f["duration"], f["centroid"], f["noisiness"], f["attack"]
    if f["hits"] >= 4 and d < 3 and c > 2000:
        return "typing"
    if f["trend"] > 0.8 and d > 1.0:
        return "riser"
    if d < 0.4 and c > 6000 and nz > 0.1:
        return "flash"
    if d < 0.35 and atk < 0.05:
        return "pop"
    if atk > 0.08 and d < 1.5:
        return "whoosh"
    if c < 900 and atk < 0.05:
        return "impact"
    if nz < 0.02 and c > 1200:
        return "ding"
    if nz > 0.3:
        return "glitch"
    return "misc"


def chop(src: Path, db: float, min_sil: float, min_len: float, cuts: list[float] | None = None) -> None:
    if CHOP.exists():
        shutil.rmtree(CHOP)
    CHOP.mkdir(parents=True)
    x = _decode(src)
    if db is None:  # relative sa lakas ng buong file
        p = 20 * np.log10(np.abs(x).max() + 1e-9)
        db = p - 45
    segs = _segments(x, db, min_sil, min_len)
    for c in sorted(cuts or []):  # manual na hiwa para sa magkakadikit na sounds
        segs = [p for a, b in segs for p in (((a, c), (c, b)) if a < c < b else ((a, b),))]
    print(f"{len(segs)} na sound ang nahanap (threshold {db:.0f} dBFS)")
    out = []
    has_video = any(s.get("codec_type") == "video" and s.get("disposition", {}).get("attached_pic", 0) == 0
                    for s in json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json",
                                                        str(src)], capture_output=True, text=True).stdout)["streams"])
    for i, (a, b) in enumerate(segs, 1):
        prev_end = segs[i - 2][1] if i > 1 else 0.0
        next_start = segs[i][0] if i < len(segs) else len(x) / SR
        a2, b2 = max(a - 0.02, prev_end), min(b + 0.05, next_start)  # huwag pumasok sa katabing sound
        y = x[int(a2 * SR):int(b2 * SR)].copy()
        fade = min(int(0.01 * SR), len(y) // 4)
        if fade:
            y[-fade:] *= np.linspace(1, 0, fade)[:, None]
        f = _features(y)
        name = f"{i:02d}"
        wav = CHOP / f"{name}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                        "-c:a", "pcm_s16le", str(wav)], input=y.astype(np.float32).tobytes(), check=True)
        if has_video:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{(a + b) / 2:.2f}", "-i", str(src),
                            "-frames:v", "1", "-vf", "scale=320:-2", str(CHOP / f"{name}.jpg")])
        out.append({"id": name, "start": round(a, 3), "end": round(b, 3), **f, "guess": _guess(f), "name": ""})
        print(f"  {name}  {a:7.2f}-{b:7.2f}s  {f['duration']:5.2f}s  -> {out[-1]['guess']}")
    (CHOP / "segments.json").write_text(json.dumps({"source": str(src), "segments": out}, indent=1))
    _preview(out, has_video)
    print(f"\nTingnan: {CHOP/'preview.png'}" + (f" at {CHOP/'frames.png'}" if has_video else ""))


def _preview(segs: list[dict], has_video: bool) -> None:
    font = Path(__file__).resolve().parents[1] / "renderer/public/fonts/Montserrat.ttf"
    tiles = []
    for s in segs:
        t = CHOP / f"{s['id']}_p.png"
        label = f"{s['id']} {s['duration']}s {s['guess']}".replace(":", r"\:")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CHOP / f"{s['id']}.wav"), "-lavfi",
                        f"showspectrumpic=s=300x100:legend=0:scale=log,drawtext=fontfile={font}:text='{label}':"
                        "fontcolor=yellow:fontsize=16:x=4:y=4:box=1:boxcolor=black@0.6", str(t)], check=True)
        tiles.append(t)
    for kind, files in (("preview", tiles), ("frames", [CHOP / f"{s['id']}.jpg" for s in segs] if has_video else [])):
        files = [f for f in files if f.exists()]
        if not files:
            continue
        cols = 5
        rows = (len(files) + cols - 1) // cols
        inputs = sum((["-i", str(f)] for f in files), [])
        scale = "scale=300:-2," if kind == "frames" else ""
        chain = "".join(f"[{i}]{scale}setsar=1[v{i}];" for i in range(len(files)))
        tile_h = 100 if kind == "preview" else None
        if tile_h is None:
            h = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height", "-of", "csv=p=0",
                                str(files[0])], capture_output=True, text=True).stdout.strip().split(",")
            tile_h = int(int(h[1]) * 300 / int(h[0]))
        layout = "|".join(f"{(i % cols) * 300}_{(i // cols) * tile_h}" for i in range(len(files)))
        if len(files) == 1:
            shutil.copy(files[0], CHOP / f"{kind}.png")
            continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex",
                        chain + "".join(f"[v{i}]" for i in range(len(files))) +
                        f"xstack=inputs={len(files)}:layout={layout}:fill=black", str(CHOP / f"{kind}.png")],
                       check=True)
    for t in tiles:
        t.unlink()


def fingerprint(path: Path) -> tuple[np.ndarray, float]:
    """Hugis ng tunog: lakas sa 24 frequency bands x 32 time steps (para sa duplicate check)."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.float32)
    a = np.abs(m)
    keep = np.where(a > a.max() * 0.01)[0]  # tanggalin ang katahimikan sa simula/dulo (-40 dB)
    if len(keep):
        m = m[keep[0]:keep[-1] + 1]
    dur = len(m) / 16000
    w, hop = 512, 256
    m = np.pad(m, (0, max(0, w - len(m))))
    fr = np.stack([m[i:i + w] for i in range(0, len(m) - w + 1, hop)])
    S = np.abs(np.fft.rfft(fr * np.hanning(w), axis=1)) ** 2
    edges = np.unique(np.geomspace(2, S.shape[1] - 1, 25).astype(int))
    B = np.stack([S[:, a:b].sum(1) for a, b in zip(edges[:-1], edges[1:])], 1)
    B = np.log10(B + 1e-10)
    idx = np.linspace(0, len(B) - 1, 32)
    B = np.stack([np.interp(idx, np.arange(len(B)), B[:, k]) for k in range(B.shape[1])], 1).ravel()
    B = (B - B.mean()) / (B.std() + 1e-9)
    return B, dur


def find_duplicate(path: Path, others: list[Path], thresh: float = 0.9) -> tuple[Path, float] | None:
    fp, d = fingerprint(path)
    best = None
    for o in others:
        fo, do = fingerprint(o)
        if not (0.7 < d / max(do, 1e-3) < 1.43) or len(fo) != len(fp):
            continue
        sim = float(np.dot(fp, fo) / len(fp))
        if sim >= thresh and (best is None or sim > best[1]):
            best = (o, sim)
    return best


def apply() -> None:
    data = json.loads((CHOP / "segments.json").read_text())
    used: dict[str, int] = {}
    for f in SFX_DIR.glob("*.wav"):
        m = re.match(r"(.+)_(\d+)$", f.stem)
        if m:
            used[m.group(1)] = max(used.get(m.group(1), 0), int(m.group(2)))
    kept = 0
    for s in data["segments"]:
        name = (s.get("name") or s["guess"]).strip().lower().replace(" ", "-")
        if name == "skip":
            continue
        dup = find_duplicate(CHOP / f"{s['id']}.wav", sorted(SFX_DIR.glob("*.wav")))
        if dup:
            print(f"  {s['id']} -> DUPLICATE ng {dup[0].name} ({dup[1]:.0%}), hindi isinama")
            continue
        n = used.get(name, 0) + 1
        used[name] = n
        dst = SFX_DIR / f"{name}_{n:02d}.wav"
        # normalize sa -3 dBFS peak para pare-pareho ang lakas
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CHOP / f"{s['id']}.wav"), "-af",
                        f"volume={-3 - s['peak_db']:.1f}dB", "-c:a", "pcm_s16le", str(dst)], check=True)
        kept += 1
        print(f"  {s['id']} -> {dst.name}")
    shutil.rmtree(CHOP)
    print(f"{kept} na SFX ang nailagay sa {SFX_DIR}")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("chop")
    c.add_argument("src", type=Path)
    c.add_argument("--db", type=float, default=None, help="silence threshold sa dBFS (default: peak - 45)")
    c.add_argument("--min-silence", type=float, default=0.25)
    c.add_argument("--min-len", type=float, default=0.05)
    c.add_argument("--cuts", type=lambda v: [float(t) for t in v.split(",")], default=None,
                   help="dagdag na hiwa (segundo), hal. 2.8,4.12 para sa magkakadikit na sounds")
    sub.add_parser("apply")
    a = ap.parse_args()
    chop(a.src, a.db, a.min_silence, a.min_len, a.cuts) if a.cmd == "chop" else apply()


if __name__ == "__main__":
    main()
