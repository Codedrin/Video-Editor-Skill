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
CUT = T(9, 74.9)
RCUT = T(10, 74.9)
caps = [
    # ---------- HOOK: ang hiwa sa slow-mo
    action("PART 2", 0.05, END(0) - 0.03, "cyan", y=0.08, size=1.1, type_dur=0.12),
    say("HE SLICED IT / FIRST TRY", 0.05, 0.8, END(0) - 0.03, {"SLICED": "yellow", "FIRST": "green", "TRY": "green"},
        size=1.25, y=0.58, emoji="😱", emoji_at=0.95),
    action("1 MINUTE EARLIER", SEGS[1]["out"], END(1), "white", y=0.5, type_dur=0.2),
    # ---------- kwento
    action("SPEED'S TURN NOW", SEGS[2]["out"] + 0.03, END(2), "yellow", emoji="😳", type_dur=0.3),
    say("IT'S YOUR / CHALLENGE", T(2, 3.2), T(2, 4.0), END(2), {"YOUR": "red", "CHALLENGE": "yellow"}),
    say("FEEL YOUR / EMOTIONS", T(3, 39.1), T(3, 39.8), END(3), {"EMOTIONS": "magenta"}),
    action("DRAWS THE SWORD", SEGS[4]["out"] + 0.03, END(4), "cyan", emoji="🗡️", type_dur=0.35),
    say("EVERY ANIME / I'VE WATCHED / GROWING UP", T(5, 62.8), T(5, 64.4), END(5), {"ANIME": "yellow"}, y=0.58),
    action("IN JAPANESE", SEGS[6]["out"] + 0.03, END(8), "cyan", y=0.1, emoji="🏯", type_dur=0.3),
    say("I GREW UP / WITH ONE PIECE", T(6, 65.3), T(6, 67.0), END(6), {"ONE": "yellow", "PIECE": "yellow"}),
    say("JAPAN IS MY / DREAM COUNTRY", T(7, 67.9), T(7, 70.3), END(7), {"JAPAN": "red", "DREAM": "magenta"},
        emoji="🥹", emoji_at=T(7, 69.6)),
    say("I AM / SPEED", T(8, 72.0), T(8, 73.3), END(8), {"SPEED": "yellow"}, size=1.45),
    action("WAIT FOR IT", SEGS[9]["out"], CUT - 0.03, "red", emoji="👀", type_dur=0.3),
    action("SLICED", CUT, END(9), "green", size=1.4, type_dur=0.12),
    action("INSTANT REPLAY", SEGS[10]["out"], END(10) - 0.05, "cyan", type_dur=0.3),
    action("FIRST TRY", RCUT, END(10) - 0.05, "green", y=0.62, size=1.35, emoji="🤯", type_dur=0.2),
    action("HE ACTUALLY DID IT", SEGS[11]["out"] + 0.03, T(11, 78.15), "yellow", emoji="😱", type_dur=0.35),
    say("SENSEI!", T(11, 78.2), T(11, 78.6), END(11), {"SENSEI!": "yellow"}, size=1.45),
    say("I'M A / SAMURAI!", T(12, 85.3), T(12, 86.4), END(12), {"SAMURAI!": "yellow"}, size=1.45,
        emoji="⚔️", emoji_at=T(12, 86.1)),
]
p["captions"] = caps
p["emojis"] = []

cuts = [SEGS[i]["out"] for i in range(2, len(SEGS))]
p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": T(0, 75.0), "type": "white", "duration": 0.2, "zoom": True},
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.35, "zoom": False},
    {"time": CUT, "type": "white", "duration": 0.25, "zoom": True},
    {"time": SEGS[10]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": RCUT, "type": "white", "duration": 0.3, "zoom": True},
    {"time": T(11, 78.2), "type": "red", "duration": 0.2, "zoom": True},
    {"time": T(12, 86.1), "type": "white", "duration": 0.2, "zoom": True},
]
for c in cuts:
    if c != SEGS[10]["out"] and all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.08, "zoom": True})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[1]["out"], "end": END(1), "color": "cyan", "strength": 0.35},
    {"start": SEGS[9]["out"], "end": CUT, "color": "red", "strength": 0.18},
    {"start": SEGS[10]["out"], "end": END(10), "color": "cyan", "strength": 0.22},
    {"start": T(11, 78.2), "end": T(11, 78.8), "color": "red", "strength": 0.25},
    {"start": T(12, 86.1), "end": END(12), "color": "yellow", "strength": 0.15},
]
p["circles"], p["arrows"] = [], []
p["nameTags"] = [{"start": SEGS[3]["out"] + 0.05, "end": END(3), "text": "SENSEI", "x": 0.5, "y": 0.22, "color": "cyan"}]
# mabagal na push-in sa close-ups para laging may galaw
p["zooms"] = [
    {"start": 0.0, "end": END(0), "scale": 1.12, "x": 0.5, "y": 0.45},
    {"start": SEGS[2]["out"], "end": END(2), "scale": 1.08, "x": 0.5, "y": 0.35},
    {"start": SEGS[5]["out"], "end": END(5), "scale": 1.1, "x": 0.5, "y": 0.35},
    {"start": SEGS[7]["out"], "end": END(7), "scale": 1.1, "x": 0.5, "y": 0.35},
    {"start": SEGS[8]["out"], "end": END(8), "scale": 1.15, "x": 0.5, "y": 0.35},
    {"start": SEGS[9]["out"], "end": CUT - 0.02, "scale": 1.1, "x": 0.5, "y": 0.45},
    {"start": SEGS[10]["out"], "end": END(10), "scale": 1.12, "x": 0.5, "y": 0.45},
    {"start": T(11, 78.0), "end": END(11), "scale": 1.12, "x": 0.5, "y": 0.3},
    {"start": T(12, 85.9), "end": END(12), "scale": 1.2, "x": 0.5, "y": 0.3},
]
p["ending"] = {"start": END(12) + 0.02, "text": "*SAMURAI SPEED*", "emoji": "", "color": "#FF5A1F",
               "style": "skull", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (0.0, "impact_boom-bass_01", 1.0), (0.02, "whoosh_burst_01", 0.6),
    (T(0, 75.0) - 0.15, "whoosh_laser-sweep_01", 0.9), (T(0, 75.0), "impact_crash_01", 0.9),
    # rewind: ang scrub sound ay nasa source audio na mismo (build_source); dito, maikling glitch sa simula at snap sa paglapag
    (SEGS[1]["out"], "glitch_static_01", 0.6), (SEGS[1]["out"] - 0.2, "riser_reverse-tone_01", 0.35),
    (SEGS[2]["out"], "impact_snap_01", 0.9),
    (T(2, 3.5), "impact_clap_01", 0.7),
    (SEGS[4]["out"] + 0.1, "whoosh_laser-sweep_01", 0.7),
    (SEGS[5]["out"] - 0.02, "impact_hit-reverb_01", 0.6),
    (T(7, 69.6), "ding_chime-sparkle_01", 0.6),
    (SEGS[8]["out"] - 0.02, "impact_vine-boom_01", 0.9),
    (CUT - 1.86, "riser_click-build_01", 0.8), (SEGS[9]["out"], "drone_low-fade_01", 0.45),
    (CUT - 0.12, "whoosh_laser-sweep_01", 0.9), (CUT, "impact_crash_01", 1.0), (CUT, "impact_drone-hit_01", 0.7),
    (SEGS[10]["out"], "glitch_stutter-hit_01", 0.8),
    (RCUT - 0.15, "whoosh_laser-sweep_01", 0.9), (RCUT, "impact_boom-bass_01", 1.0), (RCUT, "flash_shimmer_01", 0.7),
    (SEGS[11]["out"] - 0.02, "whoosh_burst_01", 0.8), (SEGS[11]["out"] + 0.1, "meme_yooo_01", 0.55),
    (T(11, 78.2), "impact_vine-boom_01", 0.9),
    (SEGS[12]["out"] - 0.02, "whoosh_burst_01", 0.8), (T(12, 86.1), "impact_boom-bass_01", 1.0),
    (END(12) - 0.15, "whoosh_deep_01", 0.9), (END(12) + 0.02, "flash_camera-shutter_01", 0.7), (END(12) + 0.2, "impact_long-tail_01", 1.0),
]
for c in cuts:
    if all(abs(c - t) > 0.3 for t, _, _ in sfx):
        sfx.append((c - 0.05, "whoosh_soft_01", 0.55))
for c in caps:
    if c["style"] == "action" and c["start"] > 2.4 and c["lines"][0][0]["text"] not in ("*SLICED*", "*FIRST"):
        sfx.append((c["start"], ["typing_keyboard_01", "typing_clicks_01", "typing_digital_01"][len(sfx) % 3], 0.35))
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
              "volume": round(min(10 ** ((-16.0 - song["lufs"]) / 20), 1.0), 3), "duck": 0.6, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", p["music"], len(p["sfx"]), "sfx", len(caps), "captions", "CUT", CUT, "dur", p["duration"])
