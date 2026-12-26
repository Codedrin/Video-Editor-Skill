"""Speed_Joins_BTS: lumipad si Speed sa Singapore, nag-rehearse, nakilala ang BTS, at siya ang nagbukas ng concert
(backflip sa harap ng punong stadium, tapos tumakbo na may pulang flare). "I just performed with BTS!"
Source: "I JOINED BTS" (4K 16:9, upload ng user sa Drive). 9:16 tracked crop kada segment (1215x2160 mula sa 4K,
kaya walang upscale). Isa-isang kinukuha ang mga segment (mabigat ang 4K VP9), tapos pinagdudugtong."""
import json, subprocess, tempfile
from pathlib import Path

SRC = "raw-videos/streams/I_Joined_BTS_4K.webm"
PROXY = "raw-videos/streams/BTS_proxy.mp4"
OUT = "raw-videos/Speed_Joins_BTS_cut.mp4"
W, H = 3840, 2160
# (start, end, mode, zoom, x_start, x_end)   mode: n=normal, rev=rewind (mula sa proxy, walang tunog)
SEG = [
    (521.9, 523.8, "n", 1.0, 0.48, 0.48),    # 0 HOOK: backflip sa harap ng punong stadium
    (531.5, 534.5, "n", 1.0, 0.43, 0.62),    # 1 HOOK: sinindihan ang pulang flare, takbo
    (6.0, 534.5, "rev", 1.0, 0.5, 0.5),      # 2 rewind (~0.9 s)
    (5.95, 8.4, "n", 1.0, 0.60, 0.55),       # 3 "I just landed in Singapore and we're about to meet BTS"
    (102.2, 104.15, "n", 1.0, 0.43, 0.43),   # 4 rehearsal: "take off the mask, do a backflip"
    (123.4, 126.65, "n", 1.0, 0.47, 0.47),   # 5 "You're literally lighting up the concert."
    (251.55, 254.1, "n", 1.0, 0.41, 0.43),   # 6 fitting: "I'm becoming a K-pop star. This is amazing."
    (261.2, 264.85, "n", 1.0, 0.55, 0.42),   # 7 yakap sa BTS: "Yo, give me a hug"
    (266.95, 269.0, "n", 1.0, 0.55, 0.5),    # 8 "We're going on stage together today"
    (359.8, 362.2, "n", 1.0, 0.44, 0.44),    # 9 dance practice kasama ang BTS: "Let's go!"
    (520.6, 523.8, "n", 1.0, 0.49, 0.47),    # 10 CONCERT: lakad palabas, backflip
    (531.4, 537.2, "n", 1.0, 0.43, 0.78),    # 11 pulang flare, takbo sa harap ng crowd
    (703.3, 706.0, "n", 1.0, 0.57, 0.55),    # 12 "I just performed with BTS!" -> ending
]
VF = "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1"
A = "aresample=48000,aformat=channel_layouts=stereo"
tmp = Path(tempfile.mkdtemp())
parts, offs, t = [], [], 0.0
for i, (a, b, m, z, x0, x1) in enumerate(SEG):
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
        cy = (H - ch) / 2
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
json.dump(offs, open("results/Speed_Joins_BTS.segs.json", "w"), indent=1)
print("total", round(t, 2))
