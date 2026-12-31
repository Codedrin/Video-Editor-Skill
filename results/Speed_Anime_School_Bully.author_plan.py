"""Speed_Anime_School_Bully: COMMENTARY na si KAI (2D anime-style mascot ng dailyidols, renderer/src/components/AnimeNarrator.tsx)
ang nagkukuwento sa kaliwang ibaba, boses: Kokoro am_puck. Pumasok si Speed sa "anime high school", may nakitang binu-bully,
ipinagtanggol at pinalakas ang loob ng estudyante, pero "No, no" ang sagot. Dilaw = Speed, cyan = estudyante.
Mahinang music: "Close Eyes" (16). Loop ending."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

NAME = "Speed_Anime_School_Bully"
wp = ROOT / f"renderer/public/work/{NAME}/edit.json"
p = json.loads(wp.read_text())
SEGS = json.loads(Path(__file__).with_name(f"{NAME}.segs.json").read_text())
p["watermarkY"] = 0.9
NY, QY, QT, QB = 0.55, 0.47, 0.37, 0.56   # narrator pill, quote (single), quote split itaas (Speed), split ibaba (estudyante)
YEL, RED = "#FFD400", "#FF3B30"


def T(i, src):
    s = SEGS[i]
    return round(s["out"] + (src - s["a"]), 3)


def END(i):
    return round(SEGS[i]["out"] + SEGS[i]["dur"], 3)


def W(text, s, e, color="white"):
    return {"text": text, "start": round(s, 3), "end": round(e, 3), "color": color}


def nar(text, s, e, colors=None):
    """narrator pill: buong parirala, may kulay ang keyword."""
    ws = text.split()
    step = (e - s) / len(ws)
    return {"start": round(s, 3), "end": round(e, 3), "y": NY, "style": "narrator",
            "lines": [[W(w, s + k * step, e, (colors or {}).get(w, "white")) for k, w in enumerate(ws)][j:j + 4]
                      for j in range(0, len(ws), 4)] if len(ws) > 5 else [[W(w, s + k * step, e, (colors or {}).get(w, "white")) for k, w in enumerate(ws)]]}


def quote(text, times, end, y=QY, colors=None, size=None):
    """quote: mga salita na lumalabas sa oras ng pagkakasabi (times = simula ng bawat salita, cut-time)."""
    parts = [x.strip() for x in text.split("/")]
    lines, k = [], 0
    for part in parts:
        ws = part.split()
        lines.append([W(w, times[min(k + i, len(times) - 1)], end, (colors or {}).get(w, YEL)) for i, w in enumerate(ws)])
        k += len(ws)
    c = {"start": round(times[0], 3), "end": round(end, 3), "y": y, "style": "quote", "lines": lines}
    if size:
        c["size"] = size
    return c


def ts(i, *src):
    return [T(i, x) for x in src]


from editor.stickman import envelope  # noqa: E402

STU = "#7FDBFF"   # kulay ng mga sinabi ng estudyante
NARD = "/tmp/claude-0/s/821681030344/scratchpad/bully/nar"
c_stu = lambda txt: {w: STU for w in txt.replace("/", " ").split()}
caps = [
    # ---------- HOOK (flash-forward)
    {"start": 0.0, "end": END(0) - 0.05, "y": 0.11, "style": "normal", "size": 1.0, "emoji": "😤", "emojiAt": 0.3,
     "lines": [[W("SPEED", 0, END(0)), W("VS", 0, END(0), YEL)], [W("ANIME", 0, END(0)), W("BULLIES", 0, END(0), RED)]]},
    nar("iShowSpeed walked into an anime high school in Japan,", 0.1, 3.05, {"anime": YEL, "high": YEL, "school": YEL}),
    nar("and saw something he couldn't ignore.", 3.05, END(0) - 0.02, {"couldn't": YEL, "ignore.": YEL}),
    nar("Speed was exploring a real Japanese high school.", SEGS[1]["out"] + 0.05, END(1) - 0.02, {"Japanese": YEL}),
    quote("I'm at a / anime high school.", ts(2, 2.5, 2.9, 3.0, 3.3, 4.6, 4.8), END(2) - 0.02),
    nar("Then, at the end of the hallway, he saw this.", SEGS[3]["out"] + 0.05, END(3) - 0.02, {"this.": YEL}),
    # ---------- ang pambu-bully (split: itaas si Speed, ibaba ang estudyante)
    quote("Oh my god. / Don't you do that!", ts(5, 46.9, 47.3, 47.5, 47.7, 48.0, 48.2, 48.4), T(5, 49.8), y=QT),
    quote("Why you bullying / him, bro?", ts(5, 49.9, 50.4, 50.5, 50.9, 51.1), T(5, 52.2), y=QT),
    quote("Hey, get up.", ts(5, 52.3, 52.8, 53.0), END(5) - 0.02, y=QT),
    nar("Speed helped him up.", SEGS[6]["out"] + 0.05, END(6) - 0.02, {"helped": YEL}),
    quote("Don't let these people / bully you.", ts(7, 55.6, 55.8, 56.0, 56.1, 56.4, 56.7), T(7, 57.8), y=QT),
    quote("You're the man.", ts(7, 57.9, 58.5, 58.6), END(7) - 0.02, y=QT),
    quote("Be strong.", ts(8, 62.6, 63.2), T(8, 64.9), y=QT),
    quote("Show them / your power.", ts(8, 65.0, 65.6, 65.8, 65.9), END(8) - 0.02, y=QT, size=1.1),
    nar("But the student said no.", SEGS[9]["out"] + 0.05, END(9) - 0.02, {"no.": YEL}),
    quote("No, no.", ts(10, 69.5, 70.5), T(10, 72.0), y=QB, colors=c_stu("No, no.")),
    quote("What do you / mean, no?", ts(10, 72.1, 72.7, 72.7, 72.8, 72.9), END(10) - 0.02, y=QT),
    quote("You're a / strong guy.", ts(11, 82.5, 83.1, 83.2, 83.5), T(11, 85.2), y=QT),
    quote("Come on, bro.", ts(11, 85.3, 85.5, 85.8), END(11) - 0.02, y=QT),
    quote("I better not see y'all / bullying no more.", ts(12, 87.0, 87.6, 87.7, 87.9, 88.3, 88.5, 88.8, 89.1), END(12) - 0.05, y=QY),
]
p["captions"] = caps
p["emojis"], p["nameTags"], p["arrows"], p["circles"], p["titleCards"] = [], [], [], [], []
p["tints"], p["grades"], p["stamps"], p["progress"] = [], [], [], []
p["zooms"] = [{"start": SEGS[i]["out"], "end": END(i), "scale": 1.07, "x": 0.5, "y": 0.45} for i in (1, 3, 6)]
PUSH = T(4, 42.6)
FREEZE = END(12) - 0.05
p["flashes"] = [{"time": SEGS[4]["out"], "type": "white", "duration": 0.08, "zoom": True},
                {"time": PUSH, "type": "white", "duration": 0.08, "zoom": True},
                {"time": SEGS[7]["out"], "type": "white", "duration": 0.06, "zoom": False}]
p["ending"] = {"start": FREEZE, "text": "*NO MORE BULLIES*", "emoji": "😤", "color": YEL, "style": "photo", "freeze": True, "fade": False}
S = "sounds/sfx/"
sfx = [
    (SEGS[4]["out"] - 0.12, "whoosh_01", 0.4),            # pasok sa eksena ng bully
    (PUSH, "impact_bass_01", 0.35),                       # natumba ang estudyante
    (SEGS[5]["out"] - 0.1, "whoosh_soft_01", 0.35),       # nahati ang screen
    (SEGS[7]["out"] - 0.1, "whoosh_soft_01", 0.35),
    (FREEZE, "impact_hit-reverb_01", 0.5),
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

# ---------- DAI (3D mascot narrator)
env = envelope([(f"{NARD}/{s['nar']}.wav", s["out"] + 0.12) for s in SEGS if s.get("nar")], p["duration"], p["fps"])
G = [
    (2.9, "point", 1.7),                   # "...saw something he couldn't ignore"
    (SEGS[1]["out"] + 0.1, "wave", 1.4),   # "Speed was exploring..."
    (T(2, 3.3), "laugh", 1.3),             # "anime high school"
    (SEGS[3]["out"] + 0.2, "think", 1.6),  # "at the end of the hallway"
    (PUSH - 0.1, "shock", 1.6),            # itinulak ang estudyante
    (T(5, 49.9), "point", 1.6),            # "Why you bullying him, bro?"
    (T(7, 57.9), "point", 1.1),            # "You're the man."
    (T(8, 65.0), "wave", 1.4),             # "Show them your power."
    (SEGS[9]["out"] + 0.7, "facepalm", 1.5),  # "But the student said no."
    (T(10, 72.1), "shrug", 1.3),           # "What do you mean, no?"
    (T(11, 82.5), "think", 1.5),           # "You're a strong guy."
    (T(12, 87.2), "point", 1.8),           # "I better not see y'all..."
]
p["stickman"] = [{"start": 0.0, "end": p["duration"], "x": 0.22, "y": 1.02, "size": 0.36, "env": env, "envFps": p["fps"],
                  "char": "kai", "art": "chars/kai_base.png", "gestures": [{"time": round(t, 3), "type": k, "duration": d} for t, k, d in G]}]

lib = {s["file"]: s for s in P._library()}
song = lib["background-music/16_phonk_close-eyes-dvrst.mp3"]
total = p["duration"]
g = 10 ** ((-25.0 - song["lufs"]) / 20)
A = "aformat=sample_rates=44100:channel_layouts=stereo"
fc = [f"[0:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.4,afade=t=out:st={total - 0.5:.3f}:d=0.5,{A}[m]"]
mus = ROOT / f"results/{NAME}_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / song["file"]), "-filter_complex", ";".join(fc),
                "-map", "[m]", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": f"results/{NAME}_music.m4a", "loop": False, "start": 0.0, "delay": 0.0, "volume": 1.0, "duck": 0.55, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions dur", p["duration"], "freeze", FREEZE)
