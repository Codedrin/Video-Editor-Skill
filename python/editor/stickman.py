"""Para sa 3D stickman narrator: gumawa ng 'env' (lakas ng boses bawat frame, 0-1) mula sa mga narration wav."""
import subprocess

import numpy as np


def _load(path, sr=16000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def envelope(items, total, fps=30, sr=16000):
    """items = [(wav_path, start_sec_sa_video)], total = haba ng video (s). Ibinabalik: listahan ng 0-1 bawat frame."""
    n = int(np.ceil(total * fps)) + 1
    env = np.zeros(n)
    hop = sr // fps
    for path, t0 in items:
        a = _load(path, sr)
        for i in range(0, len(a) // hop):
            f = int(round(t0 * fps)) + i
            if 0 <= f < n:
                env[f] = max(env[f], float(np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2))))
    if env.max() > 0:
        env = env / np.percentile(env[env > 0], 95)
    env = np.clip(env, 0, 1)
    # bahagyang pakinisin (para hindi kumikislap ang bibig) pero mabilis pa ring sumara
    out = env.copy()
    for i in range(1, n):
        out[i] = max(env[i], out[i - 1] * 0.55)
    return [round(float(x), 3) for x in out]
