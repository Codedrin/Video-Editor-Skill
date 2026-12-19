#!/usr/bin/env python3
"""Object/person tracking para sa name tags, circles at arrows na sumusunod sa tao.

Binibigyan ng simula (box sa paligid ng tao sa unang frame), at sinusundan ito
gamit ang OpenCV tracker. Ang output ay keyframes {t, x, y} (fraction ng screen)
na puwedeng ilagay sa edit.json (nameTags[].keyframes / circles[].keyframes).

Halimbawa:
  python python/track.py renderer/public/work/I_Met_BTS/prepped.mp4 \
      --start 0.35 --end 2.4 --box 430,850,100,300 --anchor top
"""
from __future__ import annotations

import argparse
import json

import cv2
import numpy as np


def track(video: str, start: float, end: float, box: tuple[int, int, int, int],
          anchor: str = "center", every: float = 0.1, smooth: int = 5) -> list[dict]:
    cap = cv2.VideoCapture(video)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    W = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    H = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(start * fps)))
    ok, frame = cap.read()
    if not ok:
        raise SystemExit("hindi mabasa ang frame")
    tracker = cv2.TrackerMIL_create()
    tracker.init(frame, box)
    pts, t, last = [], start, box
    while t <= end:
        x, y, w, h = last
        if anchor == "top":
            px, py = x + w / 2, y
        elif anchor == "bottom":
            px, py = x + w / 2, y + h
        else:
            px, py = x + w / 2, y + h / 2
        pts.append((t, px / W, py / H))
        ok, frame = cap.read()
        if not ok:
            break
        found, b = tracker.update(frame)
        if found:
            last = tuple(int(v) for v in b)
        t += 1 / fps
    cap.release()
    arr = np.array(pts)
    if len(arr) > smooth:
        k = np.ones(smooth) / smooth
        for col in (1, 2):
            pad = np.pad(arr[:, col], (smooth // 2, smooth // 2), mode="edge")
            arr[:, col] = np.convolve(pad, k, mode="valid")
    out, next_t = [], start
    for t, x, y in arr:
        if t + 1e-6 >= next_t:
            out.append({"t": round(float(t), 3), "x": round(float(x), 4), "y": round(float(y), 4)})
            next_t += every
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--start", type=float, required=True)
    ap.add_argument("--end", type=float, required=True)
    ap.add_argument("--box", required=True, help="x,y,w,h sa pixels ng video sa --start")
    ap.add_argument("--anchor", choices=["top", "center", "bottom"], default="center")
    a = ap.parse_args()
    box = tuple(int(v) for v in a.box.split(","))
    print(json.dumps(track(a.video, a.start, a.end, box, a.anchor)))


if __name__ == "__main__":
    main()
