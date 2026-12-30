"""AI narrator voice (Kokoro TTS, libre at offline).

  python3 python/tts.py "iShowSpeed just discovered fake shoes in Malaysia!" out.wav --voice am_michael --speed 1.1

Mga boses na bagay sa storytime: am_michael, am_adam, am_puck, am_fenrir (lalaki), af_heart, af_bella (babae).
Ang --json ay naglalagay ng tagal ng bawat linya (para sa timing ng caption).
"""
import argparse, json, sys
from pathlib import Path
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

M = Path(__file__).resolve().parent.parent / "models" / "kokoro"
_k = None

def kokoro():
    global _k
    if _k is None:
        _k = Kokoro(str(M / "kokoro-v1.0.onnx"), str(M / "voices-v1.0.bin"))
    return _k

def say(text, out, voice="am_michael", speed=1.1, lang="en-us"):
    a, sr = kokoro().create(text, voice=voice, speed=speed, lang=lang)
    # tanggalin ang katahimikan sa simula at dulo para eksakto ang timing
    nz = np.where(np.abs(a) > 0.01)[0]
    if len(nz):
        a = a[max(0, nz[0] - int(0.02 * sr)): nz[-1] + int(0.06 * sr)]
    sf.write(out, a, sr)
    return len(a) / sr

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("text"); ap.add_argument("out")
    ap.add_argument("--voice", default="am_michael"); ap.add_argument("--speed", type=float, default=1.1)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    d = say(a.text, a.out, a.voice, a.speed)
    print(json.dumps({"out": a.out, "dur": round(d, 3)}) if a.json else f"{a.out} {d:.2f}s")
