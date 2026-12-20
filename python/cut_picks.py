"""Puputulin ang mga napiling clip mula sa mahabang stream ayon sa picks.txt.

  python3 python/cut_picks.py raw-videos/streams/stream.mp4 results/clips/japan_picks/picks.txt

Format ng picks.txt (isang clip bawat linya):  NN|Pangalan|H:MM:SS|H:MM:SS
Kung may transcript ng buong stream (words.json), gagawa rin ng NN_Pangalan.words.json bawat clip.
"""
import argparse
import json
import subprocess
from pathlib import Path


def sec(t: str) -> int:
    h, m, s = map(int, t.split(":"))
    return h * 3600 + m * 60 + s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stream")
    ap.add_argument("picks")
    ap.add_argument("--words", help="words.json ng buong stream (opsyonal)")
    a = ap.parse_args()
    out = Path(a.picks).parent
    words = json.loads(Path(a.words).read_text()) if a.words else None
    for line in Path(a.picks).read_text().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        n, name, s, e = line.strip().split("|")
        s, e = sec(s), sec(e)
        base = out / f"{n}_{name}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s), "-i", a.stream, "-t", str(e - s),
                        "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-c:a", "aac", "-b:a", "160k",
                        f"{base}.mp4"], check=True)
        if words:
            ws = [dict(w, start=round(w["start"] - s, 3), end=round(w["end"] - s, 3)) for w in words if s <= w["start"] < e]
            Path(f"{base}.words.json").write_text(json.dumps(ws))
        print(f"{n} {name} ({e - s}s)")


if __name__ == "__main__":
    main()
