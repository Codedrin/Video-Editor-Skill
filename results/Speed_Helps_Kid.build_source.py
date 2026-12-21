"""Speed_Helps_Kid (clip #21): batang nakabangga sa kotse, sinagot ni Speed. Tracked 9:16 + brighten (gabi) + AI upscale (--hd)."""
import json, subprocess, sys
HD = "--hd" in sys.argv
AUDIO_ONLY = "--audio-only" in sys.argv  # palitan lang ang audio ng existing OUT (walang re-upscale)  # native 202x360 na crop -> AI upscale (python/upscale.py) -> 1080x1920
SRC = "results/clips/japan_picks/21_Speed_Pays_For_Kids_Bike_Crash.mp4"
OUT = "raw-videos/Speed_Helps_Kid_cut.mp4"
CW = 202  # 9:16 na bintana sa 640x360
# (start, end, x_start, x_end, speed, mode, zoom, y_center)  zoom>1 = close-up
SEG = [
    (80.7, 82.3, 0.53, 0.53, 1, "n", 1.0, 0.5),     # 0 HOOK: tell that driver I'll pay for it, it ain't that serious
    (20.0, 82.3, 0.45, 0.45, 69, "rev", 1.0, 0.5),    # 1 rewind (~0.9 s)
    (25.2, 29.9, 0.42, 0.42, 1, "n", 1.15, 0.45),     # 2 (sa kotse) he just has to give him his number
    (30.7, 32.8, 0.36, 0.36, 1, "n", 1.25, 0.42),     # 3 let me get out real quick / bro it's a kid
    (33.7, 37.6, 0.34, 0.38, 1, "n", 1.25, 0.42),     # 4 it's a kid riding a bike, he accidentally hit the car
    (59.8, 60.7, 0.38, 0.38, 1, "n", 1.0, 0.5),       # 5 (labas) you hit the bike into the car?
    (61.7, 64.5, 0.38, 0.38, 1, "n", 1.1, 0.5),       # 6 it's okay, no problem
    (64.7, 69.5, 0.40, 0.33, 1, "n", 1.05, 0.45),      # 7 driver, it's okay, I will pay
    (70.6, 72.4, 0.30, 0.30, 1, "n", 1.0, 0.5),       # 8 you good, you good (sa bata)
    (80.6, 84.4, 0.50, 0.50, 1, "n", 1.0, 0.5),       # 9 tell that driver I'll pay for it... watch your bike
    (85.3, 87.0, 0.47, 0.47, 1, "n", 1.1, 0.5),       # 10 be careful, be careful
    (101.0, 102.3, 0.45, 0.43, 1, "n", 1.1, 0.42),    # 11 thank you + nakangiti si Speed sa camera
    (110.0, 112.6, 0.45, 0.42, 1, "n", 1.0, 0.5),     # 12 there's no mark on the car, driver it's okay
    (135.0, 136.6, 0.47, 0.47, 1, "n", 1.2, 0.42),    # 13 (sa kotse) he's 12 years old
    (87.5, 88.25, 0.45, 0.45, 1, "n", 1.0, 0.5),      # 14 LITRATO: magkatabi si Speed at ang bata (freeze ending dito)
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
    crop = f"crop={cw}:{ch}:'{cx}':{cy:.0f}{post},eq=gamma=1.35:contrast=1.06:saturation=1.15,fps=30,format=yuv420p,setsar=1"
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
json.dump(offs, open("results/Speed_Helps_Kid.segs.json", "w"), indent=1)
for i, o in enumerate(offs): print(i, o)
print("total", round(t, 2))
