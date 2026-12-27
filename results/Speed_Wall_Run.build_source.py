"""Speed_Wall_Run: "physics challenge": nasa ilalim ng pink na butas si Speed, at ang tanging paraan paakyat ay tumakbo
paikot sa pader. Source: 9:16 na clip (1080x1920) mula sa user. Walang crop maliban sa bahagyang zoom sa intro."""
import json, subprocess, tempfile
from pathlib import Path

SRC = "raw-videos/Speed_Slide.mp4"
OUT = "raw-videos/Speed_Wall_Run_cut.mp4"
W, H = 1080, 1920
# (start, end, mode, zoom, x_center, y_center)   mode: n=normal, rev=rewind (walang tunog)
SEG = [
    (14.5, 16.7, "n", 1.0, 0.5, 0.5),      # 0 HOOK: tumatakbo nang patagilid sa pader, dumaan sa harap ng camera
    (0.5, 16.7, "rev", 1.0, 0.5, 0.5),     # 1 rewind (~0.9 s)
    (0.5, 6.4, "n", 1.3, 0.5, 0.42),       # 2 "This is the physics challenge… I'm stuck down there. Let's go"
    (8.4, 21.5, "n", 1.0, 0.5, 0.5),       # 3 ang takbo paikot sa pader -> naka-akyat -> mukha sa camera (photo ending)
]
VF = "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1"
A = "aresample=48000,aformat=channel_layouts=stereo"
tmp = Path(tempfile.mkdtemp())
parts, offs, t = [], [], 0.0
for i, (a, b, m, z, xc, yc) in enumerate(SEG):
    p = tmp / f"p{i:02d}.mp4"
    if m == "rev":
        d, n = 0.9, 27
        step = int((b - a) * 30 / n)
        v = f"select='not(mod(n\\,{step}))',setpts=N/30/TB,reverse,{VF}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", SRC,
                        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-vf", v, "-map", "0:0", "-map", "1:a",
                        "-t", str(d), "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k",
                        str(p)], check=True)
    else:
        d = b - a
        cw, ch = round(W / z / 2) * 2, round(H / z / 2) * 2
        cx = min(max(xc * W - cw / 2, 0), W - cw)
        cy = min(max(yc * H - ch / 2, 0), H - ch)
        v = f"crop={cw}:{ch}:{cx:.0f}:{cy:.0f},{VF}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", f"{d:.3f}", "-i", SRC, "-map", "0:0", "-map", "0:a",
                        "-vf", v, "-af", A, "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac",
                        "-b:a", "192k", str(p)], check=True)
    parts.append(p)
    offs.append({"a": a, "b": b, "mode": m, "out": round(t, 3), "dur": round(d, 3)})
    t += d
    print(i, offs[-1], flush=True)
lst = tmp / "list.txt"
lst.write_text("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", OUT], check=True)
json.dump(offs, open("results/Speed_Wall_Run.segs.json", "w"), indent=1)
print("total", round(t, 2))
