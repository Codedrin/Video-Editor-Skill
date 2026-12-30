"""Japan_Top5_Doc: DOCUMENTARY compilation na "TOP 5 CRAZIEST MOMENTS" (countdown #5 -> #1, ~70 s).
May AI narrator (Kokoro am_michael, python/tts.py) na nagpapaliwanag ng bawat moment, sinisingitan ng totoong audio.
Narration (speed 1.1; hook 1.12):
  h  "The five craziest moments of iShowSpeed in Japan. And number one is insane."
  r5 "Number five. Speed rode a decorated horse, in a festival parade."
  r4 "Number four. Then Jamal climbed on a horse too, and started singing."
  r3 "Number three. While meeting fans, Speed suddenly dropped down, and started breakdancing."
  r2 "Number two. A real samurai master showed them how to cut, with a safety sword."
  r1 "And number one. It was Speed's turn to become a samurai."
Hook = pahiwatig ng #1 (tumalon si Speed para humiwa, putol bago ang resulta).
Lo-res na composite (270x480) -> Real-ESRGAN x4 -> 1080x1920. Gumagawa rin ng words_cut.json (mula sa transcript ng bawat clip)."""
import json, subprocess, sys
from pathlib import Path
P = "results/clips/japan_picks/"
C = {"01": "01_Fan_Breakdance_Surprise", "04": "04_Sensei_Cuts_With_Safety_Sword", "05": "05_Speed_Becomes_A_Samurai",
     "11": "11_Speed_Rides_Festival_Horse", "12": "12_Jamal_Old_Town_Road_Horse"}
OUT = "raw-videos/Japan_Top5_Doc_cut.mp4"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/comp/nar"
LO = OUT.replace(".mp4", "_lo.mp4")
WORDS = sys.argv[sys.argv.index("--words") + 1] if "--words" in sys.argv else "/tmp/claude-0/s/821681030344/scratchpad/comp/words_doc.json"
# (rank, clip, a, b, x0, x1, yc, narration|None)
SEG = [
    ("H", "05", 69.7, 74.97, 0.52, 0.56, 0.5, "h"),     # 0 HOOK: hawak ni Sensei ang labanos, tatalon si Speed (putol bago tumama)
    ("5", "11", 30.0, 34.6, 0.50, 0.50, 0.45, "r5"),    # 1 #5 parada ng festival horse
    ("5", "11", 45.8, 49.3, 0.50, 0.50, 0.45, None),    # 2 "iShowSpeed, riding a horse in Japan."
    ("4", "12", 0.0, 4.1, 0.56, 0.56, 0.45, "r4"),      # 3 #4 si Jamal sa kabayo
    ("4", "12", 4.1, 8.9, 0.58, 0.58, 0.45, None),      # 4 "I'm gonna take my horse to the old town road"
    ("4", "12", 79.0, 83.6, 0.55, 0.55, 0.45, None),    # 5 "Poor horse. Why are you doing this to this horse, bro?"
    ("3", "01", 12.4, 17.8, 0.62, 0.65, 0.5, "r3"),     # 6 #3 kasama ang mga fan
    ("3", "01", 17.8, 23.6, 0.66, 0.58, 0.5, None),     # 7 breakdance
    ("2", "04", 118.6, 124.0, 0.45, 0.45, 0.5, "r2"),   # 8 #2 naghahanda si Sensei
    ("2", "04", 86.2, 88.6, 0.60, 0.60, 0.5, None),     # 9 "Sensei, shouldn't we be cutting a rock?"
    ("2", "04", 128.6, 131.6, 0.42, 0.42, 0.5, None),   # 10 hiwa (130.1)
    ("2", "04", 139.6, 143.6, 0.42, 0.42, 0.5, None),   # 11 "What the hell? Sensei!"
    ("1", "05", 66.0, 69.7, 0.52, 0.55, 0.5, "r1"),     # 12 #1 si Speed na
    ("1", "05", 72.0, 76.4, 0.52, 0.55, 0.5, None),     # 13 hiwa ni Speed (74.97)
    ("1", "05", 81.8, 89.6, 0.55, 0.52, 0.5, None),     # 14 "Let's go bro! I'm a samurai! Let's go!"
]
CW, CH = 270, 480
A = "aresample=48000,aformat=channel_layouts=stereo"
clips = sorted({s[1] for s in SEG})
inputs = sum((["-i", P + C[c] + ".mp4"] for c in clips), [])
fc, cat, t, offs, words = [], "", 0.0, [], []
for i, (r, c, a, b, x0, x1, yc, nar) in enumerate(SEG):
    k, d = clips.index(c), b - a
    cw, ch = 202, 360
    lo_, hi_ = cw / 2 / 640, 1 - cw / 2 / 640
    x0, x1 = min(max(x0, lo_), hi_), min(max(x1, lo_), hi_)
    cx = f"(({x0}+({x1}-{x0})*min(t/{d:.3f},1))*640-{cw}/2)"
    fc.append(f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,crop={cw}:{ch}:'{cx}':0,scale={CW}:{CH}:flags=lanczos,setsar=1,format=yuv420p[v{i}]")
    if nar:
        n = len(inputs) // 2
        inputs += ["-i", f"{NAR}/{nar}.wav"]
        fc.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A},volume=0.13[c{i}]")
        fc.append(f"[{n}:a]{A},adelay=120|120,apad,atrim=0:{d:.3f}[n{i}]")
        fc.append(f"[c{i}][n{i}]amix=inputs=2:duration=first:normalize=0[a{i}]")
    else:
        fc.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,{A}[a{i}]")
    cat += f"[v{i}][a{i}]"
    offs.append({"rank": r, "clip": c, "a": a, "b": b, "mode": "nar" if nar else "n", "nar": nar, "out": round(t, 3), "dur": round(d, 3)})
    if not nar:  # totoong audio lang ang may quote caption
        w = json.load(open(P + C[c] + ".words.json"))
        w = w.get("words", w) if isinstance(w, dict) else w
        for x in w:
            if a <= x["start"] and x["end"] <= b + 0.05:
                words.append({"text": (x.get("word") or x.get("text", "")).strip(),
                              "start": round(t + x["start"] - a, 3), "end": round(t + min(x["end"], b) - a, 3), "seg": i})
    t += d
# ayusin ang maling transcript
FIX = {"ISO": "iShow", "Harigatou": "Arigatou", "my": "my"}
DROP = {"Bokuwa's", "vita", "desu."}
words = [dict(w, text=FIX.get(w["text"], w["text"])) for w in words if w["text"] not in DROP]
fc.append(f"{cat}concat=n={len(SEG)}:v=1:a=1[v][a]")
json.dump(offs, open("results/Japan_Top5_Doc.segs.json", "w"), indent=1)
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
