"""Samurai_Safety_Sword v2: full 9:16 na crop na sumusunod sa tao bawat cut (walang blur).
Hook (0-1.9) + rewind + kwento + instant replay. Lahat ng oras ay galing sa source clip (T(seg, src))."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Samurai_Safety_Sword/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Samurai_Safety_Sword.segs.json").read_text())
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


CUT = T(12, 130.3)
RCUT = T(13, 130.3)
HELL = T(14, 140.0)
caps = [
    # ---------- HOOK
    say("SAMURAI CUT THIS / WITH A / SAFETY SWORD", 0.0, 0.7, 1.88, {"SAFETY": "yellow", "SWORD": "yellow"},
        y=0.6, size=1.15, emoji="😱", emoji_at=0.75),
    action("2 MINUTES EARLIER", 1.9, 2.4, "white", y=0.5, type_dur=0.22),
    # ---------- kwento
    action("REAL SAMURAI SENSEI", SEGS[2]["out"] + 0.05, END(2), "cyan", emoji="🫡"),
    say("I WANT TO SHOW / YOU HOW TO CUT", T(2, 2.98), T(2, 4.3), END(2), {"CUT": "yellow"}),
    say("DO YOU WANT / TO HOLD THE / DAIKON?", T(3, 20.5), T(3, 22.0), END(3), {"DAIKON?": "green"},
        emoji="👀", emoji_at=T(3, 21.6)),
    say("IT'S A / SAFETY SWORD", T(4, 25.62), T(4, 27.6), END(4), {"SAFETY": "yellow", "SWORD": "yellow"}),
    action("IT'S NOT EVEN SHARP", T(4, 26.3), END(4), "red", emoji="🤔"),
    say("IF YOU USE / YOUR SOUL", T(5, 48.22), T(5, 49.0), T(5, 50.0), {"SOUL": "magenta"}),
    say("AND YOUR / FEELINGS", T(5, 50.0), T(5, 50.7), T(5, 51.15), {"FEELINGS": "magenta"}),
    say("YOU WILL BE ABLE / TO CUT THIS", T(5, 51.22), T(5, 52.2), END(5), {"CUT": "green"}),
    say("YOU CANNOT / GIVE UP", T(6, 56.72), T(6, 57.5), T(6, 57.85), {"CANNOT": "red"}, size=1.15),
    say("YOU CANNOT / GIVE UP", T(6, 57.92), T(6, 58.5), END(6), {"CANNOT": "red"}, size=1.3),
    say("I GOT YOU / SENSEI", T(7, 66.0), T(7, 66.5), T(7, 66.75), {"SENSEI": "yellow"}, emoji="🫡", emoji_at=T(7, 66.4)),
    say("DON'T WORRY", T(7, 66.8), T(7, 67.1), END(7)),
    say("SHOULDN'T WE BE / CUTTING A ROCK?", T(8, 87.0), T(8, 88.4), END(8), {"ROCK?": "yellow"},
        emoji="🤔", emoji_at=T(8, 88.2)),
    say("ISHI!", T(9, 92.3), T(9, 92.6), T(9, 92.95), {"ISHI!": "cyan"}, size=1.35),
    say("A ROCK?", T(9, 93.0), T(9, 93.5), END(9), {"ROCK?": "yellow"}, size=1.25),
    say("THIS IS / A ROCK", T(10, 96.2), T(10, 97.0), END(10), {"ROCK": "yellow"}, emoji="😂", emoji_at=T(10, 96.9)),
    say("HOLD IT", T(11, 120.4), T(11, 120.9), END(11), {"HOLD": "red", "IT": "red"}, size=1.25),
    action("WAIT FOR IT", SEGS[12]["out"], CUT - 0.03, "red", emoji="👀"),
    action("SLICED", CUT, END(12), "green", size=1.35, type_dur=0.15),
    action("INSTANT REPLAY", SEGS[13]["out"], END(13) - 0.05, "cyan", type_dur=0.3),
    action("CLEAN CUT", RCUT, END(13) - 0.05, "green", y=0.62, size=1.25, emoji="🤯", type_dur=0.2),
    action("WITH A SAFETY SWORD", SEGS[14]["out"] + 0.05, HELL - 0.1, "yellow", emoji="💀"),
    say("WHAT THE / HELL?", HELL, T(14, 140.5), END(14), {"HELL?": "red"}, size=1.35, emoji="😱", emoji_at=T(14, 140.36)),
    say("SENSEI!", T(15, 142.2), T(15, 142.5), END(15), {"SENSEI!": "yellow"}, size=1.4),
    say("THAT WAS / AMAZING", T(16, 145.4), T(16, 146.0), END(16), {"AMAZING": "green"}, emoji="🔥", emoji_at=T(16, 145.85)),
    say("SUGOI!", T(17, 148.96), T(17, 149.3), END(17), {"SUGOI!": "magenta"}, size=1.4, emoji="🤩", emoji_at=T(17, 148.96)),
]
p["captions"] = caps
p["emojis"] = []

cuts = [SEGS[i]["out"] for i in range(2, len(SEGS))]
p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 1.9, "type": "glitch", "duration": 0.35, "zoom": False},
    {"time": CUT, "type": "white", "duration": 0.25, "zoom": True},
    {"time": SEGS[13]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": RCUT, "type": "white", "duration": 0.3, "zoom": True},
    {"time": HELL, "type": "red", "duration": 0.22, "zoom": True},
]
# mabilis na white flash sa bawat jump cut (gaya ng references)
for c in cuts:
    if c not in (SEGS[13]["out"],) and all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.1, "zoom": True})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": 1.9, "end": 2.4, "color": "cyan", "strength": 0.35},
    {"start": SEGS[12]["out"], "end": CUT, "color": "red", "strength": 0.18},
    {"start": SEGS[13]["out"], "end": END(13), "color": "cyan", "strength": 0.25},
    {"start": HELL, "end": HELL + 0.6, "color": "red", "strength": 0.3},
    {"start": T(17, 148.96), "end": END(17), "color": "magenta", "strength": 0.22},
]
p["circles"], p["arrows"] = [], []
p["nameTags"] = [{"start": SEGS[2]["out"] + 0.1, "end": END(2), "text": "SENSEI", "x": 0.5, "y": 0.28, "color": "cyan"}]
# punch-in zooms: salitan para may galaw kahit nakatayo lang ang tao
p["zooms"] = [
    {"start": 0.0, "end": 1.88, "scale": 1.15, "x": 0.5, "y": 0.3},
    {"start": T(5, 50.0), "end": END(5), "scale": 1.1, "x": 0.5, "y": 0.3},
    {"start": T(6, 57.92), "end": END(6), "scale": 1.15, "x": 0.5, "y": 0.3},
    {"start": T(9, 92.3), "end": END(9), "scale": 1.12, "x": 0.5, "y": 0.3},
    {"start": SEGS[12]["out"], "end": CUT - 0.02, "scale": 1.1, "x": 0.5, "y": 0.45},
    {"start": SEGS[13]["out"], "end": END(13), "scale": 1.15, "x": 0.5, "y": 0.4},
    {"start": HELL - 0.4, "end": END(14), "scale": 1.2, "x": 0.5, "y": 0.25},
    {"start": T(15, 142.2), "end": END(15), "scale": 1.12, "x": 0.5, "y": 0.3},
]
p["ending"] = {"start": END(17) + 0.02, "text": "*SAFETY SWORD???*", "emoji": "", "color": "#FF5A1F",
               "style": "skull", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (0.0, "impact_boom-bass_01", 1.0), (0.02, "whoosh_burst_01", 0.6),
    (1.3, "whoosh_reverse_01", 0.7),
    (1.9, "glitch_static_01", 0.85), (1.92, "glitch_digital-stutter_01", 0.6),
    (SEGS[2]["out"] - 0.02, "impact_snap_01", 0.9),
    (T(4, 26.06), "pop_blip_01", 0.8),
    (T(6, 56.72), "impact_clap_01", 0.8), (T(6, 57.92), "impact_clap_01", 0.9),
    (T(8, 88.2), "pop_boop_01", 0.8),
    (T(9, 92.3), "impact_snap_01", 0.85),
    (T(10, 96.9), "impact_vine-boom_01", 0.9),
    (SEGS[11]["out"] - 0.02, "whoosh_soft_01", 0.7),
    (SEGS[11]["out"] + 0.2, "riser_noise-build_01", 0.8), (SEGS[12]["out"], "drone_bass-hum_01", 0.45),
    (CUT - 0.12, "whoosh_laser-sweep_01", 0.9), (CUT, "impact_crash_01", 1.0),
    (SEGS[13]["out"], "glitch_stutter-hit_01", 0.8),
    (RCUT - 0.15, "whoosh_laser-sweep_01", 0.9), (RCUT, "impact_boom-bass_01", 1.0),
    (SEGS[14]["out"] - 0.02, "whoosh_burst_01", 0.85),
    (HELL - 0.02, "impact_vine-boom_01", 1.0),
    (SEGS[15]["out"] - 0.02, "whoosh_burst_01", 0.7), (T(15, 142.2), "impact_hit-reverb_01", 0.9),
    (T(17, 148.96), "ding_horn-sting_01", 0.75),
    (END(17) - 0.15, "whoosh_deep_01", 0.9), (END(17) + 0.2, "impact_hit-reverb_01", 1.0),
]
# mahinang whoosh sa ibang jump cut
for c in cuts:
    if all(abs(c - t) > 0.3 for t, _, _ in sfx):
        sfx.append((c - 0.05, "whoosh_soft_01", 0.55))
for c in caps:
    if c["style"] == "action" and 2.4 < c["start"] and c["lines"][0][0]["text"] not in ("*SLICED*", "*CLEAN"):
        sfx.append((c["start"], "typing_keyboard_01", 0.35))
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

lib = {s["file"]: s for s in P._library()}
song = dict(lib["background-music/04_fight_hard-phonk_136bpm.mp3"], loop=True)
m = {"file": song["file"], "loop": True, "volume": round(min(10 ** ((-19.0 - song["lufs"]) / 20), 1.0), 3),
     "duck": 0.45, "name": song["name"]}
m.update(P._placement(song, CUT))
p["music"] = m

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", m, len(p["sfx"]), "sfx", len(caps), "captions", "CUT", CUT, "dur", p["duration"])
