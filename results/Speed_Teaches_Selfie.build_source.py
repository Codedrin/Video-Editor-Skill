"""Speed_Teaches_Selfie (DOCUMENTARY / storytime style): hindi marunong mag-selfie ang batang Japanese fan, kaya tinuruan
siya ni Speed mula sa kotse; may regalo pa ang mga fan sa dulo. May AI narrator (Kokoro, am_michael) sa pagitan ng totoong audio.
Narration (python/tts.py, am_michael, speed 1.1):
  n1 "iShowSpeed met a little fan in Japan, who didn't know how to take a selfie."
  n2 "During his stream, fans ran up to Speed's car."
  n3 "But instead of driving away, Speed did something nobody expected."
  n5 "Then the fans had a surprise for him."
Lo-res na composite (270x480, kasama ang split screen) -> Real-ESRGAN x4 -> 1080x1920."""
import json, subprocess, sys
SRC = "results/clips/japan_picks/07_Speed_Teaches_Fan_Selfie.mp4"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/doc/nar"
OUT = "raw-videos/Speed_Teaches_Selfie_cut.mp4"
LO = OUT.replace(".mp4", "_lo.mp4")
W0, H0 = 640, 360
CW, CH = 270, 480  # composite (x4 = 1080x1920)
# (a, b, nar|None, layout, params)
#   single: (x0, x1, zoom, yc)      split: ((x, yc, zoom) itaas, (x, yc, zoom) ibaba)
SEG = [
    (26.0, 30.7, "n1", "single", (0.45, 0.47, 1.0, 0.5)),   # 0 HOOK: selfie nila (pahiwatig ng payoff) + narration
    (0.0, 2.9, "n2", "single", (0.33, 0.36, 1.0, 0.5)),     # 1 fan sa bintana ng kotse
    (2.9, 5.7, None, "split", ((0.30, 0.48, 1.45), (0.60, 0.52, 1.45))),  # 2 "Are you my fan too, bro?"
    (11.9, 14.9, None, "single", (0.30, 0.32, 1.0, 0.5)),   # 3 "He don't know how to take a picture, bro."
    (5.7, 9.8, "n3", "single", (0.60, 0.54, 1.0, 0.5)),     # 4 "...Speed did something nobody expected."
    (15.7, 18.9, None, "split", ((0.38, 0.58, 1.35), (0.62, 0.50, 1.35))),  # 5 "Look, look. This is how you take a selfie, G."
    (20.4, 23.0, None, "single", (0.42, 0.43, 1.0, 0.5)),   # 6 "You gotta point it up, bro."
    (23.9, 26.0, None, "single", (0.40, 0.42, 1.0, 0.5)),   # 7 "Press the white one."
    (29.2, 30.8, None, "single", (0.47, 0.47, 1.0, 0.5)),   # 8 "That's how you take a selfie, bro."
    (30.8, 33.2, "n5", "single", (0.30, 0.24, 1.0, 0.5)),   # 9 "Then the fans had a surprise for him."
    (33.2, 36.4, None, "single", (0.48, 0.62, 1.0, 0.5)),   # 10 regalo: "Oh, you give me one piece! Yes."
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
json.dump(offs, open("results/Speed_Teaches_Selfie.segs.json", "w"), indent=1)
print("lo ok", round(t, 3))
if "--preview" in sys.argv:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", LO, "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "18",
                    "-preset", "veryfast", "-c:a", "copy", OUT], check=True)
else:
    subprocess.run([sys.executable, "python/upscale.py", LO, OUT, "--size", "1080x1920", "--blend", "0.85"], check=True)
