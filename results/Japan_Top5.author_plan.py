"""Japan_Top5: "TOP 5 CRAZIEST MOMENTS: SPEED IN JAPAN" (countdown, ~57 s).
Retention: hook = pahiwatig ng #1 + "WAIT FOR #1", COUNTDOWN bar sa itaas (90% sa hook, 0 sa simula, +20 bawat #),
malaking numero at label sa bawat #, payoff ng #1 sa dulo, loop ending. Mahinang music: "RAPTURE" (14), hindi pa nagagamit."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

NAME = "Japan_Top5"
wp = ROOT / f"renderer/public/work/{NAME}/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name(f"{NAME}.segs.json").read_text())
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




YEL, RED, ORANGE = "#FFD400", "#FF3B30", "#FF8A00"
START = {r: next(s["out"] for s in SEGS if s["rank"] == r) for r in "54321"}
END_R = {r: max(s["out"] + s["dur"] for s in SEGS if s["rank"] == r) for r in "54321"}
CUT2 = T(8, 130.1)       # hiniwa ni Sensei
CUT1 = T(10, 74.97)      # hiniwa ni Speed
FLIP = T(6, 20.2)        # breakdance
SAMURAI = T(11, 85.3)    # "I'm a samurai!"
FREEZE = END(11) - 0.05
TITLES = {"5": ("#5 · RIDING A FESTIVAL HORSE", "🐴"), "4": ("#4 · JAMAL'S OLD TOWN ROAD", "🤠"),
          "3": ("#3 · SURPRISE BREAKDANCE", "🕺"), "2": ("#2 · THE SAFETY SWORD", "⚔️"),
          "1": ("#1 · SPEED BECOMES A SAMURAI", "⚔️")}

caps = [
    # ---------- HOOK (pahiwatig ng #1; putol bago tumama ang espada)
    action("TOP 5 CRAZIEST MOMENTS IN JAPAN", 0.03, END(0) - 0.03, "yellow", y=0.19, type_dur=0.3),
    say("WAIT FOR / #1", 0.5, 0.85, END(0) - 0.03, {"#1": YEL}, y=SY, size=1.2, emoji="😱", emoji_at=0.6),
]
for r in "54321":
    t0, (title, em) = START[r], TITLES[r]
    caps.append(say(f"#{r}", t0 + 0.02, t0 + 0.03, t0 + 0.75, {f"#{r}": YEL}, y=0.43, size=2.8))
    caps.append(action(title, t0 + 0.05, END_R[r] - 0.03 if r != "1" else FREEZE - 0.03, "white", y=0.19, emoji=em, type_dur=0.35))
caps += [
    # #5
    say("LET'S / GO!", 1.66, 2.3, 3.3, {"GO!": YEL}),
    say("HAJIME!", 3.3, 3.5, SEGS[2]["out"] - 0.05),
    say("LOOK AT / ME", 4.93, 5.6, 6.6),
    say("ISHOWSPEED…", 6.77, 7.4, 8.05, {"ISHOWSPEED…": YEL}),
    say("RIDING A HORSE / IN JAPAN", 8.11, 9.6, START["4"] - 0.05, {"JAPAN": RED}),
    # #4
    say("I'M GONNA TAKE / MY HORSE", 11.39, 12.9, 13.37),
    say("TO THE OLD / TOWN ROAD", 13.37, 14.6, 15.4, {"OLD": ORANGE, "TOWN": ORANGE, "ROAD": ORANGE}),
    say("I'M / GOING", 15.43, 15.9, SEGS[4]["out"] - 0.05),
    say("OH MY / GOD", SEGS[4]["out"] + 0.05, 16.6, 17.28, {"GOD": YEL}),
    say("THIS IS NOT / GOOD, GUYS", 17.28, 18.1, SEGS[5]["out"] - 0.05, {"NOT": RED}),
    say("POOR / HORSE", 18.79, 19.5, 20.6),
    say("WHY ARE YOU DOING / THIS TO THIS HORSE, BRO?", 20.73, 22.9, START["3"] - 0.05, {"HORSE,": YEL}),
    # #3 (walang caption: ang galaw ang bida)
    say("WAIT WHAT?!", FLIP - 0.05, FLIP + 0.1, FLIP + 1.2, {"WHAT?!": YEL}, y=SY, emoji="🤯", emoji_at=FLIP + 0.1),
    # #2
    say("SENSEI, SHOULDN'T WE / BE CUTTING A ROCK?", 29.19, 31.05, SEGS[8]["out"] - 0.05, {"ROCK?": YEL}),
    action("IT'S A SAFETY SWORD", SEGS[8]["out"] + 0.05, CUT2 - 0.05, "cyan", y=0.3, type_dur=0.3),
    say("WHAT THE / HELL?!", 34.6, 35.3, 36.9, {"HELL?!": YEL}, emoji="😱", emoji_at=35.3),
    say("SENSEI!", 37.05, 37.2, 39.9, {"SENSEI!": YEL}, size=1.2),
    say("THAT WAS / AMAZING", 40.0, 40.5, START["1"] - 0.05),
    # #1
    say("ARIGATOU / GOZAIMASU", 46.07, 47.2, 47.95, emoji="🙇", emoji_at=46.4),
    say("LET'S GO, / BRO!", 48.13, 49.5, 51.0, {"BRO!": YEL}),
    say("I'M A / SAMURAI!", 51.17, 51.9, 54.5, {"SAMURAI!": YEL}, size=1.2, emoji="⚔️", emoji_at=51.9),
    say("LET'S / GO!", 54.6, 54.85, FREEZE - 0.03, {"GO!": YEL}),
]
p["captions"] = caps
p["emojis"], p["nameTags"], p["arrows"], p["circles"], p["titleCards"], p["stamps"], p["grades"] = [], [], [], [], [], [], []
p["flashes"] = [{"time": START[r], "type": "white", "duration": 0.1, "zoom": True} for r in "54321"]
p["flashes"] += [{"time": CUT2, "type": "white", "duration": 0.08, "zoom": True},
                 {"time": CUT1, "type": "white", "duration": 0.1, "zoom": True},
                 {"time": SAMURAI, "type": "yellow", "duration": 0.15, "zoom": True}]
p["tints"] = []
p["zooms"] = [{"start": FLIP, "end": FLIP + 1.4, "scale": 1.08, "x": 0.5, "y": 0.6}]
p["ending"] = {"start": FREEZE, "text": "*SAMURAI SPEED*", "emoji": "⚔️", "color": YEL, "style": "photo", "freeze": True, "fade": False}
# COUNTDOWN bar: pahiwatig na 90% sa hook, 0 sa #5, +20 bawat #, 100 sa "I'M A SAMURAI!"
def step(t, v0, v1):
    return [[t, v0], [t + 0.3, v1]]
p["progress"] = [{"start": 0.0, "end": p["duration"], "label": "COUNTDOWN", "color": YEL, "keyframes": [
    [0.0, 88], [END(0) - 0.05, 90], *step(START["5"], 0, 10), *step(START["4"], 10, 30), *step(START["3"], 30, 50),
    *step(START["2"], 50, 70), *step(START["1"], 70, 85), *step(SAMURAI, 85, 100)]}]

S = "sounds/sfx/"
sfx = [(START[r] - 0.2, "whoosh_01", 0.45) for r in "54321"]
sfx += [(START[r] + 0.02, "pop_01", 0.5) for r in "54321"]          # malaking numero
sfx += [
    (FLIP - 0.1, "whoosh_soft_01", 0.45),                            # breakdance
    (CUT2 - 0.15, "whoosh_burst_01", 0.5), (CUT2, "impact_snap_01", 0.55),   # hiwa ni Sensei
    (CUT1 - 0.15, "whoosh_burst_01", 0.5), (CUT1, "impact_snap_01", 0.6),    # hiwa ni Speed
    (FREEZE, "impact_hit-reverb_01", 0.5),
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

# ---------- MAHINANG MUSIC: "RAPTURE" (14), tuloy-tuloy, walang loop
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/14_phonk_rapture-interworld.mp3"]
total = p["duration"]
g = 10 ** ((-24.0 - song["lufs"]) / 20)
A = "aformat=sample_rates=44100:channel_layouts=stereo"
fc = [f"[0:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.3,afade=t=out:st={total - 0.5:.3f}:d=0.5,{A}[m]"]
mus = ROOT / f"results/{NAME}_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / song["file"]), "-filter_complex", ";".join(fc),
                "-map", "[m]", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": f"results/{NAME}_music.m4a", "loop": False, "start": 0.0, "delay": 0.0,
              "volume": 1.0, "duck": 0.55, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions dur", total, "starts", START, "cuts", CUT2, CUT1, "freeze", FREEZE)
