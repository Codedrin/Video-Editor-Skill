"""Speed_Wall_Run: ang "physics challenge". Nasa ilalim ng pink na butas si Speed, at ang tanging paraan paakyat ay
tumakbo paikot sa pader. Hook: patagilid na takbo sa pader -> rewind -> paliwanag -> buong takbo -> naka-akyat -> photo ending.
Music: "Close Eyes" (16, DVRST), hindi pa nagagamit; tumatapat ang drop sa simula ng takbo. Walang loop."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Speed_Wall_Run/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Speed_Wall_Run.segs.json").read_text())
SY = 0.62


def T(i, src):
    s = SEGS[i]
    return round(s["out"] + (src - s["a"]), 3)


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




YEL = "#FFD400"
RUN = T(3, 9.3)                  # umikot ang camera, nagsimula ang takbo
PASS = T(3, 15.3)                # dumaan sa harap ng camera, patagilid sa pader
TOP = T(3, 19.3)                 # naka-akyat na
FREEZE = T(3, 21.4)             # mukha ni Speed sa camera

caps = [
    # ---------- HOOK
    action("THE ONLY WAY OUT IS THE WALL", 0.05, END(0) - 0.03, "yellow", y=0.19, emoji="😱", type_dur=0.35),
    say("CAN HE / MAKE IT OUT?", 0.25, 0.9, END(0), {"OUT?": YEL}, y=0.34, size=1.15),
    action("MOMENTS EARLIER", SEGS[1]["out"], END(1), "white", y=0.5, type_dur=0.2),
    # ---------- paliwanag
    action("THE PHYSICS CHALLENGE", SEGS[2]["out"] + 0.03, END(2) - 0.03, "cyan", y=0.19, emoji="🤯", type_dur=0.3),
    say("THIS IS THE / PHYSICS CHALLENGE", T(2, 0.66), T(2, 2.0), T(2, 2.0), {"PHYSICS": "cyan"}, y=0.34),
    say("THE ONLY WAY UP IS / RUNNING ALL AROUND", T(2, 2.0), T(2, 4.34), T(2, 4.55), {"RUNNING": YEL}, y=0.34),
    say("I'M STUCK / DOWN THERE", T(2, 4.58), T(2, 5.4), T(2, 5.88), y=0.34),
    say("LET'S / GO!", T(2, 5.9), T(2, 6.25), END(2), {"GO!": YEL}, y=0.34, size=1.3),
    # ---------- ang takbo (nasa itaas ang caption para hindi matakpan si Speed)
    say("HE'S ACTUALLY / DOING IT", RUN + 0.1, RUN + 0.9, T(3, 12.2), y=0.26),
    say("RUNNING ON / THE WALL", T(3, 12.3), T(3, 13.1), PASS - 0.05, {"WALL": YEL}, y=0.26, emoji="😱", emoji_at=T(3, 13.0)),
    say("ALMOST / THERE…", PASS + 0.6, PASS + 1.3, TOP - 0.05, y=0.26),
    say("HE MADE / IT!", TOP, TOP + 0.5, FREEZE - 0.05, {"IT!": YEL}, y=0.26, size=1.3),
]
p["captions"] = caps
p["emojis"] = []
p["nameTags"], p["arrows"], p["circles"] = [], [], []

p["flashes"] = [
    # walang flash sa 0.0: diretso ang loop mula sa dulo papunta sa simula
    {"time": T(0, 15.3), "type": "white", "duration": 0.12, "zoom": True},
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": SEGS[2]["out"], "type": "white", "duration": 0.07, "zoom": False},
    {"time": T(2, 5.9), "type": "yellow", "duration": 0.15, "zoom": True},
    {"time": SEGS[3]["out"], "type": "white", "duration": 0.1, "zoom": False},
    {"time": PASS, "type": "white", "duration": 0.12, "zoom": True},
    {"time": TOP, "type": "yellow", "duration": 0.2, "zoom": True},
]
p["tints"] = [{"start": SEGS[1]["out"], "end": END(1), "color": "cyan", "strength": 0.35}]
p["zooms"] = [
    {"start": T(2, 5.9), "end": END(2), "scale": 1.1, "x": 0.5, "y": 0.45},
]
p["ending"] = {"start": FREEZE, "text": "*SPEED BEAT PHYSICS*", "emoji": "🤯", "color": YEL, "style": "photo", "freeze": True, "fade": False}
# "retention by action": ESCAPE bar. Sa hook nasa ~60% (pahiwatig), babalik sa 0 sa rewind, 100% lang sa dulo.
p["progress"] = [{"start": 0.0, "end": p["duration"], "label": "ESCAPE", "color": YEL, "keyframes": [
    [0.0, 58], [END(0), 64], [SEGS[1]["out"] + 0.1, 64], [END(1), 0], [RUN, 0], [T(3, 12.3), 25], [PASS, 55],
    [T(3, 18.0), 82], [TOP, 100]]}]

S = "sounds/sfx/"
sfx = [
    (T(0, 15.3) - 0.25, "whoosh_01", 0.7, 0, 0),                                          # dumaan sa camera (hook)
    (SEGS[1]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[1]["dur"], SEGS[1]["dur"]),  # rewind
    (PASS - 0.25, "whoosh_01", 0.7, 0, 0),                                              # dumaan sa camera
    (FREEZE, "impact_hit-reverb_01", 0.6, 0, 0),                                         # photo ending
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Close Eyes" (16). Hook = ibang bahagi ng kanta (60 s); sa kuwento tuloy-tuloy, nakatapat ang drop
# (20.0) sa simula ng takbo. Walang loop.
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/16_phonk_close-eyes-dvrst.mp3"]
total = p["duration"]
g = 10 ** ((-16.0 - song["lufs"]) / 20)
hook = SEGS[1]["out"] - 0.15
g_start = SEGS[2]["out"]
off = song["drop"] - (RUN - g_start)
assert off >= 0, off
rest = total - g_start
A = "aformat=sample_rates=44100:channel_layouts=stereo"
fc = [
    f"[0:a]atrim=60.0:{60.0 + hook:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.1,afade=t=out:st={hook - 0.25:.3f}:d=0.25,{A}[h]",
    f"anullsrc=r=44100:cl=stereo,atrim=0:{g_start - hook:.3f}[s]",
    f"[0:a]atrim={off:.3f}:{off + rest:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},volume='if(gte(t\\,{RUN - g_start - 0.2:.2f})\\,0.7\\,1)':eval=frame,afade=t=in:d=0.3,afade=t=out:st={rest - 0.5:.3f}:d=0.5,{A}[b]",
    "[h][s][b]concat=n=3:v=0:a=1[m]",
]
mus = ROOT / "results/Speed_Wall_Run_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / song["file"]),
                "-filter_complex", ";".join(fc), "-map", "[m]", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": "results/Speed_Wall_Run_music.m4a", "loop": False, "start": 0.0, "delay": 0.0,
              "volume": 1.0, "duck": 0.5, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions", "dur", total, "RUN", RUN, "TOP", TOP, "freeze", FREEZE, "song offset", round(off, 2))
