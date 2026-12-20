"""Robot_Pushups: hook (0-1.5) + rewind (1.5-2.0) + kwento (cut source). Music: fight phonk, drop sa HE GAVE UP."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Robot_Pushups/edit.json"
p = json.loads(wp.read_text())
O = 0.0
words = json.loads(Path("/tmp/claude-0/s/821681030344/scratchpad/v16610/words_cut.json").read_text())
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


def big(text, s, e, color, emoji=None, size=1.35, y=0.64):
    return speech(s, e, [[W(text, s, e, color)]], y=y, size=size, emoji=emoji, emoji_at=s if emoji else None)


caps = [
    # ---------- HOOK
    speech(0.0, 1.5, [[W("SPEED", 0.0, 1.5), W("VS", 0.1, 1.5, "red")],
                      [W("A", 0.2, 1.5), W("ROBOT", 0.28, 1.5, "cyan")],
                      [W("PUSH-UP", 0.4, 1.5, "yellow"), W("BATTLE", 0.52, 1.5, "yellow")]],
           y=0.58, size=1.15, emoji="💪", emoji_at=0.7),
    action("30 SECONDS EARLIER", 1.5, 2.0, "white", y=0.5, type_dur=0.22),
    # ---------- kwento
    speech(WT[0][1], WT[2][2], [[wd(0, text="PUSH-UP"), wd(2)]], y=0.64),
    speech(WT[3][1], 3.62, [[wd(3), wd(4), wd(5, "cyan")]], y=0.64, emoji="👀", emoji_at=WT[5][1]),
    speech(WT[6][1], 4.55, [[wd(6, "green"), wd(7, "green")]], y=0.64, size=1.15, emoji="🔥", emoji_at=WT[6][1]),
    big("ONE", WT[8][1], 5.15, "white"),
    big("TWO", WT[9][1], 6.65, "yellow"),
    big("THREE", WT[10][1], 7.9, "orange"),
    action("ROBOT ISN'T EVEN TIRED", 7.95, 9.0, "cyan", y=0.27, emoji="🥶"),
    big("FOUR", WT[11][1], 9.98, "red"),
    big("FIVE", WT[12][1], 10.68, "green", emoji="😤"),
    speech(WT[13][1], WT[20][2] + 0.25, [[wd(13), wd(14, "red"), wd(15)], [wd(16), wd(17), wd(18), wd(19), wd(20, "yellow")]], y=0.64),
    speech(WT[21][1], 13.18, [[wd(21), wd(22, "red")]], y=0.64, size=1.25, emoji="🤡", emoji_at=WT[22][1]),
    speech(WT[23][1], 14.95, [[wd(23), wd(24), wd(25)], [wd(26, "yellow"), wd(27, "yellow")]], y=0.64),
    action("SPEED REFUSES TO LOSE", 15.05, 17.15, "orange", y=0.27, emoji="😤"),
    action("WAIT FOR IT", 17.2, 19.25, "red", y=0.27, emoji="👀"),
    big("OH!", WT[28][1], 20.0, "white", size=1.3),
    action("THE ROBOT QUIT", 19.32, 20.65, "green", y=0.27, emoji="😳"),
    speech(WT[29][1], 21.72, [[wd(29), wd(30, "green"), wd(31, "green")]], y=0.64, size=1.25, emoji="🤣", emoji_at=WT[30][1]),
    speech(WT[32][1], 22.95, [[wd(32), wd(33), wd(34, "yellow")]], y=0.64, size=1.15, emoji="💪", emoji_at=WT[34][1]),
    action("HUMAN 1 - 0 ROBOT", 23.0, 25.15, "green", y=0.64, emoji="🏆"),
]
p["captions"] = caps
p["emojis"] = []

p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 1.5, "type": "glitch", "duration": 0.35, "zoom": False},
    {"time": 2.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 3.67, "type": "white", "duration": 0.15, "zoom": True},
    {"time": WT[12][1], "type": "white", "duration": 0.15, "zoom": True},
    {"time": WT[22][1], "type": "red", "duration": 0.22, "zoom": False},
    {"time": 15.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 19.3, "type": "bw", "duration": 0.35, "zoom": False},
    {"time": WT[29][1], "type": "white", "duration": 0.2, "zoom": True},
    {"time": 21.7, "type": "white", "duration": 0.15, "zoom": True},
]
p["tints"] = [{"start": 1.5, "end": 2.0, "color": "cyan", "strength": 0.35}]

robot = [(3.75, 0.42, 0.55), (4.3, 0.42, 0.55), (5.6, 0.39, 0.53), (7.0, 0.34, 0.45), (7.5, 0.34, 0.45)]
speed = [(3.75, 0.65, 0.52), (4.3, 0.65, 0.52), (5.6, 0.73, 0.58), (7.0, 0.72, 0.53), (7.5, 0.72, 0.53)]
def tag(text, kf, color, s, e):
    return {"start": s, "end": e, "text": text, "x": kf[0][1], "y": kf[0][2] - 0.04, "color": color,
            "keyframes": [{"t": t, "x": x, "y": y - 0.04} for t, x, y in kf]}
p["nameTags"] = [tag("ROBOT", robot, "cyan", 3.75, 7.5), tag("SPEED", speed, "red", 3.85, 7.5)]
p["circles"] = [{"start": WT[29][1], "end": 21.7, "keyframes": [{"t": WT[29][1], "x": 0.7, "y": 0.6}],
                 "size": 0.16, "color": "green"}]
p["arrows"] = []
p["zooms"] = [
    {"start": 0.0, "end": 1.48, "scale": 1.15, "x": 0.65, "y": 0.4},
    {"start": WT[8][1], "end": 5.15, "scale": 1.05, "x": 0.6, "y": 0.55},
    {"start": WT[10][1], "end": 7.9, "scale": 1.08, "x": 0.6, "y": 0.55},
    {"start": WT[21][1], "end": 13.18, "scale": 1.12, "x": 0.45, "y": 0.4},
    {"start": WT[29][1], "end": 21.7, "scale": 1.2, "x": 0.68, "y": 0.58},
    {"start": WT[32][1], "end": 22.95, "scale": 1.1, "x": 0.7, "y": 0.45},
]
p["ending"] = {"start": 25.2, "text": "*BRO BROKE THE ROBOT*", "emoji": "", "color": "#FF5A1F",
               "style": "skull", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (0.0, "impact_boom-bass_01", 1.0), (0.02, "whoosh_burst_01", 0.6),
    (0.62, "whoosh_reverse_01", 0.7),
    (1.5, "glitch_static_01", 0.85), (1.52, "glitch_digital-stutter_01", 0.6),
    (1.98, "impact_snap_01", 0.9),
    (3.65, "whoosh_soft_01", 0.8), (WT[6][1], "impact_clap_01", 0.8),
    (WT[8][1] - 0.02, "pop_stab_01", 0.9), (WT[9][1] - 0.02, "pop_stab_01", 0.9),
    (WT[10][1] - 0.02, "pop_stab_01", 0.9), (WT[11][1] - 0.02, "pop_stab_01", 0.95),
    (WT[12][1] - 0.02, "impact_snap_01", 0.95),
    (9.97, "whoosh_burst_01", 0.8),
    (WT[22][1] - 0.02, "buzzer_wrong_01", 0.75),
    (13.18, "whoosh_soft_01", 0.8), (14.97, "whoosh_burst_01", 0.85),
    (17.4, "riser_noise-build_01", 0.75),
    (19.28, "impact_vine-boom_01", 1.0),
    (WT[29][1] - 0.02, "impact_boom-bass_01", 1.0),
    (21.68, "whoosh_burst_01", 0.85),
    (23.0, "ding_horn-sting_01", 0.75),
    (25.05, "whoosh_deep_01", 0.9), (25.3, "impact_hit-reverb_01", 1.0),
]
for c in caps:
    if c["style"] == "action" and c["start"] > 2.5:
        sfx.append((c["start"], "typing_keyboard_01", 0.35))
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

lib = {s["file"]: s for s in P._library()}
song = dict(lib["background-music/04_fight_hard-phonk_136bpm.mp3"], loop=True)
m = {"file": song["file"], "loop": True, "volume": round(min(10 ** ((-19.0 - song["lufs"]) / 20), 1.0), 3),
     "duck": 0.45, "name": song["name"]}
m.update(P._placement(song, WT[29][1]))
p["music"] = m

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", m, len(p["sfx"]), "sfx")
