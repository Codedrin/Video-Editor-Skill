"""Fabric_Expert (clip #15): nagkunwaring "fabric expert" si Speed, puro imbento ("the symbol of life means the symbol of life").
Ginaya ang ref "Bro leaked his secret game" (Deagzz): word captions, color/B&W flash, skull ending. Tracked 9:16 + AI upscale (--hd)."""
import json, subprocess, sys
HD = "--hd" in sys.argv
AUDIO_ONLY = "--audio-only" in sys.argv
SRC = "results/clips/japan_picks/15_Bro_Became_A_Fabric_Expert.mp4"
OUT = "raw-videos/Fabric_Expert_cut.mp4"
CW = 202
# (start, end, x_start, x_end, speed, mode, zoom, y_center)  mode: n=normal, rev=rewind, m=normal pero walang tunog
SEG = [
    # F = nakatutok sa TELA (kamay na tumuturo), M = mukha (reaction lang)
    (51.66, 52.2, 0.28, 0.28, 1, "n", 1.2, 0.68),    # 0 F HOOK: "this patch"
    (52.2, 53.6, 0.22, 0.26, 1, "n", 1.2, 0.72),     # 1 F goes for around like
    (53.6, 55.3, 0.72, 0.70, 1, "n", 1.0, 0.5),      # 2 M $500 on the market
    (5.2, 55.3, 0.40, 0.40, 55, "rev", 1.0, 0.5),    # 3 rewind (~0.9 s)
    (5.22, 7.05, 0.25, 0.33, 1, "n", 1.15, 0.6),     # 4 F do you see this pattern right here?
    (8.5, 9.3, 0.72, 0.72, 1, "n", 1.0, 0.5),        # 5 M this is really rare
    (9.72, 11.6, 0.36, 0.40, 1, "n", 1.15, 0.65),    # 6 F this is the takina pattern
    (17.86, 19.6, 0.28, 0.28, 1, "n", 1.1, 0.65),    # 7 F it's never seen anywhere else
    (19.6, 20.8, 0.70, 0.70, 1, "n", 1.0, 0.5),      # 8 M but in Japan
    (34.7, 36.65, 0.26, 0.30, 1, "n", 1.1, 0.65),    # 9 F this is like the most flexible one
    (51.66, 52.2, 0.28, 0.28, 1, "n", 1.2, 0.68),    # 10 F "this patch"
    (52.2, 53.6, 0.22, 0.26, 1, "n", 1.2, 0.72),     # 11 F goes for around like
    (53.6, 55.3, 0.72, 0.70, 1, "n", 1.0, 0.5),      # 12 M $500 on the market
    (62.36, 64.5, 0.16, 0.20, 1, "n", 1.25, 0.85),     # 13 F the Texas staple right here. Wow.
    (79.1, 79.8, 0.62, 0.62, 1, "n", 1.0, 0.5),      # 14 M don't chat
    (79.8, 81.3, 0.26, 0.26, 1, "n", 1.2, 0.75),     # 15 F did y'all know the symbol of life?
    (81.86, 82.8, 0.28, 0.28, 1, "n", 1.15, 0.7),    # 16 F this one right here
    (82.8, 86.45, 0.64, 0.80, 1, "n", 1.0, 0.5),     # 17 M the symbol of life MEANS the symbol of life if you know what I mean
    (8.6, 8.9, 0.72, 0.72, 1, "m", 1.15, 0.45),      # 18 smirk sa camera (naka-mute) -> freeze ending
]
A = "aresample=48000,aformat=channel_layouts=stereo"
fc, cat, t, offs = [], "", 0.0, []
for i, (a, b, x0, x1, sp, m, z, yc) in enumerate(SEG):
    d = (b - a) / sp
    cw, ch = round(CW / z / 2) * 2, round(360 / z / 2) * 2
    lo, hi = cw / 2 / 640, 1 - cw / 2 / 640
    x0, x1 = min(max(x0, lo), hi), min(max(x1, lo), hi)
    cx = f"(({x0}+({x1}-{x0})*min(t/{d:.3f},1))*640-{cw}/2)"
    cy = min(max(yc * 360 - ch / 2, 0), 360 - ch)
    post = (f",scale={CW}:360:flags=lanczos" if z != 1 else "") if HD else ",scale=1080:1920:flags=lanczos,unsharp=5:5:1.0"
    crop = f"crop={cw}:{ch}:'{cx}':{cy:.0f}{post},fps=30,format=yuv420p,setsar=1"
    if m == "rev":
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,reverse,setpts=PTS/{sp},trim=0:{d:.3f},setpts=PTS-STARTPTS,{crop}[v{i}]")
    else:
        fc.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},{crop}[v{i}]")
    if m == "n":
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A}[a{i}]")
    else:
        fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d:.3f}[a{i}]")
    cat += f"[v{i}][a{i}]"
    offs.append({"a": a, "b": b, "speed": sp, "mode": m, "out": round(t, 3), "dur": round(d, 3)})
    t += d
fc.append(f"{cat}concat=n={len(SEG)}:v=1:a=1[v][a]")
if AUDIO_ONLY:
    afc = [x for x in fc if not x.startswith("[0:v]")]
    afc[-1] = "".join(f"[a{i}]" for i in range(len(SEG))) + f"concat=n={len(SEG)}:v=0:a=1[a]"
    tmp = OUT.replace(".mp4", "_a.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-i", OUT, "-filter_complex", ";".join(afc), "-map", "1:v",
                    "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", tmp], check=True)
    import os; os.replace(tmp, OUT)
else:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "8" if HD else "16", "-preset", "fast", "-c:a", "aac", "-b:a", "192k",
                    OUT.replace(".mp4", "_lo.mp4") if HD else OUT], check=True)
    if HD:
        subprocess.run([sys.executable, "python/upscale.py", OUT.replace(".mp4", "_lo.mp4"), OUT], check=True)
json.dump(offs, open("results/Fabric_Expert.segs.json", "w"), indent=1)
for i, o in enumerate(offs): print(i, o)
print("total", round(t, 2))
