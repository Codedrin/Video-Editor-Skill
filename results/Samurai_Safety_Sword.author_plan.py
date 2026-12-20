"""Samurai_Safety_Sword: hook (0-1.9) + rewind (1.9-2.4) + kwento + instant replay (34.1-37.8).
Source 640x360 (blur fit): video band y 0.34-0.66, action captions sa taas (0.25), speech sa baba (0.76),
watermark sa loob ng band (0.62)."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Samurai_Safety_Sword/edit.json"
p = json.loads(wp.read_text())
p["watermarkY"] = 0.62
SY = 0.745  # speech y


def W(text, s, e, color="white"):
    return {"text": text, "start": round(s, 3), "end": round(e, 3), "color": color}


def ln(text, s, e, colors=None, end=None):
    """Isang linya: hatiin nang pantay ang oras ng mga salita sa [s, e]."""
    colors = colors or {}
    ws = text.split()
    step = (e - s) / len(ws)
    return [W(w, s + i * step, end or e, colors.get(w, "white")) for i, w in enumerate(ws)]


def speech(start, end, lines, y=SY, size=None, emoji=None, emoji_at=None):
    c = {"start": start, "end": end, "y": y, "style": "normal", "lines": lines}
    if size:
        c["size"] = size
    if emoji:
        c["emoji"] = emoji
        c["emojiAt"] = emoji_at if emoji_at is not None else start
    return c


def say(text, s, e, end, colors=None, **kw):
    """Speech caption na hanggang 2 linya (hati sa '/')."""
    parts = [x.strip() for x in text.split("/")]
    n = sum(len(x.split()) for x in parts)
    step = (e - s) / n
    lines, k = [], 0
    for part in parts:
        ws = part.split()
        lines.append([W(w, s + (k + i) * step, end, (colors or {}).get(w, "white")) for i, w in enumerate(ws)])
        k += len(ws)
    return speech(s, end, lines, **kw)


def action(text, start, end, color, y=0.25, size=None, emoji=None, type_dur=None):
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


CUT, REPLAY_CUT = 32.9, 35.81
caps = [
    # ---------- HOOK (taas, sa blur)
    speech(0.0, 1.88, [[W("SAMURAI", 0.0, 1.88), W("CUT", 0.12, 1.88)],
                       [W("THIS", 0.24, 1.88), W("WITH", 0.34, 1.88), W("A", 0.42, 1.88)],
                       [W("SAFETY", 0.52, 1.88, "yellow"), W("SWORD", 0.64, 1.88, "yellow")]],
           y=0.19, size=1.12, emoji="😱", emoji_at=0.75),
    action("2 MINUTES EARLIER", 1.9, 2.4, "white", y=0.5, type_dur=0.22),
    # ---------- kwento
    say("I WANT TO SHOW / YOU HOW TO / CUT WITH THE SWORD", 2.48, 4.9, 5.15, {"CUT": "yellow", "SWORD": "yellow"}),
    action("REAL SAMURAI SENSEI", 2.5, 5.15, "cyan", emoji="🫡"),
    say("DO YOU WANT / TO HOLD THE / DAIKON?", 5.34, 6.96, 7.1, {"DAIKON?": "green"}, emoji="👀", emoji_at=6.5),
    say("IT'S A SAFETY SWORD", 7.32, 9.3, 10.3, {"SAFETY": "yellow", "SWORD": "yellow"}),
    action("IT'S NOT EVEN SHARP", 7.4, 11.15, "red", emoji="🤔"),
    say("SAFETY SWORD", 10.42, 11.06, 11.25, {"SAFETY": "yellow", "SWORD": "yellow"}),
    say("EVEN IF THE KATANA / IS NOT USED / TO CUT", 11.44, 14.0, 14.08, {"KATANA": "cyan", "NOT": "red"}),
    say("IF YOU USE / YOUR SOUL AND / YOUR FEELINGS", 14.12, 16.94, 17.05, {"SOUL": "magenta", "FEELINGS": "magenta"}),
    say("YOU WILL BE / ABLE TO / CUT THIS", 17.12, 18.3, 18.65, {"CUT": "green"}),
    say("YOU CANNOT GIVE UP", 18.72, 19.7, 19.9, {"CANNOT": "red"}, size=1.12),
    say("YOU CANNOT GIVE UP", 19.94, 20.68, 20.9, {"CANNOT": "red"}, size=1.22),
    say("I GOT YOU SENSEI / DON'T WORRY", 20.96, 22.2, 22.42, {"SENSEI": "yellow"}, emoji="🫡", emoji_at=21.36),
    say("SENSEI SHOULDN'T / WE BE CUTTING / A ROCK?", 22.52, 24.66, 24.95, {"ROCK?": "yellow"}, emoji="🤔", emoji_at=24.38),
    say("ISHI! A ROCK?", 25.06, 26.38, 26.65, {"ISHI!": "cyan", "ROCK?": "yellow"}),
    say("THIS IS A ROCK", 26.84, 27.82, 28.0, {"ROCK": "yellow"}, emoji="😂", emoji_at=27.54),
    say("HOLD IT", 28.41, 28.89, 29.3, {"HOLD": "red", "IT": "red"}, size=1.15),
    action("WAIT FOR IT", 29.0, CUT - 0.05, "red", emoji="👀"),
    action("SLICED", CUT, 34.05, "green", size=1.3, type_dur=0.15),
    action("INSTANT REPLAY", 34.1, 37.75, "cyan", type_dur=0.3),
    action("CLEAN CUT", REPLAY_CUT, 37.75, "green", y=0.76, size=1.2, emoji="🤯", type_dur=0.2),
    action("WITH A SAFETY SWORD", 37.85, 43.3, "yellow", emoji="💀"),
    say("WHAT THE HELL?", 43.9, 44.65, 45.9, {"HELL?": "red"}, size=1.3, emoji="😱", emoji_at=44.27),
    say("SENSEI!", 46.09, 46.5, 46.9, {"SENSEI!": "yellow"}, size=1.35),
    say("THAT WAS AMAZING", 46.98, 47.79, 48.0, {"AMAZING": "green"}, emoji="🔥", emoji_at=47.43),
    say("SUGOI!", 48.17, 48.6, 49.0, {"SUGOI!": "magenta"}, size=1.35, emoji="🤩", emoji_at=48.17),
]
p["captions"] = caps
p["emojis"] = []

p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 1.9, "type": "glitch", "duration": 0.35, "zoom": False},
    {"time": 2.4, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 18.72, "type": "white", "duration": 0.12, "zoom": True},
    {"time": 28.0, "type": "white", "duration": 0.12, "zoom": True},
    {"time": CUT, "type": "white", "duration": 0.25, "zoom": True},
    {"time": 34.1, "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": REPLAY_CUT, "type": "white", "duration": 0.3, "zoom": True},
    {"time": 37.81, "type": "white", "duration": 0.12, "zoom": True},
    {"time": 43.9, "type": "red", "duration": 0.22, "zoom": True},
    {"time": 46.09, "type": "white", "duration": 0.15, "zoom": True},
]
p["tints"] = [
    {"start": 1.9, "end": 2.4, "color": "cyan", "strength": 0.35},       # rewind
    {"start": 29.0, "end": CUT, "color": "red", "strength": 0.18},       # tension
    {"start": 34.1, "end": 37.8, "color": "cyan", "strength": 0.25},     # replay
    {"start": 43.9, "end": 44.5, "color": "red", "strength": 0.3},       # WHAT THE HELL
]
p["circles"], p["nameTags"], p["arrows"] = [], [], []
p["nameTags"] = [{"start": 2.5, "end": 5.1, "text": "SENSEI", "x": 0.22, "y": 0.405, "color": "cyan"}]
p["zooms"] = [
    {"start": 0.0, "end": 1.88, "scale": 1.35, "x": 0.33, "y": 0.47},
    {"start": 22.52, "end": 24.9, "scale": 1.12, "x": 0.4, "y": 0.5},
    {"start": 29.0, "end": CUT - 0.02, "scale": 1.18, "x": 0.5, "y": 0.5},
    {"start": 34.1, "end": 37.78, "scale": 1.32, "x": 0.45, "y": 0.5},
    {"start": 43.4, "end": 45.9, "scale": 1.35, "x": 0.36, "y": 0.47},
]
p["ending"] = {"start": 49.02, "text": "*SAFETY SWORD???*", "emoji": "", "color": "#FF5A1F",
               "style": "skull", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (0.0, "impact_boom-bass_01", 1.0), (0.02, "whoosh_burst_01", 0.6),
    (1.3, "whoosh_reverse_01", 0.7),
    (1.9, "glitch_static_01", 0.85), (1.92, "glitch_digital-stutter_01", 0.6),
    (2.38, "impact_snap_01", 0.9),
    (7.74, "pop_blip_01", 0.8),
    (11.4, "whoosh_soft_01", 0.7),
    (18.7, "impact_clap_01", 0.8), (19.92, "impact_clap_01", 0.9),
    (24.36, "pop_boop_01", 0.8),
    (25.04, "impact_snap_01", 0.8),
    (27.52, "impact_vine-boom_01", 0.9),
    (27.98, "whoosh_soft_01", 0.7),
    (28.9, "riser_noise-build_01", 0.8), (29.0, "drone_bass-hum_01", 0.45),
    (CUT - 0.12, "whoosh_laser-sweep_01", 0.9), (CUT, "impact_crash_01", 1.0),
    (34.1, "glitch_stutter-hit_01", 0.8),
    (REPLAY_CUT - 0.15, "whoosh_laser-sweep_01", 0.9), (REPLAY_CUT, "impact_boom-bass_01", 1.0),
    (37.79, "whoosh_burst_01", 0.85),
    (43.88, "impact_vine-boom_01", 1.0),
    (46.07, "impact_hit-reverb_01", 0.9),
    (48.15, "ding_horn-sting_01", 0.75),
    (48.85, "whoosh_deep_01", 0.9), (49.2, "impact_hit-reverb_01", 1.0),
]
for c in caps:
    if c["style"] == "action" and 2.4 < c["start"] and c["lines"][0][0]["text"] not in ("*SLICED*", "*CLEAN"):
        sfx.append((c["start"], "typing_keyboard_01", 0.35))
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

# MUSIC: cool chill na may bass drop, drop sa mismong hiwa
lib = {s["file"]: s for s in P._library()}
song = dict(lib["background-music/06_flex_cool-chill_94bpm.mp3"], loop=True)
m = {"file": song["file"], "loop": True, "volume": round(min(10 ** ((-19.0 - song["lufs"]) / 20), 1.0), 3),
     "duck": 0.45, "name": song["name"]}
m.update(P._placement(song, CUT))
p["music"] = m

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", m, len(p["sfx"]), "sfx", len(caps), "captions")
