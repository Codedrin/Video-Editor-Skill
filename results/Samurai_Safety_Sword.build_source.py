import json, subprocess
SRC = "results/clips/japan_picks/04_Sensei_Cuts_With_Safety_Sword.mp4"
OUT = "raw-videos/Samurai_Safety_Sword_cut.mp4"
# (start, end, speed, mode)  mode: n=normal, rev=reverse para sa rewind, slow=slow-mo walang audio
SEG = [(138.0, 139.9, 1, "n"), (100.0, 139.9, 80, "rev"),
       (2.9, 5.7, 1, "n"), (20.4, 22.3, 1, "n"), (25.4, 29.5, 1, "n"), (45.3, 52.6, 1, "n"),
       (56.5, 58.9, 1, "n"), (65.9, 67.4, 1, "n"), (86.2, 88.7, 1, "n"), (92.1, 93.8, 1, "n"),
       (96.0, 97.4, 1, "n"), (120.0, 123.2, 1, "n"), (128.6, 131.5, 1, "n"),
       (129.7, 131.0, 0.35, "slow"), (133.9, 143.0, 1, "n"), (145.3, 146.4, 1, "n"), (148.8, 149.8, 1, "n")]
V = "scale=640:360,fps=30,format=yuv420p,setsar=1"
A = "aresample=48000,aformat=channel_layouts=stereo"
fc, cat, t, offs = [], "", 0.0, []
for i, (a, b, sp, m) in enumerate(SEG):
    d = (b - a) / sp
    if m == "rev":
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,reverse,setpts=PTS/{sp},{V},trim=0:{d:.3f},setpts=PTS-STARTPTS[v{i}]")
    else:
        fc.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},{V}[v{i}]")
    if m == "n":
        fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A}[a{i}]")
    else:
        fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d:.3f}[a{i}]")
    cat += f"[v{i}][a{i}]"
    offs.append((a, b, sp, m, round(t, 3)))
    t += d
fc.append(f"{cat}concat=n={len(SEG)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", OUT], check=True)
w = json.load(open("results/clips/japan_picks/04_Sensei_Cuts_With_Safety_Sword.words.json"))
out = []
for a, b, sp, m, o in offs:
    if m != "n" or o < 2.4:  # walang salita sa hook/rewind/slow-mo
        continue
    for x in w:
        if a <= x["start"] < b:
            out.append({"text": x["text"], "start": round(x["start"] - a + o, 3), "end": round(min(x["end"], b) - a + o, 3)})
json.dump(out, open("/tmp/claude-0/s/821681030344/scratchpad/v04/words_cut.json", "w"), indent=0)
for a, b, sp, m, o in offs: print(f"src {a:6.1f}-{b:6.1f} -> {o:6.2f}  {m}")
print("total", round(t, 2))
for i, x in enumerate(out): print(i, x["text"], x["start"], x["end"])
