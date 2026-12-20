"""Samurai_Safety_Sword v2: full 9:16 na crop na sumusunod sa tao bawat cut (walang blur)."""
import json, subprocess, sys
HD = "--hd" in sys.argv  # native 202x360 na crop -> AI upscale (python/upscale.py) -> 1080x1920
SRC = "results/clips/japan_picks/04_Sensei_Cuts_With_Safety_Sword.mp4"
OUT = "raw-videos/Samurai_Safety_Sword_v2_cut.mp4"
CW = 202  # 9:16 na bintana sa 640x360
# (start, end, x_start, x_end, speed, mode)  x = gitna ng crop (0-1). mode: n / rev / slow
SEG = [
    (138.0, 139.9, 0.33, 0.34, 1, "n"),      # 0 HOOK: Speed hawak ang hiwang labanos
    (100.0, 139.9, 0.45, 0.45, 80, "rev"),   # 1 rewind
    (2.9, 5.7, 0.21, 0.21, 1, "n"),          # 2 Sensei: I want to show you how to cut
    (20.4, 22.3, 0.72, 0.68, 1, "n"),        # 3 daikon (may hawak na labanos)
    (25.4, 28.0, 0.55, 0.45, 1, "n"),        # 4 It's a safety sword
    (48.1, 52.6, 0.53, 0.52, 1, "n"),        # 5 Sensei: use your soul
    (56.5, 58.9, 0.68, 0.62, 1, "n"),        # 6 Sensei: you cannot give up
    (65.9, 67.4, 0.36, 0.42, 1, "n"),        # 7 Speed: I got you sensei
    (86.5, 88.7, 0.84, 0.60, 1, "n"),        # 8 Speed: shouldn't we be cutting a rock
    (92.1, 93.8, 0.46, 0.46, 1, "n"),        # 9 Sensei: Ishi! a rock?
    (96.0, 97.4, 0.38, 0.38, 1, "n"),        # 10 This is a rock
    (120.2, 121.2, 0.48, 0.48, 1, "n"),      # 11 Hold it
    (128.6, 131.5, 0.47, 0.47, 1, "n"),      # 12 ANG HIWA
    (129.7, 131.0, 0.49, 0.49, 0.35, "slow"),  # 13 instant replay
    (135.5, 142.1, 0.36, 0.32, 1, "n"),      # 14 Speed papunta sa camera + WHAT THE HELL
    (142.1, 143.0, 0.82, 0.82, 1, "n"),      # 15 SENSEI! (cut kay Sensei)
    (145.3, 146.4, 0.32, 0.32, 1, "n"),      # 16 That was amazing
    (148.8, 149.8, 0.36, 0.36, 1, "n"),      # 17 Sugoi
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
json.dump(offs, open("results/Samurai_Safety_Sword.segs.json", "w"), indent=1)
for i, o in enumerate(offs): print(i, o)
print("total", round(t, 2))
