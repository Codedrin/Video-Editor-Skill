"""BTS_Gift_For_Gift: binigyan ng BTS si Speed ng asul na kahon, at gumanti siya ng isang dakot na gift bag
("gift for gift!"). Kasama: "I saw you doing the Super Idol challenge again", "y'all like the fit?".
Source: "I JOINED BTS" (4K 16:9, upload ng user). 9:16 tracked crop galing sa 4K."""
import json, subprocess, tempfile
from pathlib import Path

SRC = "raw-videos/streams/I_Joined_BTS_4K.webm"
PROXY = "raw-videos/streams/BTS_proxy.mp4"
OUT = "raw-videos/BTS_Gift_For_Gift_cut.mp4"
W, H = 3840, 2160
# (start, end, mode, zoom, x_start, x_end, y_center)   mode: n=normal, rev=rewind (mula sa proxy, walang tunog)
SEG = [
    (300.65, 304.3, "n", 1.0, 0.44, 0.52, 0.5),    # 0 HOOK: iniabot ang mga bag: "gift for gift… I'm rich!"
    (271.0, 304.3, "rev", 1.0, 0.5, 0.5, 0.5),     # 1 rewind (~0.9 s)
    (270.9, 273.0, "n", 1.0, 0.48, 0.50, 0.5),     # 2 "Speed!" (asul na kahon)
    (273.0, 276.0, "n", 1.0, 0.55, 0.50, 0.5),     # 3 "What's up?" "Thanks for coming!"
    (278.3, 281.65, "n", 1.0, 0.42, 0.27, 0.5),    # 4 "I saw you doing the challenge of Super Idol again"
    (289.6, 291.7, "n", 1.0, 0.33, 0.33, 0.5),     # 5 "Y'all like the fit, y'all like the fit though"
    (292.9, 294.5, "n", 1.0, 0.50, 0.50, 0.5),     # 6 "We in the same vibe, we in the same mood"
    (298.9, 300.65, "n", 1.0, 0.55, 0.60, 0.5),    # 7 "I want to give y'all a gift too"
    (300.65, 304.3, "n", 1.0, 0.44, 0.52, 0.5),    # 8 "Gift for gift, gift for gift… I'm rich!"
    (304.35, 306.7, "n", 1.0, 0.55, 0.55, 0.5),    # 9 "Thanks for coming like for real." "Of course bro."
    (312.3, 313.0, "n", 1.0, 0.33, 0.33, 0.5),     # 10 nakangiti si Speed, asul na kahon, BTS sa likod -> photo ending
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
json.dump(offs, open("results/BTS_Gift_For_Gift.segs.json", "w"), indent=1)
print("total", round(t, 2))
