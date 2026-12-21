"""Samurai Part 2: "I'M A SAMURAI!" (clip #05). Tracked 9:16 + AI upscale.
Hook + rewind + kwento + instant replay. Music: AURA (hyper slowed) phonk, inayos para tumama ang drop sa hiwa."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Samurai_Part2/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Samurai_Part2.segs.json").read_text())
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



import subprocess  # noqa: E402
CUT = T(10, 74.9)
RCUT = T(11, 74.9)
caps = [
    # ---------- HOOK
    action("PART 2", 0.05, 2.15, "cyan", y=0.27, size=1.2, type_dur=0.15),
    say("I'M A / SAMURAI!", T(0, 85.3), T(0, 86.4), END(0) - 0.03, {"SAMURAI!": "yellow"}, size=1.35,
        emoji="⚔️", emoji_at=T(0, 86.1)),
    action("1 MINUTE EARLIER", SEGS[1]["out"], END(1), "white", y=0.5, type_dur=0.2),
    # ---------- kwento
    action("SPEED'S TURN NOW", SEGS[2]["out"] + 0.05, END(2), "yellow", emoji="😳"),
    say("IT'S A / CHALLENGE", T(2, 1.1), T(2, 2.4), T(2, 3.1), {"CHALLENGE": "yellow"}),
    say("IT'S YOUR / CHALLENGE", T(2, 3.2), T(2, 4.0), END(2), {"YOUR": "red", "CHALLENGE": "yellow"}),
    say("FEEL YOUR / EMOTIONS", T(3, 39.1), T(3, 39.8), END(3), {"EMOTIONS": "magenta"}),
    action("DRAWS THE SWORD", SEGS[4]["out"] + 0.05, END(4), "cyan", emoji="🗡️"),
    action("HOLD STILL SENSEI", SEGS[5]["out"] + 0.05, END(5), "red", emoji="😬"),
    say("EVERY ANIME / I'VE WATCHED / GROWING UP", T(6, 62.8), T(6, 64.4), END(6), {"ANIME": "yellow"}, y=0.56),
    action("IN JAPANESE", SEGS[7]["out"] + 0.05, END(9), "cyan", emoji="🏯"),
    say("I GREW UP / WITH ONE PIECE", T(7, 65.3), T(7, 67.0), END(7), {"ONE": "yellow", "PIECE": "yellow"}),
    say("JAPAN IS MY / DREAM COUNTRY", T(8, 67.9), T(8, 70.3), END(8), {"JAPAN": "red", "DREAM": "magenta"},
        emoji="🥹", emoji_at=T(8, 69.6)),
    say("I AM / SPEED", T(9, 72.0), T(9, 73.3), END(9), {"SPEED": "yellow"}, size=1.3),
    action("WAIT FOR IT", SEGS[10]["out"], CUT - 0.03, "red", emoji="👀"),
    action("SLICED", CUT, END(10), "green", size=1.35, type_dur=0.15),
    action("INSTANT REPLAY", SEGS[11]["out"], END(11) - 0.05, "cyan", type_dur=0.3),
    action("FIRST TRY", RCUT, END(11) - 0.05, "green", y=0.62, size=1.3, emoji="🤯", type_dur=0.2),
    action("HE ACTUALLY DID IT", SEGS[12]["out"] + 0.05, T(12, 78.15), "yellow", emoji="😱"),
    say("SENSEI!", T(12, 78.2), T(12, 78.7), END(12), {"SENSEI!": "yellow"}, size=1.4),
    say("ARIGATOU / GOZAIMASU", T(13, 80.2), T(13, 81.1), END(13), {"ARIGATOU": "cyan", "GOZAIMASU": "cyan"},
        emoji="🙇", emoji_at=T(13, 80.6)),
    say("LET'S GO / BRO!", T(14, 82.3), T(14, 83.5), END(14), {"GO": "green"}, size=1.2),
    say("I'M A / SAMURAI!", T(15, 85.3), T(15, 86.4), END(15), {"SAMURAI!": "yellow"}, size=1.45,
        emoji="⚔️", emoji_at=T(15, 86.1)),
]
p["captions"] = caps
p["emojis"] = []

cuts = [SEGS[i]["out"] for i in range(2, len(SEGS))]
p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.35, "zoom": False},
    {"time": CUT, "type": "white", "duration": 0.25, "zoom": True},
    {"time": SEGS[11]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": RCUT, "type": "white", "duration": 0.3, "zoom": True},
    {"time": T(12, 78.2), "type": "red", "duration": 0.2, "zoom": True},
    {"time": T(15, 86.1), "type": "white", "duration": 0.25, "zoom": True},
]
for c in cuts:
    if c != SEGS[11]["out"] and all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.1, "zoom": True})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[1]["out"], "end": END(1), "color": "cyan", "strength": 0.35},
    {"start": SEGS[10]["out"], "end": CUT, "color": "red", "strength": 0.18},
    {"start": SEGS[11]["out"], "end": END(11), "color": "cyan", "strength": 0.25},
    {"start": T(12, 78.2), "end": T(12, 78.8), "color": "red", "strength": 0.25},
    {"start": T(15, 86.1), "end": END(15), "color": "yellow", "strength": 0.18},
]
p["circles"], p["arrows"] = [], []
p["nameTags"] = [{"start": SEGS[3]["out"] + 0.05, "end": END(3), "text": "SENSEI", "x": 0.5, "y": 0.24, "color": "cyan"}]
p["zooms"] = [
    {"start": 0.0, "end": END(0), "scale": 1.15, "x": 0.5, "y": 0.3},
    {"start": SEGS[3]["out"], "end": END(3), "scale": 1.1, "x": 0.5, "y": 0.3},
    {"start": SEGS[8]["out"], "end": END(8), "scale": 1.1, "x": 0.5, "y": 0.35},
    {"start": SEGS[9]["out"], "end": END(9), "scale": 1.18, "x": 0.5, "y": 0.35},
    {"start": SEGS[10]["out"], "end": CUT - 0.02, "scale": 1.1, "x": 0.5, "y": 0.45},
    {"start": SEGS[11]["out"], "end": END(11), "scale": 1.15, "x": 0.5, "y": 0.4},
    {"start": T(12, 78.0), "end": END(12), "scale": 1.15, "x": 0.5, "y": 0.3},
    {"start": SEGS[14]["out"], "end": END(14), "scale": 1.15, "x": 0.5, "y": 0.3},
    {"start": T(15, 85.9), "end": END(15), "scale": 1.2, "x": 0.5, "y": 0.3},
]
p["ending"] = {"start": END(15) + 0.02, "text": "*SAMURAI SPEED*", "emoji": "", "color": "#FF5A1F",
               "style": "skull", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (0.0, "impact_boom-bass_01", 1.0), (0.02, "whoosh_burst_01", 0.6),
    (T(0, 86.1), "impact_hit-reverb_01", 0.8),
    (SEGS[1]["out"] - 0.15, "whoosh_reverse_01", 0.7),
    (SEGS[1]["out"], "glitch_static_01", 0.85), (SEGS[1]["out"] + 0.02, "glitch_digital-stutter_01", 0.6),
    (SEGS[2]["out"] - 0.02, "impact_snap_01", 0.9),
    (T(2, 3.5), "impact_clap_01", 0.7),
    (SEGS[4]["out"] + 0.1, "whoosh_laser-sweep_01", 0.7),
    (T(8, 69.6), "pop_boop_01", 0.7),
    (T(9, 72.6), "impact_vine-boom_01", 0.85),
    (SEGS[10]["out"], "riser_noise-build_01", 0.7), (SEGS[10]["out"], "drone_bass-hum_01", 0.4),
    (CUT - 0.12, "whoosh_laser-sweep_01", 0.9), (CUT, "impact_crash_01", 1.0),
    (SEGS[11]["out"], "glitch_stutter-hit_01", 0.8),
    (RCUT - 0.15, "whoosh_laser-sweep_01", 0.9), (RCUT, "impact_boom-bass_01", 1.0),
    (SEGS[12]["out"] - 0.02, "whoosh_burst_01", 0.8),
    (T(12, 78.2), "impact_vine-boom_01", 0.9),
    (T(13, 80.6), "ding_horn-sting_01", 0.6),
    (T(14, 82.3), "impact_clap_01", 0.8),
    (SEGS[15]["out"] - 0.02, "whoosh_burst_01", 0.8), (T(15, 86.1), "impact_boom-bass_01", 1.0),
    (END(15) - 0.15, "whoosh_deep_01", 0.9), (END(15) + 0.2, "impact_hit-reverb_01", 1.0),
]
for c in cuts:
    if all(abs(c - t) > 0.3 for t, _, _ in sfx):
        sfx.append((c - 0.05, "whoosh_soft_01", 0.55))
for c in caps:
    if c["style"] == "action" and c["start"] > 2.8 and c["lines"][0][0]["text"] not in ("*SLICED*", "*FIRST"):
        sfx.append((c["start"], "typing_keyboard_01", 0.35))
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

# ---------- MUSIC: AURA (hyper slowed). 16 s lang ang kanta, kaya inayos:
# [A: build->drop, pambungad] + [B: buong kanta, tumatama ang drop sa hiwa] + [C: drop section ulit hanggang dulo]
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/02_aura_phonk-hyper-slowed_102bpm.mp3"]
src, drop, dur = ROOT / song["file"], song["drop"], song["duration"]
b0 = CUT - drop
pieces = [(dur - b0, dur), (0, dur)]
t = b0 + dur
while t < p["duration"] + 1:
    pieces.append((drop, dur)); t += dur - drop
mixf = ROOT / "results/Samurai_Part2_music.m4a"
fc = "".join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[p{i}];" for i, (a, b) in enumerate(pieces))
fc += "".join(f"[p{i}]" for i in range(len(pieces))) + f"concat=n={len(pieces)}:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-filter_complex", fc, "-map", "[o]",
                "-c:a", "aac", "-b:a", "192k", str(mixf)], check=True)
p["music"] = {"file": "results/Samurai_Part2_music.m4a", "loop": False, "start": 0.0,
              "volume": round(min(10 ** ((-19.0 - song["lufs"]) / 20), 1.0), 3), "duck": 0.45, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", p["music"], len(p["sfx"]), "sfx", len(caps), "captions", "CUT", CUT, "dur", p["duration"])
