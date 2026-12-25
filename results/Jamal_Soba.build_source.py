"""Jamal_Soba: wanko soba contest, si Jamal laban sa world champion (51 vs 45 na mangkok).
Source: 9:16 na footage na upload ng user (720x1280, naka-rotate). Hindi na kailangan ng tracked crop:
zoom/x/y lang kada segment, tapos lanczos papuntang 1080x1920."""
import json, subprocess, sys

SRC = "raw-videos/Jamal_Soba_src.mp4"
OUT = "raw-videos/Jamal_Soba_cut.mp4"
W, H = 720, 1280
# (start, end, speed, mode, zoom, x_center, y_center)  mode: n=normal, rev=rewind, m=walang tunog
SEG = [
    (26.3, 28.75, 1, "n", 1.25, 0.5, 0.45),     # 0 HOOK: "3, 2, 1, FINISH!" (Speed nakataas ang kamay)
    (0.2, 28.75, 31, "rev", 1.0, 0.5, 0.5),    # 1 rewind (~0.9 s)
    (0.0, 3.15, 1, "n", 1.0, 0.5, 0.5),        # 2 "wanko soba challenge, who can eat more, Jamal or the world champion?"
    (3.2, 4.3, 1, "n", 1.0, 0.5, 0.5),         # 3 "let's go!"
    (5.7, 9.3, 1, "n", 1.0, 0.5, 0.5),         # 4 split-screen: "come on Jamal… come on bro, you're losing!"
    (13.8, 16.5, 1, "n", 1.0, 0.5, 0.5),       # 5 "come on Jamal, he's killing bro, he's winning right now!"
    (17.5, 18.8, 1, "n", 1.1, 0.5, 0.42),      # 6 "again Jamal!" (nire-refill ang mangkok)
    (26.3, 28.75, 1, "n", 1.25, 0.5, 0.45),     # 7 "3, 2, 1, finish!"
    (33.4, 36.6, 1, "n", 1.0, 0.5, 0.5),       # 8 bilang sa champion: "that's 50… 51"
    (37.5, 41.6, 1, "n", 1.0, 0.5, 0.5),       # 9 "and this… he has 45" (si Jamal)
    (42.85, 44.5, 1, "n", 1.4, 0.6, 0.59),       # 10 nag-flex ang champion -> skull freeze
]
A = "aresample=48000,aformat=channel_layouts=stereo"
fc, cat, t, offs = [], "", 0.0, []
for i, (a, b, sp, m, z, xc, yc) in enumerate(SEG):
    d = (b - a) / sp
    cw, ch = round(W / z / 2) * 2, round(H / z / 2) * 2
    cx = min(max(xc * W - cw / 2, 0), W - cw)
    cy = min(max(yc * H - ch / 2, 0), H - ch)
    v = f"crop={cw}:{ch}:{cx:.0f}:{cy:.0f},scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,fps=30,format=yuv420p,setsar=1"
    if m == "rev":
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,reverse,setpts=PTS/{sp},trim=0:{d:.3f},setpts=PTS-STARTPTS,{v}[v{i}]")
    else:
        fc.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},{v}[v{i}]")
    if m == "n":
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A}[a{i}]")
    else:
        fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d:.3f}[a{i}]")
    cat += f"[v{i}][a{i}]"
    offs.append({"a": a, "b": b, "speed": sp, "mode": m, "out": round(t, 3), "dur": round(d, 3)})
    t += d
fc.append(f"{cat}concat=n={len(SEG)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", OUT], check=True)
json.dump(offs, open("results/Jamal_Soba.segs.json", "w"), indent=1)
for i, o in enumerate(offs):
    print(i, o)
print("total", round(t, 2))
