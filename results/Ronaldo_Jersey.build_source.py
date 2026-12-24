"""Ronaldo_Jersey (clip #16): ginawan si Speed ng sashiko na Ronaldo jersey ng mga Japanese artisan. Wholesome.
Music: "Blue" ni yung kai (upload ng user). Tracked 9:16 + AI upscale (--hd)."""
import json, subprocess, sys
HD = "--hd" in sys.argv
AUDIO_ONLY = "--audio-only" in sys.argv
SRC = "results/clips/japan_picks/16_Custom_Sashiko_Ronaldo_Jersey.mp4"
OUT = "raw-videos/Ronaldo_Jersey_cut.mp4"
CW = 202
# (start, end, x_start, x_end, speed, mode, zoom, y_center)  mode: n=normal, rev=rewind, m=walang tunog
SEG = [
    (34.3, 36.7, 0.50, 0.52, 1, "n", 1.0, 0.5),      # 0 HOOK: "yo this is insane" + RONALDO 7 sa likod
    (0.9, 36.7, 0.55, 0.55, 40, "rev", 1.0, 0.5),    # 1 rewind (~0.9 s)
    (0.9, 2.4, 0.58, 0.60, 1, "m", 1.0, 0.5),        # 2 inabot ng nanay ang jersey
    (2.4, 4.6, 0.55, 0.58, 1, "n", 1.0, 0.5),        # 3 "oh this..." tinaas ang jersey
    (13.0, 14.3, 0.58, 0.58, 1, "n", 1.0, 0.5),      # 4 "is crazy bro"
    (14.3, 16.3, 0.45, 0.52, 1, "n", 1.1, 0.5),      # 5 close-up: AIG sa harap + sashiko na tahi
    (16.8, 18.1, 0.28, 0.32, 1, "n", 1.0, 0.5),      # 6 "wait this is hard" (ang jersey na hawak niya)
    (21.0, 25.2, 0.40, 0.45, 1, "n", 1.1, 0.6),      # 7 detalye sa mesa: "this is like sick, y'all should become like artists"
    (30.8, 33.7, 0.70, 0.62, 1, "n", 1.0, 0.45),     # 8 "bro this might be one of my top favorite..."
    (71.0, 73.2, 0.58, 0.56, 1, "n", 1.0, 0.45),     # 9 tawanan kasama ang mga nanay
    (78.4, 83.7, 0.62, 0.64, 1, "n", 1.0, 0.45),     # 10 "I'm probably the only one in the world that has a Ronaldo shirt that looks like this"
    (83.7, 85.6, 0.56, 0.56, 1, "n", 1.0, 0.5),      # 11 group, nakangiti lahat -> photo ending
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
json.dump(offs, open("results/Ronaldo_Jersey.segs.json", "w"), indent=1)
for i, o in enumerate(offs): print(i, o)
print("total", round(t, 2))
