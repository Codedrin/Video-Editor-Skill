"""BTS_Dance_Fail: nagkamali si Speed sa BTS dance practice ("I messed up" x5), tinuruan siya, "we gotta follow you",
nakuha rin niya ("3, 2, 1… Swim!"), tapos backstage chant na "BANG BANGTAN!" kasama ang BTS.
Source: "I JOINED BTS" (4K 16:9, upload ng user). 9:16 tracked crop galing sa 4K (si Speed ang naka-pulang sapatos)."""
import json, subprocess, tempfile
from pathlib import Path

SRC = "raw-videos/streams/I_Joined_BTS_4K.webm"
PROXY = "raw-videos/streams/BTS_proxy.mp4"
OUT = "raw-videos/BTS_Dance_Fail_cut.mp4"
W, H = 3840, 2160
# (start, end, mode, zoom, x_start, x_end, y_center)   mode: n=normal, rev=rewind (mula sa proxy, walang tunog)
SEG = [
    (422.4, 424.85, "n", 1.3, 0.34, 0.44, 0.47),   # 0 HOOK: "I messed up, I messed up, I messed up"
    (403.6, 424.85, "rev", 1.0, 0.41, 0.41, 0.5),  # 1 rewind (~0.9 s)
    (403.6, 407.95, "n", 1.3, 0.40, 0.42, 0.47),   # 2 "Speed it up! 3, 2, 1"
    (417.3, 421.9, "n", 1.3, 0.43, 0.36, 0.47),    # 3 "Wait, I think I messed up. I messed up."
    (425.5, 428.3, "n", 1.3, 0.42, 0.38, 0.47),    # 4 "You gotta do it like right beside me. Or just do it like a spin."
    (432.85, 436.0, "n", 1.3, 0.37, 0.40, 0.47),   # 5 "We gotta follow you." "Follow me?" "Your Korean is our Korean."
    (438.9, 445.2, "n", 1.3, 0.38, 0.42, 0.47),    # 6 "Let's go! 3, 2, 1! … Swim!" (nakuha na)
    (483.0, 489.6, "n", 1.0, 0.58, 0.66, 0.5),     # 7 backstage: "We go like Bang Bangtan… Let's go! BANG BANGTAN!"
    (490.1, 491.8, "n", 1.0, 0.56, 0.52, 0.5),     # 8 selfie: "Say what's up" -> ending
]
VF = "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1"
A = "aresample=48000,aformat=channel_layouts=stereo"
tmp = Path(tempfile.mkdtemp())
parts, offs, t = [], [], 0.0
for i, (a, b, m, z, x0, x1, yc) in enumerate(SEG):
    p = tmp / f"p{i:02d}.mp4"
    if m == "rev":
        d = 0.9
        n = 27                                    # 27 frames @30fps
        cw = round(540 * 9 / 16 / 2) * 2
        step = int((b - a) * 29.97 / n)
        v = (f"select='not(mod(n\\,{step}))',setpts=N/30/TB,reverse,crop={cw}:540:{(960 - cw) / 2:.0f}:0,{VF}")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", PROXY,
                        "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo", "-vf", v, "-map", "0:v", "-map", "1:a",
                        "-t", str(d), "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k",
                        str(p)], check=True)
    else:
        d = b - a
        cw, ch = round(H * 9 / 16 / z / 2) * 2, round(H / z / 2) * 2
        cy = min(max(yc * H - ch / 2, 0), H - ch)
        lo, hi = cw / 2, W - cw / 2
        c0 = min(max(x0 * W, lo), hi) - cw / 2
        c1 = min(max(x1 * W, lo), hi) - cw / 2
        xs = f"{c0:.0f}+({c1 - c0:.0f})*min(t/{d:.3f}\\,1)"
        v = f"crop={cw}:{ch}:'{xs}':{cy:.0f},{VF}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", f"{d:.3f}", "-i", SRC, "-vf", v,
                        "-af", A, "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k",
                        str(p)], check=True)
    parts.append(p)
    offs.append({"a": a, "b": b, "mode": m, "out": round(t, 3), "dur": round(d, 3)})
    t += d
    print(i, offs[-1], flush=True)
lst = tmp / "list.txt"
lst.write_text("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", OUT], check=True)
json.dump(offs, open("results/BTS_Dance_Fail.segs.json", "w"), indent=1)
print("total", round(t, 2))
