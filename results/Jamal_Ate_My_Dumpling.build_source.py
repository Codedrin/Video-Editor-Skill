"""Jamal_Ate_My_Dumpling (DOCUMENTARY / storytime): nawala ang dumpling ni Speed sa kotse, si Jamal ang sinisi,
pero binilhan pala siya ng bago ng driver na si Henry. AI narrator (Kokoro am_michael, speed 1.1):
  h  "iShowSpeed's dumpling suddenly disappeared, and he blamed Jamal."
  n2 "During a car ride in Japan, Speed was eating dumplings."
  n3 "Then he looked at Jamal."
  n4 "But then, something nobody expected happened."
  n5 "Their driver, Henry, had bought him a brand new one."
Lo-res na composite (270x480, kasama ang split screen) -> Real-ESRGAN x4 -> 1080x1920."""
import json, subprocess, sys
SRC = "results/clips/japan_picks/09_Jamal_Ate_My_Dumpling.mp4"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/dump/nar"
OUT = "raw-videos/Jamal_Ate_My_Dumpling_cut.mp4"
LO = OUT.replace(".mp4", "_lo.mp4")
W0, H0 = 640, 360
CW, CH = 270, 480  # composite (x4 = 1080x1920)
# (a, b, nar|None, layout, params)
#   single: (x0, x1, zoom, yc)      split: ((x, yc, zoom) itaas, (x, yc, zoom) ibaba)
SEG = [
    (33.8, 38.3, "h", "single", (0.42, 0.45, 1.0, 0.5)),    # 0 HOOK: si Speed, hinahanap ang dumpling sa supot
    (14.6, 18.6, "n2", "single", (0.45, 0.45, 1.0, 0.5)),   # 1 kumakain ng dumpling sa kotse
    (3.3, 4.6, None, "single", (0.42, 0.42, 1.0, 0.5)),     # 2 "Where did my dumpling go?"
    (7.4, 8.4, None, "single", (0.42, 0.42, 1.0, 0.5)),     # 3 "Did it fall down?"
    (12.7, 14.3, None, "single", (0.45, 0.45, 1.0, 0.5)),   # 4 "Chad, did I have a dumpling?"
    (22.6, 24.1, "n3", "single", (0.55, 0.58, 1.0, 0.5)),   # 5 "Then he looked at Jamal."
    (25.4, 30.0, None, "split", ((0.40, 0.40, 1.35), (0.63, 0.47, 1.7))),  # 6 "Jamal ate my dumpling, bro. Why would you eat my piece of dumpling?"
    (31.2, 32.6, None, "split", ((0.40, 0.40, 1.35), (0.62, 0.47, 1.7))),  # 7 Jamal: "I didn't. What are you talking about?"
    (38.7, 42.0, None, "split", ((0.42, 0.40, 1.35), (0.68, 0.47, 1.7))),  # 8 "He stole my piece of dumpling." / "I don't know dumpling."
    (45.9, 48.9, "n4", "single", (0.50, 0.50, 1.0, 0.5)),   # 9 "But then, something nobody expected happened."
    (48.9, 51.5, None, "single", (0.55, 0.45, 1.0, 0.5)),   # 10 inabot ang bagong dumpling: "Oh, it's another one."
    (53.9, 56.5, None, "single", (0.45, 0.45, 1.0, 0.5)),   # 11 "Henry bought me another one. What? What is this?"
    (56.5, 59.7, "n5", "single", (0.45, 0.45, 1.0, 0.5)),   # 12 "Their driver, Henry, had bought him a brand new one."
    (64.9, 66.3, None, "single", (0.48, 0.48, 1.0, 0.5)),   # 13 "Thank you, Henry."
]
A = "aresample=48000,aformat=channel_layouts=stereo"


def crop(i, x0, x1, z, yc, d, w, h, ow, oh, tag):
    cw, ch = round(w / z / 2) * 2, round(h / z / 2) * 2
    lo, hi = cw / 2 / W0, 1 - cw / 2 / W0
    x0, x1 = min(max(x0, lo), hi), min(max(x1, lo), hi)
    cx = f"(({x0}+({x1}-{x0})*min(t/{d:.3f},1))*{W0}-{cw}/2)"
    cy = min(max(yc * H0 - ch / 2, 0), H0 - ch)
    return f"crop={cw}:{ch}:'{cx}':{cy:.0f},scale={ow}:{oh}:flags=lanczos,setsar=1"


fc, cat, t, offs, inputs = [], "", 0.0, [], ["-i", SRC]
for i, (a, b, nar, lay, prm) in enumerate(SEG):
    d = b - a
    base = f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30"
    if lay == "single":
        x0, x1, z, yc = prm
        fc.append(f"{base},{crop(i, x0, x1, z, yc, d, 202, 360, CW, CH, 's')},format=yuv420p[v{i}]")
    else:
        (xt, yt, zt), (xb, yb, zb) = prm
        fc.append(f"{base},split[p{i}][q{i}]")
        fc.append(f"[p{i}]{crop(i, xt, xt, zt, yt, d, 405, 360, CW, CH // 2, 't')}[t{i}]")
        fc.append(f"[q{i}]{crop(i, xb, xb, zb, yb, d, 405, 360, CW, CH // 2, 'b')}[u{i}]")
        fc.append(f"[t{i}][u{i}]vstack,drawbox=x=0:y={CH // 2 - 1}:w={CW}:h=2:color=white@0.9:t=fill,format=yuv420p[v{i}]")
    if nar:
        k = len(inputs) // 2
        inputs += ["-i", f"{NAR}/{nar}.wav"]
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A},volume=0.13[c{i}]")
        fc.append(f"[{k}:a]{A},adelay=120|120,apad,atrim=0:{d:.3f},volume=1.0[n{i}]")
        fc.append(f"[c{i}][n{i}]amix=inputs=2:duration=first:normalize=0[a{i}]")
    else:
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A}[a{i}]")
    cat += f"[v{i}][a{i}]"
    offs.append({"a": a, "b": b, "mode": "nar" if nar else "n", "nar": nar, "layout": lay, "out": round(t, 3), "dur": round(d, 3)})
    t += d
fc.append(f"{cat}concat=n={len(SEG)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "6", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", LO], check=True)
json.dump(offs, open("results/Jamal_Ate_My_Dumpling.segs.json", "w"), indent=1)
print("lo ok", round(t, 3))
if "--preview" in sys.argv:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", LO, "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "18",
                    "-preset", "veryfast", "-c:a", "copy", OUT], check=True)
else:
    subprocess.run([sys.executable, "python/upscale.py", LO, OUT, "--size", "1080x1920", "--blend", "0.85"], check=True)
