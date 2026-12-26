"""Speed_Joins_BTS: lumapag si Speed sa Singapore, nag-rehearse, nakilala ang BTS, at siya ang nagbukas ng concert.
Hook: backflip + pulang flare sa harap ng punong stadium -> rewind -> kuwento -> concert -> "I just performed with BTS!"
Music: "Suelta el Miedo (aura edit)" (01), hindi pa nagagamit. Drop sa hook, groove sa kuwento, break bago ang concert,
drop ulit sa mismong backflip."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Speed_Joins_BTS/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Speed_Joins_BTS.segs.json").read_text())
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




PURPLE = "#B266FF"
FLIP = T(10, 522.3)              # backflip sa concert (drop ng music)
FREEZE = T(12, 705.4)            # sigaw, nakataas ang dalawang kamay
caps = [
    # ---------- HOOK
    action("SPEED OPENED A BTS CONCERT", 0.05, END(1) - 0.03, "yellow", y=0.12, size=1.0, emoji="😱", type_dur=0.35),
    action("EARLIER THAT DAY", SEGS[2]["out"], END(2), "white", y=0.5, type_dur=0.2),
    # ---------- kuwento
    say("I JUST LANDED / IN SINGAPORE", T(3, 5.98), T(3, 7.12), T(3, 7.28), {"SINGAPORE": "yellow"}),
    say("WE'RE ABOUT TO / MEET BTS", T(3, 7.28), T(3, 8.1), END(3), {"BTS": PURPLE}, size=1.15, emoji="💜", emoji_at=T(3, 8.0)),
    action("REHEARSAL", SEGS[4]["out"] + 0.03, END(4), "white", y=0.12, type_dur=0.2),
    say("TAKE OFF / THE MASK", T(4, 102.3), T(4, 102.87), T(4, 103.17)),
    say("DO A / BACKFLIP", T(4, 103.17), T(4, 103.8), END(4), {"BACKFLIP": "yellow"}, size=1.15),
    say("YOU'RE LITERALLY LIGHTING / UP THE CONCERT", T(5, 123.42), T(5, 126.2), END(5), {"CONCERT": "red"}, emoji="🔥", emoji_at=T(5, 125.8)),
    say("I'M BECOMING A / K-POP STAR", T(6, 251.56), T(6, 253.1), T(6, 253.28), {"K-POP": PURPLE, "STAR": PURPLE}, size=1.1, emoji="🤩", emoji_at=T(6, 253.0)),
    say("THIS IS / AMAZING", T(6, 253.28), T(6, 254.0), END(6)),
    action("MEETING BTS", SEGS[7]["out"] + 0.03, END(8) - 0.03, PURPLE, y=0.12, emoji="💜", type_dur=0.3),
    say("YO, GIVE / ME A HUG", T(7, 262.84), T(7, 264.08), END(7)),
    say("WE'RE GOING ON STAGE / TOGETHER TODAY", T(8, 267.0), T(8, 268.9), END(8), {"TOGETHER": PURPLE}),
    action("DANCE PRACTICE", SEGS[9]["out"] + 0.03, END(9) - 0.03, "white", y=0.12, emoji="🎤", type_dur=0.3),
    say("LET'S / GO!", T(9, 359.92), T(9, 360.6), END(9), {"GO!": "green"}, size=1.2),
    action("SHOWTIME", SEGS[10]["out"] + 0.03, END(10) - 0.03, "yellow", y=0.12, emoji="😱", type_dur=0.25),
    action("LIGHTING UP THE CONCERT", SEGS[11]["out"] + 0.03, END(11) - 0.03, "red", y=0.12, emoji="🔥", type_dur=0.35),
    say("I JUST PERFORMED / WITH BTS!", T(12, 703.7), T(12, 705.0), FREEZE, {"BTS!": PURPLE}, size=1.15),
]
p["captions"] = caps
p["emojis"] = []
p["nameTags"], p["arrows"], p["circles"] = [], [], []

p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": T(1, 532.25), "type": "red", "duration": 0.25, "zoom": True},      # nasindihan ang flare (hook)
    {"time": SEGS[2]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": FLIP, "type": "white", "duration": 0.3, "zoom": True},              # drop sa backflip
    {"time": T(11, 532.25), "type": "red", "duration": 0.25, "zoom": True},     # flare sa concert
]
for c in [SEGS[i]["out"] for i in range(3, len(SEGS))]:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.07, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[2]["out"], "end": END(2), "color": "cyan", "strength": 0.35},
    {"start": SEGS[7]["out"], "end": END(8), "color": "magenta", "strength": 0.08},
]
p["zooms"] = [
    {"start": T(4, 103.17), "end": END(4), "scale": 1.1, "x": 0.5, "y": 0.4},
    {"start": T(6, 251.56), "end": END(6), "scale": 1.08, "x": 0.5, "y": 0.4},
    {"start": T(12, 704.3), "end": FREEZE, "scale": 1.12, "x": 0.5, "y": 0.4},
]
p["ending"] = {"start": FREEZE, "text": "*SPEED IS A K-POP STAR NOW*", "emoji": "💜", "color": PURPLE, "style": "emoji", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (T(0, 522.3), "whoosh_soft_01", 0.5, 0, 0),                                         # backflip (hook)
    (SEGS[2]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[2]["dur"], SEGS[2]["dur"]),  # rewind
    (FLIP, "whoosh_soft_01", 0.5, 0, 0),                                                # backflip (concert)
    (FREEZE, "impact_hit-reverb_01", 0.7, 0, 0),                                        # ending
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Suelta el Miedo (aura edit)" (01). Bar = 2.25 s, drop sa 14.71 ng kanta.
# hook: drop x2 -> (tahimik sa rewind) -> groove [5.96-12.46][1.21-12.46] -> break [12.46-14.71] -> drop sa FLIP hanggang dulo
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/01_aura_suelta-el-miedo_108bpm.mp3"]
BAR, DROP, BRK = 2.25, 14.71, 12.46
total = p["duration"]
hook = SEGS[2]["out"] - 0.25
g_start = SEGS[3]["out"]
groove = FLIP - BAR - g_start
first = groove - (BRK - 1.21)
assert first > 0, first
tail = total - FLIP
pieces = [(DROP, DROP + BAR), (DROP, DROP + hook - BAR), ("sil", g_start - hook),
          (BRK - first, BRK), (1.21, BRK), (BRK, DROP)]
left = tail
while left > 3.0 + 0.01:
    pieces.append((DROP, DROP + BAR)); left -= BAR
pieces.append((DROP, DROP + min(left, 3.0)))
src = str(ROOT / song["file"])
fc, cat = [], ""
for k, pc in enumerate(pieces):
    if pc[0] == "sil":
        fc.append(f"anullsrc=r=44100:cl=stereo,atrim=0:{pc[1]:.3f}[p{k}]")
    else:
        a, b = pc
        fa = ",afade=t=in:d=0.3" if k == 3 else ""
        fo = f",afade=t=out:st={b - a - 0.35:.3f}:d=0.35" if k == 1 else ""
        fc.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo{fa}{fo}[p{k}]")
    cat += f"[p{k}]"
fc.append(f"{cat}concat=n={len(pieces)}:v=0:a=1[m]")
mus = ROOT / "results/Speed_Joins_BTS_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(fc), "-map", "[m]", "-vn",
                "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": "results/Speed_Joins_BTS_music.m4a", "loop": False, "start": 0.0, "delay": 0.0,
              "volume": round(min(10 ** ((-17.0 - song["lufs"]) / 20), 1.0), 3), "duck": 0.45, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions", "dur", total, "FLIP", FLIP, "freeze", FREEZE, "groove first", round(first, 2), "pieces", len(pieces))
