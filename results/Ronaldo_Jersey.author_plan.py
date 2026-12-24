"""Ronaldo_Jersey (clip #16): sashiko na Ronaldo jersey na gawa ng mga Japanese artisan.
Soft/aesthetic na style para sa "Blue" ni yung kai: chorus pagkatapos ng rewind, "forever with me?" sa photo ending."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Ronaldo_Jersey/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Ronaldo_Jersey.segs.json").read_text())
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
    # ---------- HOOK
    action("CUSTOM RONALDO JERSEY", 0.05, END(0) - 0.03, "cyan", y=0.12, size=1.0, emoji="🐐", type_dur=0.3),
    say("YO, THIS IS / INSANE", T(0, 34.3), T(0, 35.6), END(0) - 0.03, {"INSANE": "cyan"}, size=1.15),
    action("MOMENTS EARLIER", SEGS[1]["out"], END(1), "white", y=0.5, type_dur=0.2),
    # ---------- kuwento
    action("THEY MADE HIM A GIFT", SEGS[2]["out"] + 0.05, END(2), "white", y=0.2, type_dur=0.35),
    say("OH / THIS...", T(3, 2.4), T(3, 3.2), END(3)),
    say("IS CRAZY / BRO", T(4, 13.0), T(4, 13.9), END(4), {"CRAZY": "cyan"}),
    action("HAND-STITCHED SASHIKO", SEGS[5]["out"] + 0.05, END(5), "cyan", y=0.2, emoji="💙", type_dur=0.4),
    say("WAIT / THIS IS HARD", T(6, 16.8), T(6, 17.9), END(6), {"HARD": "cyan"}),
    say("NO, THIS IS / LIKE SICK", T(7, 21.0), T(7, 22.6), T(7, 22.9), {"SICK": "cyan"}),
    say("Y'ALL SHOULD BECOME / LIKE ARTISTS", T(7, 22.9), T(7, 24.8), END(7), {"ARTISTS": "cyan"}, emoji="🫶", emoji_at=T(7, 24.6)),
    say("BRO THIS MIGHT BE / ONE OF MY TOP FAVORITES", T(8, 30.8), T(8, 33.1), END(8), {"FAVORITES": "cyan"}),
    say("I'M PROBABLY THE / ONLY ONE IN THE WORLD", T(10, 78.5), T(10, 80.1), T(10, 80.3), {"ONLY": "cyan", "ONE": "cyan"}),
    say("THAT HAS A RONALDO SHIRT / THAT LOOKS LIKE THIS", T(10, 80.3), T(10, 83.5), END(10), {"RONALDO": "cyan"}, emoji="🐐", emoji_at=T(10, 81.0)),
]
p["captions"] = caps
p["emojis"] = []
p["nameTags"], p["arrows"], p["circles"] = [], [], []

PHOTO = END(11) - 0.02
p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": PHOTO, "type": "white", "duration": 0.35, "zoom": False},   # camera flash sa litrato
]
for c in [SEGS[i]["out"] for i in range(2, len(SEGS))]:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.06, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[1]["out"], "end": END(1), "color": "cyan", "strength": 0.35},
    {"start": SEGS[5]["out"], "end": END(5), "color": "cyan", "strength": 0.1},
    {"start": SEGS[10]["out"], "end": END(11), "color": "cyan", "strength": 0.08},
]
p["zooms"] = [
    {"start": SEGS[5]["out"], "end": END(5), "scale": 1.1, "x": 0.5, "y": 0.45},
    {"start": SEGS[11]["out"], "end": PHOTO, "scale": 1.08, "x": 0.5, "y": 0.4},
]
p["ending"] = {"start": END(11) + 0.02, "text": "*ONE OF ONE*", "emoji": "💙", "color": "#5AB4FF", "style": "photo", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (SEGS[1]["out"], "whoosh_reverse_01", 0.7, 1.39 - SEGS[1]["dur"], SEGS[1]["dur"]),   # rewind: isang tunog, eksaktong haba
    (PHOTO, "flash_camera-shutter_01", 0.8, 0, 0),                                     # litrato
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Blue" ni yung kai (upload ng user). Chorus ("I'd imagine we fell in love", 47.24 s ng kanta)
# nasa buong video; ang "...with me?" (73.54–75.5 s ng kanta) tumatapat sa photo ending at tapos bago ang dulo.
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/12_soft_blue-yung-kai.mp3"]
CHORUS = 47.24
p["music"] = {"file": song["file"], "loop": False, "start": round(75.5 - (p["duration"] - 0.3), 3),
              "volume": round(min(10 ** ((-16.0 - song["lufs"]) / 20), 1.0), 3), "duck": 0.45, "name": song["name"]}
start = p["music"]["start"]

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions", "dur", p["duration"], "music start", start,
      "| 'forever' sa video", round(71.26 - start, 2), "| 'me?' tapos", round(75.5 - start, 2), "| photo", PHOTO)
