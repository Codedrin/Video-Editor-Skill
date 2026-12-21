"""Samurai Part 2 (I'm a samurai): full 9:16 tracked crop + AI upscale (--hd)."""
import json, subprocess, sys
HD = "--hd" in sys.argv
AUDIO_ONLY = "--audio-only" in sys.argv  # palitan lang ang audio ng existing OUT (walang re-upscale)  # native 202x360 na crop -> AI upscale (python/upscale.py) -> 1080x1920
SRC = "results/clips/japan_picks/05_Speed_Becomes_A_Samurai.mp4"
OUT = "raw-videos/Samurai_Part2_cut.mp4"
CW = 202  # 9:16 na bintana sa 640x360
# (start, end, x_start, x_end, speed, mode)  x = gitna ng crop (0-1). mode: n / rev / slow
# (start, end, x_start, x_end, speed, mode, zoom, y_center)  zoom>1 = close-up (mas maliit na crop window)
SEG = [
    (74.6, 75.5, 0.50, 0.53, 0.5, "slow", 1.0, 0.5),   # 0 HOOK: ang hiwa sa slow-mo
    (40.0, 75.5, 0.50, 0.50, 39.4, "rev", 1.0, 0.5),   # 1 rewind (~0.9 s)
    (3.2, 4.3, 0.42, 0.40, 1, "n", 1.25, 0.42),        # 2 It's your challenge (close kay Speed)
    (38.9, 40.0, 0.25, 0.25, 1, "n", 1.15, 0.4),       # 3 Sensei: feel your emotions
    (46.6, 48.4, 0.62, 0.64, 1, "n", 1.1, 0.45),       # 4 binunot ang espada
    (62.8, 64.5, 0.63, 0.63, 1, "n", 1.6, 0.3),       # 5 close-up: every anime I've watched
    (65.3, 67.3, 0.38, 0.40, 1, "n", 1.0, 0.5),        # 6 kay Sensei hawak ang labanos (JP: One Piece)
    (67.9, 70.5, 0.63, 0.63, 1, "n", 1.45, 0.3),      # 7 close-up: Japan is my dream country
    (71.9, 73.6, 0.60, 0.60, 1, "n", 1.5, 0.42),       # 8 extreme close-up: I am Speed
    (73.9, 76.3, 0.50, 0.58, 1, "n", 1.0, 0.5),        # 9 ANG HIWA (kita ang labanos)
    (74.5, 75.6, 0.50, 0.53, 0.3, "slow", 1.1, 0.45),   # 10 instant replay
    (76.3, 79.2, 0.68, 0.60, 1, "n", 1.35, 0.36),      # 11 sigaw: SENSEI!
    (85.2, 88.7, 0.53, 0.47, 1, "n", 1.05, 0.45),      # 12 I'M A SAMURAI!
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
json.dump(offs, open("results/Samurai_Part2.segs.json", "w"), indent=1)
for i, o in enumerate(offs): print(i, o)
print("total", round(t, 2))
