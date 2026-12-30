"""Japan_Top5: compilation na "TOP 5 CRAZIEST MOMENTS: SPEED IN JAPAN" (countdown #5 -> #1, ~57 s).
Hook = pahiwatig ng #1 (tumalon si Speed para humiwa, putol bago ang resulta).
Lo-res na composite (270x480) -> Real-ESRGAN x4 -> 1080x1920. Gumagawa rin ng words_cut.json (mula sa transcript ng bawat clip)."""
import json, subprocess, sys
from pathlib import Path
P = "results/clips/japan_picks/"
C = {"01": "01_Fan_Breakdance_Surprise", "04": "04_Sensei_Cuts_With_Safety_Sword", "05": "05_Speed_Becomes_A_Samurai",
     "11": "11_Speed_Rides_Festival_Horse", "12": "12_Jamal_Old_Town_Road_Horse"}
OUT = "raw-videos/Japan_Top5_cut.mp4"
LO = OUT.replace(".mp4", "_lo.mp4")
WORDS = sys.argv[sys.argv.index("--words") + 1] if "--words" in sys.argv else "/tmp/claude-0/s/821681030344/scratchpad/comp/words_cut.json"
# (rank, clip, a, b, x0, x1, yc)
SEG = [
    ("H", "05", 73.6, 74.97, 0.58, 0.58, 0.5),    # 0 HOOK: tumalon si Speed para humiwa (putol bago tumama)
    ("5", "11", 15.6, 19.0, 0.50, 0.50, 0.45),   # 1 #5 festival horse: "Let's go let's go"
    ("5", "11", 43.8, 49.3, 0.50, 0.50, 0.45),   # 2 "Look at me. iShowSpeed, riding a horse in Japan."
    ("4", "12", 4.0, 9.8, 0.58, 0.58, 0.45),     # 3 #4 Jamal: "I'm gonna take my horse to the old town road"
    ("4", "12", 53.0, 55.6, 0.52, 0.52, 0.45),   # 4 "Oh my God. This is not good, guys."
    ("4", "12", 79.0, 83.6, 0.55, 0.55, 0.45),   # 5 "Poor horse. Why are you doing this to this horse, bro?"
    ("3", "01", 17.8, 23.6, 0.66, 0.58, 0.5),    # 6 #3 biglang nag-breakdance si Speed
    ("2", "04", 86.2, 88.6, 0.60, 0.60, 0.5),    # 7 #2 "Sensei, shouldn't we be cutting a rock?"
    ("2", "04", 128.6, 131.6, 0.42, 0.42, 0.5),  # 8 hiniwa ni Sensei gamit ang safety sword (130.1)
    ("2", "04", 139.6, 146.0, 0.42, 0.42, 0.5),  # 9 "What the hell? Sensei! That was amazing."
    ("1", "05", 72.0, 76.4, 0.52, 0.55, 0.5),    # 10 #1 si Speed ang humiwa (74.97)
    ("1", "05", 79.4, 89.6, 0.55, 0.52, 0.5),    # 11 "Let's go bro! I'm a samurai! Let's go!"
]
CW, CH = 270, 480
A = "aresample=48000,aformat=channel_layouts=stereo"
clips = sorted({s[1] for s in SEG})
inputs = sum((["-i", P + C[c] + ".mp4"] for c in clips), [])
fc, cat, t, offs, words = [], "", 0.0, [], []
for i, (r, c, a, b, x0, x1, yc) in enumerate(SEG):
    k, d = clips.index(c), b - a
    cw, ch = 202, 360
    lo_, hi_ = cw / 2 / 640, 1 - cw / 2 / 640
    x0, x1 = min(max(x0, lo_), hi_), min(max(x1, lo_), hi_)
    cx = f"(({x0}+({x1}-{x0})*min(t/{d:.3f},1))*640-{cw}/2)"
    fc.append(f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,crop={cw}:{ch}:'{cx}':0,scale={CW}:{CH}:flags=lanczos,setsar=1,format=yuv420p[v{i}]")
    fc.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A}[a{i}]")
    cat += f"[v{i}][a{i}]"
    offs.append({"rank": r, "clip": c, "a": a, "b": b, "mode": "n", "out": round(t, 3), "dur": round(d, 3)})
    if r != "H":  # walang caption sa hook (hint lang)
        w = json.load(open(P + C[c] + ".words.json"))
        w = w.get("words", w) if isinstance(w, dict) else w
        for x in w:
            if a <= x["start"] and x["end"] <= b + 0.05:
                words.append({"text": (x.get("word") or x.get("text", "")).strip(),
                              "start": round(t + x["start"] - a, 3), "end": round(t + min(x["end"], b) - a, 3)})
    t += d
# ayusin ang maling transcript
FIX = {"ISO": "iShow", "Harigatou": "Arigatou", "my": "my"}
DROP = {"Bokuwa's", "vita", "desu."}
words = [dict(w, text=FIX.get(w["text"], w["text"])) for w in words if w["text"] not in DROP]
fc.append(f"{cat}concat=n={len(SEG)}:v=1:a=1[v][a]")
json.dump(offs, open("results/Japan_Top5.segs.json", "w"), indent=1)
Path(WORDS).parent.mkdir(parents=True, exist_ok=True)
json.dump(words, open(WORDS, "w"))
print("total", round(t, 3), "words", len(words))
if "--plan-only" in sys.argv:
    sys.exit()
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "6", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", LO], check=True)
if "--preview" in sys.argv:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", LO, "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "18",
                    "-preset", "veryfast", "-c:a", "copy", OUT], check=True)
else:
    subprocess.run([sys.executable, "python/upscale.py", LO, OUT, "--size", "1080x1920", "--blend", "0.85"], check=True)
