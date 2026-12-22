"""Fabric_Expert (clip #15): nagkunwaring "fabric expert" si Speed, puro imbento.
Style ng ref "Bro leaked his secret game" (Deagzz): maiikling word captions na may kulay, yellow/green/B&W flash,
bilog sa bagay na pinag-uusapan, skull ending (😭). SFX: sa reveal/aksyon lang."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Fabric_Expert/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Fabric_Expert.segs.json").read_text())
SY = 0.62


def T(i, src):
    s = SEGS[i]
    return round(s["out"] + (src - s["a"]) / s["speed"], 3)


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




caps = [
    # ---------- HOOK (flash-forward)
    action("FABRIC EXPERT", 0.05, END(1) - 0.03, "yellow", y=0.12, size=1.1, emoji="🤓", type_dur=0.25),
    say("THIS / PATCH", T(0, 51.66), T(0, 52.0), END(0), {"PATCH": "cyan"}),
    say("GOES FOR / AROUND LIKE", T(1, 52.2), T(1, 53.5), T(1, 53.62)),
    say("$500", T(1, 53.62), T(1, 53.7), T(1, 54.36), {"$500": "green"}, size=1.5),
    say("ON THE / MARKET", T(1, 54.36), T(1, 55.0), END(1) - 0.03),
    action("1 MINUTE EARLIER", SEGS[2]["out"], END(2), "white", y=0.5, type_dur=0.2),
    # ---------- kuwento
    say("DO YOU SEE / THIS PATTERN", T(3, 5.22), T(3, 6.3), T(3, 6.54), {"PATTERN": "cyan"}),
    say("RIGHT / HERE?", T(3, 6.54), T(3, 6.9), END(3)),
    say("THIS IS / REALLY RARE", T(4, 8.52), T(4, 9.1), END(4), {"RARE": "yellow"}),
    say("THIS IS THE / TAKINA PATTERN", T(5, 9.74), T(5, 11.2), END(5), {"TAKINA": "magenta"}, emoji="🧐", emoji_at=T(5, 10.5)),
    say("IT'S NEVER SEEN / ANYWHERE ELSE", T(6, 17.88), T(6, 19.7), T(6, 19.98), {"NEVER": "red"}),
    say("BUT IN / JAPAN", T(6, 19.98), T(6, 20.5), END(6), {"JAPAN": "red"}, emoji="🏯", emoji_at=T(6, 20.54)),
    say("THIS IS LIKE THE / MOST FLEXIBLE ONE", T(7, 34.72), T(7, 36.3), END(7), {"FLEXIBLE": "yellow"}),
    say("THIS / PATCH", T(8, 51.66), T(8, 52.0), END(8), {"PATCH": "cyan"}),
    say("GOES FOR / AROUND LIKE", T(9, 52.2), T(9, 53.5), T(9, 53.62)),
    say("$500", T(9, 53.62), T(9, 53.7), T(9, 54.36), {"$500": "green"}, size=1.5, emoji="💰", emoji_at=T(9, 53.8)),
    say("ON THE / MARKET", T(9, 54.36), T(9, 55.0), END(9)),
    say("THE TEXAS / STAPLE", T(10, 62.38), T(10, 63.6), T(10, 63.9), {"TEXAS": "yellow"}, emoji="🤠", emoji_at=T(10, 62.9)),
    say("RIGHT HERE / WOW", T(10, 63.9), T(10, 64.38), END(10), {"WOW": "green"}),
    say("DON'T / CHAT", T(11, 79.12), T(11, 79.6), T(11, 79.8)),
    say("DID Y'ALL KNOW / THE SYMBOL OF LIFE?", T(11, 79.8), T(11, 81.0), END(11), {"SYMBOL": "magenta", "LIFE?": "magenta"}),
    say("THIS ONE / RIGHT HERE", T(12, 81.88), T(12, 82.6), T(12, 82.78)),
    say("THE SYMBOL / OF LIFE", T(12, 82.78), T(12, 83.64), T(12, 83.84), {"SYMBOL": "magenta", "LIFE": "magenta"}),
    say("MEANS...", T(12, 83.84), T(12, 83.9), T(12, 84.28), {"MEANS...": "yellow"}, size=1.2),
    say("THE SYMBOL / OF LIFE", T(12, 84.28), T(12, 85.58), T(12, 85.74), {"SYMBOL": "magenta", "LIFE": "magenta"}, size=1.15),
    say("IF YOU KNOW / WHAT I MEAN", T(12, 85.74), T(12, 86.4), END(12), {"MEAN": "yellow"}),
]
p["captions"] = caps
p["emojis"] = []
p["nameTags"], p["arrows"] = [], []
# bilog sa patch na tinuturo (gaya ng bilog sa litrato sa reference)
p["circles"] = [
    {"start": SEGS[0]["out"] + 0.05, "end": END(0), "keyframes": [{"t": SEGS[0]["out"], "x": 0.33, "y": 0.47}], "size": 0.24, "color": "red"},
    {"start": SEGS[8]["out"] + 0.05, "end": END(8), "keyframes": [{"t": SEGS[8]["out"], "x": 0.33, "y": 0.47}], "size": 0.24, "color": "red"},
]
CASH = T(9, 53.62)
MEANS = T(12, 83.84)
FREEZE = round(SEGS[13]["out"] + 0.12, 3)   # 8.72 s ng clip: naka-smirk sa camera
p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": T(1, 53.62), "type": "green", "duration": 0.2, "zoom": True},
    {"time": SEGS[2]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": T(5, 10.48), "type": "yellow", "duration": 0.22, "zoom": False},       # "TAKINA"
    {"time": T(7, 35.96), "type": "yellow", "duration": 0.2, "zoom": True},         # "FLEXIBLE"
    {"time": CASH, "type": "green", "duration": 0.25, "zoom": True},                # $500
    {"time": T(10, 64.38), "type": "white", "duration": 0.12, "zoom": False},       # WOW
    {"time": SEGS[13]["out"], "type": "white", "duration": 0.1, "zoom": True},     # cut sa smirk
    {"time": MEANS, "type": "bw", "duration": T(12, 84.28) - MEANS, "zoom": False},  # B&W pause sa "means..."
]
for c in [SEGS[i]["out"] for i in range(3, len(SEGS))]:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.07, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[2]["out"], "end": END(2), "color": "cyan", "strength": 0.35},
    {"start": CASH, "end": T(9, 54.36), "color": "green", "strength": 0.18},
]
p["zooms"] = [
    {"start": T(1, 53.62), "end": T(1, 54.36), "scale": 1.12, "x": 0.5, "y": 0.35},
    {"start": CASH, "end": T(9, 54.36), "scale": 1.15, "x": 0.5, "y": 0.35},
    {"start": T(12, 84.28), "end": END(12), "scale": 1.12, "x": 0.5, "y": 0.4},
]
p["ending"] = {"start": FREEZE, "text": "*BRO MADE IT ALL UP*", "emoji": "😭", "color": "#FF3B3B", "style": "skull", "freeze": True}

S = "sounds/sfx/"
# SFX: sa reveal at aksyon lang. (oras, file, volume, seek, dur)
sfx = [
    (SEGS[2]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[2]["dur"], SEGS[2]["dur"]),   # rewind: isang tunog, eksaktong haba
    (T(1, 53.62), "impact_bass_01", 0.55, 0, 0),         # $500 (hook)
    (CASH, "impact_bass_01", 0.6, 0, 0),                 # $500 reveal
    (MEANS - 0.9, "riser_reverse-tone_01", 0.35, 0, 0.9),  # build papunta sa "means..."
    (MEANS, "impact_drone-hit_01", 0.5, 0, 0),           # B&W pause
    (FREEZE, "impact_hit-reverb_01", 0.75, 0, 0),  # skull ending
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Cool chill flex" (track 06), hindi pa nagagamit. Chill na background habang nag-"e-explain",
# ang drop (17.0 s ng kanta) tumatama sa "FIVE HUNDRED DOLLARS" ng kuwento.
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/06_flex_cool-chill_94bpm.mp3"]
p["music"] = {"file": song["file"], "loop": True, "start": round(song["drop"] - CASH, 3),
              "volume": round(min(10 ** ((-21.0 - song["lufs"]) / 20), 1.0), 3), "duck": 0.5, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(p["sfx"]), "sfx", len(caps), "captions", "CASH", CASH, "MEANS", MEANS, "dur", p["duration"], "music start", p["music"]["start"])
