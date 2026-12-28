"""Who_Ate_The_Fried_Chicken: BAGONG STYLE: "CASE FILE" (detective).
Noir na imbestigasyon (B&W + grain + typewriter na case notes + pulang stamps), at babalik ang kulay sa pagbubunyag
na si Jamal pala ang kumain (puno ang bibig). Ending: naka-freeze si Jamal, GUILTY stamp, "CASE CLOSED".
Music: "Monkeys Spinning Monkeys" (22, Kevin MacLeod, CC BY 4.0: kailangan ang credit sa description)."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Who_Ate_The_Fried_Chicken/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Who_Ate_The_Fried_Chicken.segs.json").read_text())
SY = 0.62


def T(i, src):
    s = SEGS[i]
    return round(s["out"] + (src - s["a"]), 3)


def END(i):
    return round(SEGS[i]["out"] + SEGS[i]["dur"], 3)


def W(text, s, e, color="white"):
    return {"text": text, "start": round(s, 3), "end": round(e, 3), "color": color}


def say(text, s, e, end, colors=None, y=SY, size=None, emoji=None, emoji_at=None):
    parts = [x.strip() for x in text.split("/")]
    n = sum(len(x.split()) for x in parts)
    step = (e - s) / n
    lines, k = [], 0
    for part in parts:
        ws = part.split()
        lines.append([W(w, s + (k + i) * step, end, (colors or {}).get(w, "white")) for i, w in enumerate(ws)])
        k += len(ws)
    c = {"start": round(s, 3), "end": round(end, 3), "y": y, "style": "normal", "lines": lines}
    if size:
        c["size"] = size
    if emoji:
        c["emoji"] = emoji
        c["emojiAt"] = round(emoji_at if emoji_at is not None else s, 3)
    return c


def action(text, start, end, color, y=0.27, size=None, emoji=None, type_dur=None):
    c = {"start": round(start, 3), "end": round(end, 3), "y": y, "style": "action", "typing": True,
         "lines": [[W(w, start, end, color) for w in f"*{text}*".split()]]}
    if size:
        c["size"] = size
    if emoji:
        c["emoji"] = emoji
        c["emojiAt"] = round(start + (type_dur or min(0.6, 0.035 * len(text))), 3)
    if type_dur:
        c["typeDuration"] = type_dur
    return c




ORANGE = "#FF8A00"
REVEAL = SEGS[7]["out"]          # lumabas si Jamal sa kotse, ngumunguya -> babalik ang kulay
FREEZE = T(12, 74.45)            # tumatawang Jamal


def tw(text, start, end, y=0.15, color="white", type_dur=None):
    c = {"start": round(start, 3), "end": round(end, 3), "y": y, "style": "typewriter", "typing": True,
         "lines": [[W(w, start, end, color) for w in part.strip().split()] for part in text.split("/")]}
    if type_dur:
        c["typeDuration"] = type_dur
    return c


def tdur(text):
    return min(1.2, 0.045 * len(text.replace("/", "").replace(" ", "")))


notes = [  # (text, start, end) case notes sa itaas
    ("CASE #001 / THE MISSING FRIED CHICKEN", SEGS[2]["out"] + 0.05, END(2) - 0.03),
    ("DETECTIVE SPEED / IS ON THE CASE", SEGS[3]["out"] + 0.05, END(3) - 0.03),
    ("NEW LEAD: JAMAL", SEGS[4]["out"] + 0.3, END(4) - 0.03),
    ("LOCATION: THE CAR", SEGS[5]["out"] + 0.05, END(6) - 0.03),
    ("EVIDENCE: / HIS MOUTH IS FULL", SEGS[8]["out"] + 0.2, END(8) - 0.03),
    ("SUSPECT DENIES / EVERYTHING", SEGS[10]["out"] + 0.6, END(10) - 0.03),
    ("CASE REPORTED / TO SENSEI", SEGS[11]["out"] + 0.1, END(11) - 0.03),
]

caps = [
    # ---------- HOOK (kulay)
    action("WHO ATE THE FRIED CHICKEN?", 0.05, END(0) - 0.03, "yellow", y=0.22, emoji="🍗", type_dur=0.35),
    say("JAMAL, WHERE'S / IT AT?", T(0, 61.3), T(0, 62.02), END(0), {"JAMAL,": ORANGE}),
    tw("2 MINUTES EARLIER...", SEGS[1]["out"], END(1), y=0.5, type_dur=0.45),
    # ---------- imbestigasyon (noir)
    say("BRO, WHO ATE THE / FRIED CHICKEN?", T(2, 2.48), T(2, 4.2), END(2), {"FRIED": "yellow", "CHICKEN?": "yellow"}),
    say("LET'S GET TO THE / BOTTOM OF THIS", T(3, 31.19), T(3, 32.19), END(3)),
    say("JAMAL / HAS IT?", T(4, 46.16), T(4, 46.84), T(4, 47.3), {"JAMAL": ORANGE}),
    say("JAMAL, HE'S / EATING IT", T(4, 47.34), T(4, 48.3), END(4), {"JAMAL,": ORANGE}),
    say("HE STUFFED IT / IN HIS MOUTH", T(5, 50.34), T(5, 51.52), T(5, 51.8), {"MOUTH": "yellow"}),
    say("YO, / JAMAL!", T(5, 51.82), T(5, 52.42), END(5), {"JAMAL!": ORANGE}, size=1.2),
    say("REALLY?", T(6, 56.3), T(6, 56.74), T(6, 56.74)),
    say("REALLY?!", T(6, 56.74), T(6, 57.2), END(6), size=1.3),
    # ---------- pagbubunyag (kulay)
    say("JAMAL, WHERE'S / IT AT?", T(7, 61.3), T(7, 62.02), T(7, 62.45), {"JAMAL,": ORANGE}),
    say("YOU / ATE IT.", T(7, 62.48), T(7, 63.2), END(7), {"ATE": "yellow", "IT.": "yellow"}, size=1.2),
    say("YOU ATE THE / FRIED CHICKEN", T(8, 63.62), T(8, 65.22), T(8, 66.2), {"FRIED": "yellow", "CHICKEN": "yellow"}),
    say("WOW.", T(8, 66.22), T(8, 66.74), END(8), size=1.3),
    say("I WAS LOOKING FORWARD / TO THAT FRIED CHICKEN", T(9, 69.66), T(9, 72.14), T(9, 72.7)),
    say("I NEED SOME / PROTEIN, BRO", T(9, 72.78), T(9, 73.48), END(9), {"PROTEIN,": "cyan"}),
    say("NO, / I DIDN'T.", T(10, 73.9), T(10, 74.52), T(10, 75.3), {"DIDN'T.": "red"}, size=1.2, emoji="🤥", emoji_at=T(10, 74.4)),
    say("I NEED / PROTEIN TOO", T(10, 75.32), T(10, 76.32), END(10), {"PROTEIN": "cyan"}),
    say("HE SAID IT'D BE HARD TO / FINISH HIS TRAINING", T(11, 85.63), T(11, 88.01), T(11, 88.5)),
    say("HE ATE / THE CHICKEN", T(11, 88.53), T(11, 90.25), END(11), {"CHICKEN": "yellow"}, emoji="🍗", emoji_at=T(11, 90.0)),
] + [tw(t, s, e, type_dur=tdur(t)) for t, s, e in notes]
p["captions"] = caps
p["emojis"] = []
p["arrows"], p["circles"] = [], []
p["nameTags"] = [{"start": REVEAL + 0.15, "end": END(7), "text": "SUSPECT: JAMAL", "x": 0.5, "y": 0.2, "color": ORANGE}]
p["grades"] = [{"start": SEGS[2]["out"], "end": REVEAL, "type": "noir"}]
p["stamps"] = [
    {"start": T(2, 3.4), "end": END(2), "text": "CASE OPEN", "x": 0.7, "y": 0.29, "rotate": 8, "size": 0.065},
    {"start": REVEAL + 0.25, "end": T(7, 62.4), "text": "SUSPECT FOUND", "x": 0.5, "y": 0.33, "rotate": -7},
    {"start": T(10, 74.3), "end": T(10, 75.3), "text": "LIE", "x": 0.27, "y": 0.3, "rotate": -10, "size": 0.09},
]

p["flashes"] = [
    # walang flash sa 0.0: diretso ang loop mula sa dulo papunta sa simula
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": REVEAL, "type": "white", "duration": 0.3, "zoom": True},      # bumalik ang kulay: nahuli si Jamal
]
for c in [SEGS[i]["out"] for i in range(2, len(SEGS))]:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.07, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = []
p["zooms"] = [
    {"start": T(6, 56.74), "end": END(6), "scale": 1.12, "x": 0.5, "y": 0.45},   # REALLY?!
    {"start": T(10, 73.9), "end": T(10, 75.3), "scale": 1.1, "x": 0.5, "y": 0.4},  # "No, I didn't."
]
p["ending"] = {"start": FREEZE, "text": "CASE CLOSED", "emoji": "", "color": "white", "style": "case", "stamp": "GUILTY", "freeze": True, "fade": False}

# "retention by action": CASE SOLVED bar. Sa hook nasa 80% (pahiwatig), babalik sa 0 sa rewind, tumataas sa bawat clue,
# 100% lang sa GUILTY sa dulo.
def step(t, v0, v1):
    return [[t, v0], [t + 0.3, v1]]
p["progress"] = [{"start": 0.0, "end": p["duration"], "label": "CASE SOLVED", "color": "#FF2A2A", "keyframes": [
    [0.0, 80], [SEGS[1]["out"] + 0.1, 80], [END(1), 0],
    *step(T(2, 3.4), 0, 10), *step(SEGS[4]["out"] + 0.3, 10, 30), *step(SEGS[5]["out"] + 0.05, 30, 50),
    *step(REVEAL + 0.25, 50, 75), *step(SEGS[8]["out"] + 0.2, 75, 85), *step(SEGS[11]["out"] + 0.1, 85, 95),
    *step(FREEZE + 0.3, 95, 100)]}]

S = "sounds/sfx/"
sfx = [(SEGS[1]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[1]["dur"], SEGS[1]["dur"])]   # rewind
for s in p["stamps"]:                                                                        # bagsak ng tatak
    sfx.append((s["start"] + 0.11, "impact_bass_01", 0.55, 0, 0.5))
for c in caps:                                                                               # typewriter habang tina-type
    if c["style"] == "typewriter":
        sfx.append((c["start"], "typing_keyboard_01", 0.3, 0, c.get("typeDuration", 0.6)))
sfx.append((FREEZE + 0.32, "impact_boom-bass_01", 0.5, 0, 0))                                # GUILTY
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Monkeys Spinning Monkeys" (22). Hook = ibang bahagi (40 s); sa kuwento tuloy-tuloy mula 0. Walang loop.
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/22_funny_monkeys-spinning-monkeys.mp3"]
total = p["duration"]
g = 10 ** ((-17.0 - song["lufs"]) / 20)
hook = SEGS[1]["out"] - 0.15
g_start = SEGS[2]["out"]
rest = total - g_start
A = "aformat=sample_rates=44100:channel_layouts=stereo"
fc = [
    f"[0:a]atrim=40.0:{40.0 + hook:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.1,afade=t=out:st={hook - 0.25:.3f}:d=0.25,{A}[h]",
    f"anullsrc=r=44100:cl=stereo,atrim=0:{g_start - hook:.3f}[s]",
    f"[0:a]atrim=0:{rest:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=out:st={rest - 0.5:.3f}:d=0.5,{A}[b]",
    "[h][s][b]concat=n=3:v=0:a=1[m]",
]
mus = ROOT / "results/Who_Ate_The_Fried_Chicken_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / song["file"]),
                "-filter_complex", ";".join(fc), "-map", "[m]", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": "results/Who_Ate_The_Fried_Chicken_music.m4a", "loop": False, "start": 0.0, "delay": 0.0,
              "volume": 1.0, "duck": 0.5, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions", "dur", total, "REVEAL", REVEAL, "freeze", FREEZE)
