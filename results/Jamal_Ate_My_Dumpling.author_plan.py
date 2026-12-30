"""Jamal_Ate_My_Dumpling: DOCUMENTARY / storytime style. Nawala ang dumpling ni Speed sa kotse, si Jamal ang sinisi,
pero binilhan pala siya ng bago ng driver na si Henry. AI narrator (Michael) sa itim na pill; dilaw na “quotes” para kay Speed,
cyan para kay Jamal; split screen sa sagutan. Mahinang music: "Sahara" (13). Loop ending."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

NAME = "Jamal_Ate_My_Dumpling"
wp = ROOT / f"renderer/public/work/{NAME}/edit.json"
p = json.loads(wp.read_text())
SEGS = json.loads(Path(__file__).with_name(f"{NAME}.segs.json").read_text())
p["watermarkY"] = 0.84
NY, QY, QS = 0.715, 0.6, 0.5   # narrator pill, quote (single), quote (split: sa linya ng hati)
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
            "lines": [[W(w, s + k * step, e, (colors or {}).get(w, "white")) for k, w in enumerate(ws)]]}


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


JAM = "#7FDBFF"   # kulay ng mga sinabi ni Jamal
caps = [
    # ---------- HOOK
    {"start": 0.0, "end": END(0) - 0.05, "y": 0.13, "style": "normal", "size": 1.0, "emoji": "🥟", "emojiAt": 0.3,
     "lines": [[W("WHO", 0, END(0)), W("ATE", 0, END(0)), W("THE", 0, END(0))], [W("DUMPLING?", 0, END(0), YEL)]]},
    nar("iShowSpeed's dumpling suddenly disappeared,", 0.0, 2.55, {"iShowSpeed's": YEL, "disappeared,": YEL}),
    nar("and he blamed Jamal.", 2.55, END(0) - 0.02, {"Jamal.": YEL}),
    # ---------- konteksto
    nar("During a car ride in Japan,", SEGS[1]["out"] - 0.1, SEGS[1]["out"] + 2.1, {"Japan,": YEL}),
    nar("Speed was eating dumplings.", SEGS[1]["out"] + 2.1, END(1) - 0.02, {"dumplings.": YEL}),
    quote("Where did my / dumpling go?", ts(2, 3.5, 3.55, 3.6, 3.8, 4.2), END(2) - 0.02),
    quote("Did it / fall down?", ts(3, 7.6, 7.8, 7.9, 7.95), END(3) - 0.02),
    quote("Chad, did I / have a dumpling?", ts(4, 12.9, 13.3, 13.4, 13.5, 13.7, 13.8), END(4) - 0.02),
    nar("Then he looked at Jamal.", SEGS[5]["out"] + 0.05, END(5) - 0.02, {"Jamal.": YEL}),
    # ---------- ang akusasyon (split screen)
    quote("Jamal ate my / dumpling, bro.", ts(6, 25.6, 26.0, 26.2, 26.5, 27.2), T(6, 28.1), y=0.37),
    quote("Why would you eat my / piece of dumpling?", ts(6, 28.2, 28.6, 28.8, 28.9, 29.1, 29.2, 29.5, 29.7), END(6) - 0.02, y=0.37),
    quote("I didn't. / What are you talking about?", ts(7, 31.4, 31.6, 31.9, 31.9, 32.0, 32.0, 32.2), END(7) - 0.02, y=0.6,
          colors={w: JAM for w in "I didn't. What are you talking about?".split()}),
    quote("He stole my piece / of dumpling.", ts(8, 38.9, 39.3, 39.6, 39.9, 40.3, 40.5), T(8, 41.2), y=0.37),
    quote("I don't know / dumpling.", ts(8, 41.3, 41.4, 41.6, 41.65), END(8) - 0.02, y=0.6,
          colors={w: JAM for w in "I don't know dumpling.".split()}),
    # ---------- twist
    nar("But then,", SEGS[9]["out"] + 0.05, SEGS[9]["out"] + 0.85),
    nar("something nobody expected happened.", SEGS[9]["out"] + 0.85, END(9) - 0.02, {"nobody": YEL, "expected": YEL}),
    quote("Oh, it's / another one.", ts(10, 49.0, 50.7, 50.9, 51.2), END(10) - 0.02),
    quote("Henry bought me / another one.", ts(11, 54.1, 54.3, 54.5, 54.7, 54.9), T(11, 55.25)),
    quote("What? / What is this?", ts(11, 55.3, 55.6, 55.9, 56.2), END(11) - 0.02),
    nar("Their driver, Henry,", SEGS[12]["out"] + 0.05, SEGS[12]["out"] + 1.25, {"Henry,": YEL}),
    nar("had bought him a brand new one.", SEGS[12]["out"] + 1.25, END(12) - 0.02, {"brand": YEL, "new": YEL}),
    quote("Thank you, / Henry.", ts(13, 65.1, 65.6, 65.8), END(13) - 0.05, size=1.1),
]
p["captions"] = caps
p["emojis"], p["nameTags"], p["arrows"], p["circles"], p["titleCards"] = [], [], [], [], []
p["tints"], p["grades"], p["stamps"], p["progress"] = [], [], [], []
p["nameTags"] = [{"start": SEGS[6]["out"] + 1.0, "end": END(6) - 0.1, "text": "JAMAL", "x": 0.56, "y": 0.6, "color": "cyan"}]
p["zooms"] = [{"start": SEGS[i]["out"], "end": END(i), "scale": 1.07, "x": 0.5, "y": 0.45} for i in (1, 9, 12)]
GIVE = T(10, 49.4)              # inabot ang bagong dumpling
FREEZE = END(13) - 0.05
p["flashes"] = [{"time": SEGS[6]["out"], "type": "white", "duration": 0.08, "zoom": False},
                {"time": SEGS[10]["out"], "type": "white", "duration": 0.1, "zoom": True}]
p["ending"] = {"start": FREEZE, "text": "*THANK YOU, HENRY*", "emoji": "🙏", "color": YEL, "style": "photo", "freeze": True, "fade": False}
S = "sounds/sfx/"
sfx = [
    (SEGS[6]["out"] - 0.12, "whoosh_soft_01", 0.4),        # nahati ang screen
    (SEGS[10]["out"] - 2.05, "riser_noise-build_01", 0.2), # "...nobody expected happened"
    (SEGS[10]["out"], "impact_bass_01", 0.4),              # lumabas ang kamay na may dumpling
    (GIVE, "pop_01", 0.5),                                 # inabot ang dumpling
    (FREEZE, "impact_hit-reverb_01", 0.5),
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

lib = {s["file"]: s for s in P._library()}
song = lib["background-music/13_aura_sahara-hensonn.mp3"]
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
