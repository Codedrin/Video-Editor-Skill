"""Speed_Anime_School_Bully (COMMENTARY na may 3D mascot na si DAI, boses: Kokoro am_puck, speed 1.1).
Pumasok si Speed sa isang "anime high school", may nakitang binu-bully, ipinagtanggol at pinalakas ang loob ng estudyante.
  h  "iShowSpeed walked into an anime high school in Japan, and saw something he couldn't ignore."
  n2 "Speed was exploring a real Japanese high school."
  n3 "Then, at the end of the hallway, he saw this."
  n4 "Speed helped him up."
  n5 "But the student said no."
Lo-res na composite (270x480, kasama ang split screen) -> Real-ESRGAN x4 -> 1080x1920."""
import json, subprocess, sys
SRC = "results/clips/japan_picks/18_Anime_High_School_Bullies.mp4"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/bully/nar"
OUT = "raw-videos/Speed_Anime_School_Bully_cut.mp4"
LO = OUT.replace(".mp4", "_lo.mp4")
W0, H0 = 640, 360
CW, CH = 270, 480  # composite (x4 = 1080x1920)
# (a, b, nar|None, layout, params)
#   single: (x0, x1, zoom, yc)      split: ((x, yc, zoom) itaas, (x, yc, zoom) ibaba)
SEG = [
    (44.4, 49.8, "h", "split", ((0.30, 0.42, 1.0), (0.74, 0.45, 1.2))),    # 0 HOOK (flash-forward): tinuturo ni Speed ang bully
    (8.6, 11.6, "n2", "single", (0.66, 0.70, 1.0, 0.5)),    # 1 naglalakad sa hallway
    (2.2, 4.95, None, "single", (0.50, 0.50, 1.0, 0.5)),    # 2 "I'm at a anime high school."
    (35.0, 37.2, "n3", "single", (0.72, 0.72, 1.0, 0.5)),   # 3 dulo ng hallway
    (39.6, 46.0, None, "single", (0.45, 0.32, 1.0, 0.5)),   # 4 itinulak ng mga bully ang estudyante
    (46.0, 53.2, None, "split", ((0.30, 0.42, 1.0), (0.62, 0.45, 1.2))),   # 5 "Oh my god. Don't you do that! Why you bullying him, bro? Hey, get up."
    (53.2, 55.4, "n4", "single", (0.50, 0.50, 1.0, 0.5)),   # 6 tinulungang tumayo
    (55.5, 59.3, None, "split", ((0.45, 0.40, 1.4), (0.62, 0.42, 1.4))),  # 7 "Don't let these people bully you. You're the man."
    (62.4, 66.6, None, "split", ((0.35, 0.40, 1.4), (0.70, 0.42, 1.4))),  # 8 "Be strong. Show them your power."
    (66.7, 68.9, "n5", "split", ((0.42, 0.40, 1.4), (0.65, 0.42, 1.4))),  # 9 "But the student said no."
    (69.3, 73.4, None, "split", ((0.45, 0.40, 1.4), (0.62, 0.42, 1.4))),  # 10 "No, no." / "What do you mean, no?"
    (80.6, 86.4, None, "split", ((0.45, 0.40, 1.4), (0.60, 0.42, 1.4))),  # 11 "You're a strong guy. Come on, bro."
    (86.8, 90.6, None, "single", (0.45, 0.62, 1.0, 0.5)),   # 12 "I better not see y'all people bullying no more."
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
json.dump(offs, open("results/Speed_Anime_School_Bully.segs.json", "w"), indent=1)
print("lo ok", round(t, 3))
if "--preview" in sys.argv:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", LO, "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "18",
                    "-preset", "veryfast", "-c:a", "copy", OUT], check=True)
else:
    subprocess.run([sys.executable, "python/upscale.py", LO, OUT, "--size", "1080x1920", "--blend", "0.85"], check=True)
