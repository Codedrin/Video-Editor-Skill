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
    action("FABRIC EXPERT", 0.05, END(2) - 0.03, "yellow", y=0.12, size=1.1, emoji="🤓", type_dur=0.25),
    say("THIS / PATCH", T(0, 51.66), T(0, 52.0), END(0), {"PATCH": "cyan"}),
    say("GOES FOR / AROUND LIKE", T(1, 52.2), T(1, 53.5), END(1)),
    say("$500", T(2, 53.62), T(2, 53.7), T(2, 54.36), {"$500": "green"}, size=1.5),
    say("ON THE / MARKET", T(2, 54.36), T(2, 55.0), END(2) - 0.03),
    action("1 MINUTE EARLIER", SEGS[3]["out"], END(3), "white", y=0.5, type_dur=0.2),
    # ---------- kuwento
    say("DO YOU SEE / THIS PATTERN", T(4, 5.22), T(4, 6.3), T(4, 6.54), {"PATTERN": "cyan"}),
    say("RIGHT / HERE?", T(4, 6.54), T(4, 6.9), END(4)),
    say("THIS IS / REALLY RARE", T(5, 8.52), T(5, 9.1), END(5), {"RARE": "yellow"}),
    say("THIS IS THE / TAKINA PATTERN", T(6, 9.74), T(6, 11.2), END(6), {"TAKINA": "magenta"}, emoji="🧐", emoji_at=T(6, 10.5)),
    say("IT'S NEVER SEEN / ANYWHERE ELSE", T(7, 17.88), T(7, 19.5), END(7), {"NEVER": "red"}),
    say("BUT IN / JAPAN", T(8, 19.98), T(8, 20.5), END(8), {"JAPAN": "red"}, emoji="🏯", emoji_at=T(8, 20.54)),
    say("THIS IS LIKE THE / MOST FLEXIBLE ONE", T(9, 34.72), T(9, 36.3), END(9), {"FLEXIBLE": "yellow"}),
    say("THIS / PATCH", T(10, 51.66), T(10, 52.0), END(10), {"PATCH": "cyan"}),
    say("GOES FOR / AROUND LIKE", T(11, 52.2), T(11, 53.5), END(11)),
    say("$500", T(12, 53.62), T(12, 53.7), T(12, 54.36), {"$500": "green"}, size=1.5, emoji="💰", emoji_at=T(12, 53.8)),
    say("ON THE / MARKET", T(12, 54.36), T(12, 55.0), END(12)),
    say("THE TEXAS / STAPLE", T(13, 62.38), T(13, 63.6), T(13, 63.9), {"TEXAS": "yellow"}, emoji="🤠", emoji_at=T(13, 62.9)),
    say("RIGHT HERE / WOW", T(13, 63.9), T(13, 64.38), END(13), {"WOW": "green"}),
    say("DON'T / CHAT", T(14, 79.12), T(14, 79.6), END(14)),
    say("DID Y'ALL KNOW / THE SYMBOL OF LIFE?", T(15, 79.8), T(15, 81.0), END(15), {"SYMBOL": "magenta", "LIFE?": "magenta"}),
    say("THIS ONE / RIGHT HERE", T(16, 81.88), T(16, 82.6), END(16)),
    say("THE SYMBOL / OF LIFE", T(17, 82.8), T(17, 83.64), T(17, 83.84), {"SYMBOL": "magenta", "LIFE": "magenta"}),
    say("MEANS...", T(17, 83.84), T(17, 83.9), T(17, 84.28), {"MEANS...": "yellow"}, size=1.2),
    say("THE SYMBOL / OF LIFE", T(17, 84.28), T(17, 85.58), T(17, 85.74), {"SYMBOL": "magenta", "LIFE": "magenta"}, size=1.15),
    say("IF YOU KNOW / WHAT I MEAN", T(17, 85.74), T(17, 86.4), END(17), {"MEAN": "yellow"}),
]
p["captions"] = caps
p["emojis"] = []
p["nameTags"], p["arrows"] = [], []
# bilog sa patch na tinuturo (gaya ng bilog sa litrato sa reference)
def ring(i, x, y, size=0.22):
    return {"start": SEGS[i]["out"] + 0.05, "end": END(i), "keyframes": [{"t": SEGS[i]["out"], "x": x, "y": y}], "size": size, "color": "red"}
p["circles"] = [ring(0, 0.5, 0.52), ring(10, 0.5, 0.52), ring(4, 0.48, 0.5), ring(16, 0.42, 0.45)]
CASH = T(12, 53.62)
MEANS = T(17, 83.84)
FREEZE = round(SEGS[18]["out"] + 0.12, 3)   # 8.72 s ng clip: naka-smirk sa camera
p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": T(2, 53.62), "type": "green", "duration": 0.2, "zoom": True},
    {"time": SEGS[3]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": T(6, 10.48), "type": "yellow", "duration": 0.22, "zoom": False},       # "TAKINA"
    {"time": T(9, 35.96), "type": "yellow", "duration": 0.2, "zoom": True},         # "FLEXIBLE"
    {"time": CASH, "type": "green", "duration": 0.25, "zoom": True},                # $500
    {"time": T(13, 64.38), "type": "white", "duration": 0.12, "zoom": False},       # WOW
    {"time": SEGS[18]["out"], "type": "white", "duration": 0.1, "zoom": True},     # cut sa smirk
    {"time": MEANS, "type": "bw", "duration": T(17, 84.28) - MEANS, "zoom": False},  # B&W pause sa "means..."
]
for c in [SEGS[i]["out"] for i in range(4, len(SEGS))]:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.07, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[3]["out"], "end": END(3), "color": "cyan", "strength": 0.35},
    {"start": CASH, "end": T(12, 54.36), "color": "green", "strength": 0.18},
]
p["zooms"] = [
    {"start": T(2, 53.62), "end": T(2, 54.36), "scale": 1.12, "x": 0.5, "y": 0.35},
    {"start": CASH, "end": T(12, 54.36), "scale": 1.15, "x": 0.5, "y": 0.35},
    {"start": T(17, 84.28), "end": END(17), "scale": 1.12, "x": 0.5, "y": 0.4},
]
p["ending"] = {"start": FREEZE, "text": "*BRO MADE IT ALL UP*", "emoji": "😭", "color": "#FF3B3B", "style": "skull", "freeze": True}

S = "sounds/sfx/"
# SFX: sa reveal at aksyon lang. (oras, file, volume, seek, dur)
sfx = [
    (SEGS[3]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[3]["dur"], SEGS[3]["dur"]),   # rewind: isang tunog, eksaktong haba
    (T(2, 53.62), "impact_bass_01", 0.55, 0, 0),         # $500 (hook)
    (CASH, "impact_bass_01", 0.6, 0, 0),                 # $500 reveal
    (MEANS - 0.9, "riser_reverse-tone_01", 0.35, 0, 0.9),  # build papunta sa "means..."
    (MEANS, "impact_drone-hit_01", 0.5, 0, 0),           # B&W pause
    (FREEZE, "impact_hit-reverb_01", 0.75, 0, 0),  # skull ending
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Sigma aura moment (calm)" (track 07), hindi pa nagagamit (pinalitan ang 06 ayon sa user).
# Chill/deadpan na background habang kumpiyansang nag-iimbento si Speed; tuloy-tuloy (loop), walang drop.
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/07_sigma_calm-cold_100bpm.mp3"]
p["music"] = {"file": song["file"], "loop": True, "start": 0.0,
              "volume": round(min(10 ** ((-19.0 - song["lufs"]) / 20), 1.0), 3), "duck": 0.55, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(p["sfx"]), "sfx", len(caps), "captions", "CASH", CASH, "MEANS", MEANS, "dur", p["duration"], "music start", p["music"]["start"])
