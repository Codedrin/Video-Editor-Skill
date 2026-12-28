"""Who_Ate_The_Fried_Chicken: hinanap ni Speed ang fried chicken, si Jamal pala ang kumain (puno ang bibig).
Full 9:16 tracked crop + AI upscale (--hd)."""
import json, subprocess, sys
HD = "--hd" in sys.argv
AUDIO_ONLY = "--audio-only" in sys.argv
SRC = "results/clips/japan_picks/10_Who_Ate_The_Fried_Chicken.mp4"
OUT = "raw-videos/Who_Ate_The_Fried_Chicken_cut.mp4"
CW = 202  # 9:16 na bintana sa 640x360
# (start, end, x_start, x_end, speed, mode, zoom, y_center)
SEG = [
    (61.3, 62.4, 0.48, 0.50, 1, "n", 1.3, 0.42),       # 0 HOOK (pahiwatig lang): lumabas si Jamal, takip ang bibig. Putol bago ang "You ate it."
    (40.0, 63.3, 0.50, 0.50, 25.9, "rev", 1.0, 0.5),   # 1 rewind (~0.9 s)
    (2.3, 4.35, 0.60, 0.62, 1, "n", 1.15, 0.4),        # 2 "Bro, who ate the fried chicken, bro?"
    (30.7, 32.3, 0.60, 0.42, 1, "n", 1.1, 0.42),       # 3 "Nah bro, let's get to the bottom of this"
    (46.0, 48.4, 0.72, 0.50, 1, "n", 1.2, 0.38),       # 4 "Jamal has it? Jamal, he's eating it."
    (50.2, 52.5, 0.32, 0.45, 1, "n", 1.0, 0.5),        # 5 "He's stuffed it in his mouth. Yo, Jamal."
    (56.1, 57.8, 0.45, 0.45, 1, "n", 1.0, 0.5),        # 6 sa loob ng kotse: "Really? Really?"
    (61.3, 63.3, 0.48, 0.53, 1, "n", 1.3, 0.42),       # 7 lumabas si Jamal: "Jamal where's it at? You ate it."
    (63.3, 66.8, 0.62, 0.64, 1, "n", 1.2, 0.42),       # 8 "You ate the fried chicken." "Wow."
    (69.6, 73.55, 0.24, 0.24, 1, "n", 1.2, 0.38),      # 9 Speed: "I was looking forward to that fried chicken… I need protein"
    (73.55, 76.4, 0.68, 0.68, 1, "n", 1.2, 0.42),      # 10 Jamal: "No I didn't." "I need protein too."
    (85.5, 90.4, 0.40, 0.46, 1, "n", 1.0, 0.5),        # 11 kay Sensei: "He said it'd be hard to finish his training. He ate the chicken."
    (74.2, 74.8, 0.73, 0.73, 1, "n", 1.2, 0.42),       # 12 tumatawang Jamal -> GUILTY ending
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
json.dump(offs, open("results/Who_Ate_The_Fried_Chicken.segs.json", "w"), indent=1)
for i, o in enumerate(offs): print(i, o)
print("total", round(t, 2))
