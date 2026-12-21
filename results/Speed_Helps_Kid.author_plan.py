"""Speed_Helps_Kid (clip #21): batang naka-bike na nakabangga sa kotse, sinagot ni Speed ang bayad.
Wholesome style (ref #2 at #10): label + arrow sa bata, pink/green tint, emoji ending. SFX: tugma lang sa galaw."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Speed_Helps_Kid/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Speed_Helps_Kid.segs.json").read_text())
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
PAY = T(9, 80.7)   # climax: "TELL THAT DRIVER I'LL PAY FOR IT"
caps = [
    # ---------- HOOK
    action("KID HIT HIS CAR", 0.05, END(0) - 0.03, "red", y=0.12, size=1.15, emoji="🚲", type_dur=0.25),
    say("TELL THAT DRIVER / I'LL PAY FOR IT", T(0, 80.7), T(0, 81.6), T(0, 81.7), {"PAY": "green"}),
    say("IT AIN'T / THAT SERIOUS", T(0, 81.7), T(0, 82.1), END(0) - 0.03, {"SERIOUS": "yellow"}),
    action("2 MINUTES EARLIER", SEGS[1]["out"], END(1), "white", y=0.5, type_dur=0.2),
    # ---------- sa kotse
    action("DRIVER WANTS HIS INFO", SEGS[2]["out"] + 0.03, END(2), "red", y=0.2, emoji="😠", type_dur=0.35),
    say("BECAUSE / HE HIT HIM", T(2, 25.2), T(2, 26.3), T(2, 26.7)),
    say("HE HAS TO GIVE / HIM HIS NUMBER", T(2, 28.2), T(2, 29.8), END(2), {"NUMBER": "red"}),
    say("LET ME GET OUT / REAL QUICK", T(3, 30.8), T(3, 31.9), T(3, 31.95)),
    say("BRO, IT'S / A KID", T(3, 32.0), T(3, 32.6), END(3), {"KID": "yellow"}, size=1.2),
    say("IT'S A KID / RIDING A BIKE", T(4, 33.7), T(4, 35.4), T(4, 35.8), {"KID": "yellow"}),
    say("HE ACCIDENTALLY / HIT THE CAR", T(4, 35.9), T(4, 37.4), END(4), {"ACCIDENTALLY": "cyan"}),
    # ---------- sa labas
    say("YOU HIT THE BIKE / INTO THE CAR?", T(5, 59.8), T(5, 60.6), END(5)),
    say("IT'S OKAY / NO PROBLEM", T(6, 61.8), T(6, 63.5), END(6), {"OKAY": "green", "PROBLEM": "green"}, emoji="🫶", emoji_at=T(6, 63.0)),
    say("DRIVER / IT'S OKAY", T(7, 64.8), T(7, 66.5), T(7, 67.0), {"OKAY": "green"}),
    say("I WILL PAY / I WILL PAY", T(7, 67.1), T(7, 69.0), END(7), {"PAY": "green"}, emoji="💰", emoji_at=T(7, 67.6)),
    say("YOU GOOD / YOU GOOD", T(8, 71.0), T(8, 72.2), END(8), {"GOOD": "green"}),
    say("TELL THAT DRIVER / I'LL PAY FOR IT", T(9, 80.7), T(9, 81.6), T(9, 81.7), {"PAY": "green"}, size=1.1),
    say("IT AIN'T / THAT SERIOUS", T(9, 81.7), T(9, 82.1), T(9, 83.2), {"SERIOUS": "yellow"}),
    say("JUST WATCH / YOUR BIKE BRO", T(9, 83.3), T(9, 84.2), END(9), {"BIKE": "cyan"}),
    say("BE CAREFUL / BE CAREFUL", T(10, 85.4), T(10, 86.8), END(10), {"CAREFUL": "magenta"}, emoji="🥹", emoji_at=T(10, 86.0)),
    action("W SPEED", SEGS[11]["out"] + 0.03, END(11), "green", size=1.3, emoji="🩷", type_dur=0.2),
    say("THERE'S NO MARK / ON THE CAR", T(12, 110.5), T(12, 111.9), END(12), {"MARK": "yellow"}),
    say("HE'S 12 / YEARS OLD", T(13, 135.1), T(13, 136.2), END(13), {"12": "yellow"}, size=1.25, emoji="🥹", emoji_at=T(13, 135.8)),
]
p["captions"] = caps
p["emojis"] = []

# label + arrow sa bata (gaya ng *RANDOM KID* sa reference #6)
p["nameTags"] = [{"start": SEGS[5]["out"] + 0.05, "end": END(6), "text": "12 YEAR OLD KID", "x": 0.5, "y": 0.17, "color": "yellow"}]
p["arrows"] = [{"start": SEGS[5]["out"] + 0.05, "end": END(6), "x": 0.5, "y": 0.26, "angle": 90, "size": 0.5, "color": "yellow"}]
p["circles"] = []

cuts = [SEGS[i]["out"] for i in range(2, len(SEGS))]
p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": PAY, "type": "white", "duration": 0.25, "zoom": True},
    {"time": END(14) - 0.02, "type": "white", "duration": 0.35, "zoom": False},   # camera flash sa litrato
]
for c in cuts:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.07, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[1]["out"], "end": END(1), "color": "cyan", "strength": 0.35},
    {"start": SEGS[2]["out"], "end": T(2, 26.7), "color": "red", "strength": 0.12},
    {"start": T(7, 67.1), "end": END(7), "color": "green", "strength": 0.15},
    {"start": PAY, "end": T(9, 82.2), "color": "green", "strength": 0.18},
    {"start": T(10, 85.4), "end": END(11), "color": "magenta", "strength": 0.15},
]
p["zooms"] = [
    {"start": T(3, 32.0), "end": END(3), "scale": 1.12, "x": 0.5, "y": 0.35},
    {"start": T(7, 67.1), "end": END(7), "scale": 1.1, "x": 0.5, "y": 0.35},
    {"start": PAY, "end": T(9, 82.2), "scale": 1.12, "x": 0.5, "y": 0.4},
    {"start": SEGS[11]["out"], "end": END(11), "scale": 1.12, "x": 0.5, "y": 0.35},
    {"start": SEGS[13]["out"], "end": END(13), "scale": 1.1, "x": 0.5, "y": 0.35},
]
p["ending"] = {"start": END(14) + 0.02, "text": "*SPEED FOR A REASON*", "emoji": "🫡", "color": "#3DFF6E", "style": "photo", "freeze": True}

S = "sounds/sfx/"
# SFX: tugma lang sa nangyayari. (oras, file, volume, seek, dur)
sfx = [
    (0.0, "whoosh_burst_01", 0.5, 0, 0.5),
    (SEGS[1]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[1]["dur"], SEGS[1]["dur"]),
    (T(3, 32.0), "pop_blip_01", 0.5, 0, 0),                      # "it's a kid" na realization
    (T(7, 67.1), "ding_soft_01", 0.55, 0, 0),                    # "I will pay"
    (PAY, "impact_boom-bass_01", 0.7, 0, 0),                     # climax (kasabay ng music drop)
    (SEGS[11]["out"], "ding_chime-sparkle_01", 0.5, 0, 0),       # W SPEED, nakangiti sa camera
    (SEGS[14]["out"] - 0.05, "whoosh_soft_01", 0.5, 0, 0.4),
    (END(14) - 0.02, "flash_camera-shutter_01", 0.9, 0, 0),     # litrato: shutter sa freeze
    (END(14) + 0.3, "ding_bell_01", 0.5, 0, 0),                  # wholesome ending
]
for c in caps:
    if c["style"] == "action" and c["start"] > SEGS[2]["out"] - 0.1:
        sfx.append((c["start"], "typing_keyboard_01", 0.25, 0, c.get("typeDuration", 0.4)))
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Headlights" (ultra slowed), bigay ng user.
# Chorus "Baby, I'm all about HEADLIGHTS": ang "headlights" (29.4 s ng kanta) tumatama sa white flash
# ng photo ending, tapos TULOY-TULOY ang kanta hanggang dulo ng video (walang putol).
# Para may music mula t=0, inulit nang isang beses ang unang linya ("I know I'm different at the end", 0–6.3 s).
import subprocess
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/11_emotional_headlights-ultra-slowed.mp3"]
HEADLIGHTS = 29.4
FIRST_LINE_END = 6.3
XF = 0.08
HIT = END(14) - 0.02
pre = HIT - HEADLIGHTS + XF                      # gaano kahaba ang dagdag sa unahan
mus = ROOT / "results/Speed_Helps_Kid_music.m4a"
src = str(ROOT / song["file"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", src, "-filter_complex",
                f"[0:a]atrim={FIRST_LINE_END - pre:.3f}:{FIRST_LINE_END},asetpts=PTS-STARTPTS[a];"
                f"[1:a]asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d={XF}:c1=tri:c2=tri",
                "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": "results/Speed_Helps_Kid_music.m4a", "loop": False, "start": 0.0,
              "volume": round(min(10 ** ((-17.0 - song["lufs"]) / 20), 1.0), 3), "duck": 0.4, "name": song["name"]}
pieces = f"pre={pre:.2f}"

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", pieces, len(p["sfx"]), "sfx", len(caps), "captions", "PAY", PAY, "dur", p["duration"])
