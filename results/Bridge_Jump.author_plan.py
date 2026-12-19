"""Bridge_Jump v2: flash-forward hook (0-1.4) + rewind (1.4-1.9) + kwento (raw + 1.9s).
Emoji: nakadikit sa caption (gitna, sa ibabaw). Music: hype funk, mas malakas. SFX: mas kaunti pero mas malakas."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Bridge_Jump/edit.json"
p = json.loads(wp.read_text())
O = 1.9  # offset ng kwento
words = json.loads(Path("/tmp/claude-0/s/821681030344/scratchpad/bridge/words.json").read_text())
WT = [(w["text"], round(w["start"] + O, 3), round(w["end"] + O, 3)) for w in words]


def W(text, s, e, color="white"):
    return {"text": text, "start": s, "end": e, "color": color}


def wd(i, color="white", text=None):
    t, s, e = WT[i]
    return W((text or t).upper(), s, e, color)


def speech(start, end, lines, y=0.62, size=None, emoji=None, emoji_at=None):
    c = {"start": start, "end": end, "y": y, "style": "normal", "lines": lines}
    if size:
        c["size"] = size
    if emoji:
        c["emoji"] = emoji
        if emoji_at is not None:
            c["emojiAt"] = emoji_at
    return c


def action(text, start, end, color, y=0.27, size=None, emoji=None, type_dur=None):
    c = {"start": start, "end": end, "y": y, "style": "action", "typing": True,
         "lines": [[W(w, start, end, color) for w in f"*{text}*".split()]]}
    if size:
        c["size"] = size
    if emoji:
        c["emoji"] = emoji
        c["emojiAt"] = start + (type_dur or min(0.6, 0.035 * len(text)))
    if type_dur:
        c["typeDuration"] = type_dur
    return c


# indices sa words.json: 0 I'm,1 about,2 to,3 jump,4 off,5 the,6 tallest,7 bridge,8 in,9 the,10 world!,
# 11 What's,12 happening?,13 What's,14 happening?,15 Oh,16 my,17 gosh!,18 Wake,19 up,20 mom!,21..23,24..26
caps = [
    # ---------- HOOK: malaking pamagat, salita-salitang slam
    speech(0.0, 1.4, [[W("SPEED", 0.0, 1.4), W("JUMPED", 0.12, 1.4)],
                      [W("OFF", 0.24, 1.4), W("THE", 0.34, 1.4)],
                      [W("TALLEST", 0.44, 1.4, "yellow"), W("BRIDGE", 0.56, 1.4, "yellow")]],
           y=0.55, size=1.15, emoji="😱", emoji_at=0.7),
    # ---------- REWIND
    action("10 SECONDS EARLIER", 1.4, 1.9, "white", y=0.5, type_dur=0.22),
    # ---------- kwento
    speech(WT[0][1], WT[5][2], [[wd(0), wd(1), wd(2)], [wd(3, "red"), wd(4, "red"), wd(5)]]),
    speech(WT[6][1], 3.73, [[wd(6, "yellow"), wd(7, "yellow")]]),
    speech(3.73, 5.0, [[wd(8), wd(9), wd(10, "green")]], emoji="🤯", emoji_at=WT[10][1]),
    action("WAIT FOR IT", 3.8, 5.15, "red", y=0.27),
    action("HE ACTUALLY JUMPED", 5.25, 7.15, "green", y=0.22, emoji="😳"),
    action("FREE FALLING", 7.25, 9.3, "cyan", y=0.62),
    action("SCREAMING FOR HIS LIFE", 11.6, 13.45, "red", y=0.62, emoji="😱"),
    speech(WT[11][1], 14.5, [[wd(11), wd(12, "yellow")]]),
    speech(WT[13][1], 15.6, [[wd(13), wd(14, "red")]]),
    speech(WT[15][1], 16.75, [[wd(15), wd(16, "magenta"), wd(17, "magenta")]], emoji="🤯", emoji_at=WT[17][1]),
    action("BACK ON THE BRIDGE", 16.85, 18.5, "green", y=0.62),
    action("BRO IS SHAKING", 18.55, 20.25, "cyan", y=0.62, emoji="🥶"),
    speech(WT[18][1], 21.7, [[wd(18), wd(19), wd(20, "red")]], y=0.64),
    speech(WT[21][1], 22.75, [[wd(21, "yellow"), wd(22, "yellow"), wd(23, "red")]], y=0.64, size=1.12),
    speech(WT[24][1], 23.58, [[wd(24, "red"), wd(25, "red"), wd(26, "red")]], y=0.64, size=1.28,
           emoji="😭", emoji_at=WT[26][1]),
]
p["captions"] = caps
p["emojis"] = []

p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 1.4, "type": "glitch", "duration": 0.35, "zoom": False},
    {"time": 1.9, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 3.733, "type": "white", "duration": 0.18, "zoom": True},
    {"time": 5.2, "type": "bw", "duration": 0.35, "zoom": False},
    {"time": 7.167, "type": "white", "duration": 0.2, "zoom": True},
    {"time": 11.65, "type": "red", "duration": 0.25, "zoom": True},
    {"time": 13.5, "type": "white", "duration": 0.18, "zoom": True},
    {"time": 16.8, "type": "white", "duration": 0.18, "zoom": True},
    {"time": WT[24][1], "type": "red", "duration": 0.22, "zoom": False},
]
p["tints"] = [{"start": 1.4, "end": 1.9, "color": "cyan", "strength": 0.35}]  # VHS na rewind

fall = [(3.4, 0.44, 0.44), (3.6, 0.42, 0.42), (3.8, 0.39, 0.44), (4.0, 0.36, 0.50), (4.2, 0.39, 0.53),
        (4.4, 0.39, 0.54), (4.6, 0.40, 0.53), (4.8, 0.42, 0.53), (5.0, 0.39, 0.58), (5.25, 0.42, 0.61)]
fall = [(t + O, x, y) for t, x, y in fall]
p["circles"] = [{"start": fall[0][0], "end": 7.15, "keyframes": [{"t": t, "x": x, "y": y} for t, x, y in fall],
                 "size": 0.13, "color": "red"}]
p["nameTags"] = [{"start": fall[0][0] + 0.05, "end": 7.15, "text": "SPEED", "x": fall[0][1], "y": fall[0][2] - 0.085,
                  "color": "red", "keyframes": [{"t": t, "x": x, "y": y - 0.085} for t, x, y in fall]}]
p["arrows"] = []
p["zooms"] = [
    {"start": 0.0, "end": 1.38, "scale": 1.22, "x": 0.72, "y": 0.27},
    {"start": 11.65, "end": 13.2, "scale": 1.15, "x": 0.72, "y": 0.27},
    {"start": WT[18][1], "end": 21.7, "scale": 1.08, "x": 0.5, "y": 0.35},
    {"start": WT[21][1], "end": 22.75, "scale": 1.15, "x": 0.5, "y": 0.35},
    {"start": WT[24][1], "end": 23.58, "scale": 1.24, "x": 0.5, "y": 0.35},
]
p["ending"] = {"start": 23.62, "text": "*BRO SAW HIS ANCESTORS*", "emoji": "", "color": "#FF5A1F",
               "style": "skull", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (0.0, "impact_boom-bass_01", 1.0),         # HOOK slam
    (0.02, "whoosh_burst_01", 0.6),
    (0.55, "whoosh_reverse_01", 0.75),         # hila papunta sa rewind
    (1.4, "glitch_static_01", 0.85),           # rewind
    (1.42, "glitch_digital-stutter_01", 0.6),
    (1.88, "impact_snap_01", 0.9),             # simula ng kwento
    (3.1, "riser_noise-build_01", 0.75),       # build-up hanggang tumalon
    (3.71, "whoosh_burst_01", 0.9),
    (5.15, "whoosh_deep_01", 1.0),             # TALON
    (5.25, "impact_hit-reverb_01", 0.95),
    (7.14, "impact_boom-bass_01", 0.95),       # POV
    (11.62, "impact_vine-boom_01", 1.0),       # sigaw
    (13.47, "whoosh_soft_01", 0.85),
    (16.77, "whoosh_burst_01", 0.9),
    (WT[18][1] - 0.02, "impact_clap_01", 0.75),  # WAKE UP MOM 1
    (WT[21][1] - 0.02, "impact_snap_01", 0.9),   # 2
    (WT[24][1] - 0.02, "impact_vine-boom_01", 1.0),  # 3
    (23.47, "whoosh_deep_01", 0.9),            # skull
    (23.7, "impact_hit-reverb_01", 1.0),
]
# mahinang typing sa bawat *action* caption
for c in caps:
    if c["style"] == "action" and c["start"] > 1.0:
        sfx.append((c["start"], "typing_keyboard_01", 0.35))
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

# MUSIC: hype funk (mas masigla), drop sa POV (7.17), mas malakas kaysa dati
lib = {s["file"]: s for s in P._library()}
song = dict(lib["background-music/03_hype_funk-chaos_97bpm.mp3"], loop=True)
m = {"file": song["file"], "loop": True, "volume": round(min(10 ** ((-19.0 - song["lufs"]) / 20), 1.0), 3),
     "duck": 0.45, "name": song["name"]}
m.update(P._placement(song, 7.167))
p["music"] = m

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", m, len(p["sfx"]), "sfx")
