"""Samurai Part 2 (I'm a samurai): full 9:16 tracked crop + AI upscale (--hd)."""
import json, subprocess, sys
HD = "--hd" in sys.argv  # native 202x360 na crop -> AI upscale (python/upscale.py) -> 1080x1920
SRC = "results/clips/japan_picks/05_Speed_Becomes_A_Samurai.mp4"
OUT = "raw-videos/Samurai_Part2_cut.mp4"
CW = 202  # 9:16 na bintana sa 640x360
# (start, end, x_start, x_end, speed, mode)  x = gitna ng crop (0-1). mode: n / rev / slow
SEG = [
    (85.2, 87.4, 0.53, 0.46, 1, "n"),       # 0 HOOK: I'M A SAMURAI!
    (40.0, 87.4, 0.50, 0.50, 95, "rev"),    # 1 rewind
    (0.9, 4.3, 0.42, 0.40, 1, "n"),         # 2 It's a challenge / it's your challenge
    (38.9, 40.0, 0.30, 0.30, 1, "n"),       # 3 Sensei: feel your emotions
    (46.0, 48.6, 0.62, 0.64, 1, "n"),       # 4 Speed binunot ang espada
    (56.0, 57.6, 0.42, 0.42, 1, "n"),       # 5 Sensei inabot ang labanos
    (62.8, 64.5, 0.60, 0.60, 1, "n"),       # 6 Every anime I've watched growing up
    (65.3, 67.3, 0.60, 0.60, 1, "n"),       # 7 (JP) lumaki ako sa One Piece
    (67.9, 70.5, 0.60, 0.61, 1, "n"),       # 8 (JP) Japan ang dream country ko
    (71.9, 73.6, 0.61, 0.61, 1, "n"),       # 9 (JP) ako si Speed
    (73.6, 76.3, 0.58, 0.66, 1, "n"),       # 10 ANG HIWA (~74.9)
    (74.4, 75.6, 0.60, 0.60, 0.35, "slow"), # 11 instant replay
    (76.3, 79.2, 0.66, 0.60, 1, "n"),       # 12 sigaw: SENSEI!
    (80.1, 81.3, 0.50, 0.50, 1, "n"),       # 13 arigatou gozaimasu (bow)
    (82.3, 83.7, 0.60, 0.60, 1, "n"),       # 14 let's go bro
    (85.2, 88.7, 0.53, 0.47, 1, "n"),       # 15 I'M A SAMURAI!
]
A = "aresample=48000,aformat=channel_layouts=stereo"
fc, cat, t, offs = [], "", 0.0, []
for i, (a, b, x0, x1, sp, m) in enumerate(SEG):
    d = (b - a) / sp
    lo, hi = CW / 2 / 640, 1 - CW / 2 / 640
    x0, x1 = min(max(x0, lo), hi), min(max(x1, lo), hi)
    cx = f"(({x0}+({x1}-{x0})*min(t/{d:.3f},1))*640-{CW}/2)"
    post = "" if HD else ",scale=1080:1920:flags=lanczos,unsharp=5:5:1.0"
    crop = f"crop={CW}:360:'{cx}':0{post},fps=30,format=yuv420p,setsar=1"
    if m == "rev":
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,reverse,setpts=PTS/{sp},trim=0:{d:.3f},setpts=PTS-STARTPTS,{crop}[v{i}]")
    else:
        fc.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},{crop}[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A}[a{i}]" if m == "n"
              else f"anullsrc=r=48000:cl=stereo,atrim=0:{d:.3f}[a{i}]")
    cat += f"[v{i}][a{i}]"
    offs.append({"a": a, "b": b, "speed": sp, "mode": m, "out": round(t, 3), "dur": round(d, 3)})
    t += d
fc.append(f"{cat}concat=n={len(SEG)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "8" if HD else "16", "-preset", "fast", "-c:a", "aac", "-b:a", "192k",
                OUT.replace(".mp4", "_lo.mp4") if HD else OUT], check=True)
if HD:
    subprocess.run([sys.executable, "python/upscale.py", OUT.replace(".mp4", "_lo.mp4"), OUT], check=True)
json.dump(offs, open("results/Samurai_Part2.segs.json", "w"), indent=1)
for i, o in enumerate(offs): print(i, o)
print("total", round(t, 2))
