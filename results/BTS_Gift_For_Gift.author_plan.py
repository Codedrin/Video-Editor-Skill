"""BTS_Gift_For_Gift: binigyan ng BTS si Speed ng asul na kahon, at gumanti siya ng isang dakot na gift bag.
Hook: "gift for gift… I'm rich!" -> rewind -> "Speed! thanks for coming" -> "I saw you doing the Super Idol challenge"
-> "y'all like the fit?" -> "I wanna give y'all a gift too" -> gift for gift -> "thanks for coming, for real" -> photo ending.
Music: "Can You Feel My Heart" (20, Giga Chad), hindi pa nagagamit, tuloy-tuloy na walang loop."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/BTS_Gift_For_Gift/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("BTS_Gift_For_Gift.segs.json").read_text())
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
GIFT = T(8, 301.42)
FREEZE = T(10, 312.8)            # nakangiti si Speed, hawak ang kahon, BTS sa likod


def gift_lines(i):
    return [
        say("GIFT FOR / GIFT", T(i, 301.42), T(i, 302.16), T(i, 302.2), {"GIFT": PURPLE}),
        say("GIFT FOR / GIFT!", T(i, 302.22), T(i, 302.98), T(i, 303.68), {"GIFT!": PURPLE, "GIFT": PURPLE}, size=1.15),
        say("I'M / RICH!", T(i, 303.7), T(i, 304.24), END(i), {"RICH!": "yellow"}, size=1.35, emoji="🤑", emoji_at=T(i, 304.1)),
    ]


caps = [
    # ---------- HOOK
    action("SPEED GAVE BTS GIFTS", 0.05, END(0) - 0.03, "yellow", y=0.12, emoji="🎁", type_dur=0.3),
    *gift_lines(0),
    action("MOMENTS EARLIER", SEGS[1]["out"], END(1), "white", y=0.5, type_dur=0.2),
    # ---------- kuwento
    action("MEETING BTS", SEGS[2]["out"] + 0.03, END(3) - 0.03, PURPLE, y=0.12, emoji="💜", type_dur=0.25),
    say("SPEED!", T(2, 271.0), T(2, 271.2), END(2), {"SPEED!": PURPLE}, size=1.3),
    say("WHAT'S / UP?", T(3, 273.18), T(3, 273.68), T(3, 274.85)),
    say("THANKS FOR / COMING!", T(3, 274.88), T(3, 275.7), END(3)),
    say("I SAW YOU DOING THE / SUPER IDOL CHALLENGE", T(4, 278.4), T(4, 281.0), END(4), {"SUPER": "yellow", "IDOL": "yellow"},
        emoji="😭", emoji_at=T(4, 281.0)),
    say("Y'ALL LIKE / THE FIT?", T(5, 290.16), T(5, 291.16), END(5), {"FIT?": "cyan"}),
    say("WE IN THE / SAME VIBE", T(6, 293.02), T(6, 293.82), T(6, 294.0)),
    say("SAME / MOOD", T(6, 294.0), T(6, 294.46), END(6)),
    say("I WANNA GIVE / Y'ALL A GIFT TOO", T(7, 298.92), T(7, 300.4), END(7), {"GIFT": PURPLE}, emoji="🎁", emoji_at=T(7, 300.3)),
    *gift_lines(8),
    say("THANKS FOR COMING / LIKE FOR REAL", T(9, 304.38), T(9, 305.52), T(9, 305.82)),
    say("OF COURSE / BRO", T(9, 305.84), T(9, 306.68), END(9)),
]
p["captions"] = caps
p["emojis"] = []
p["nameTags"], p["arrows"], p["circles"] = [], [], []

p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": T(4, 280.4), "type": "yellow", "duration": 0.2, "zoom": True},     # "SUPER IDOL"
    {"time": GIFT, "type": "white", "duration": 0.25, "zoom": True},
    {"time": T(8, 303.7), "type": "yellow", "duration": 0.2, "zoom": True},    # "I'M RICH!"
]
for c in [SEGS[i]["out"] for i in range(2, len(SEGS))]:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.07, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [{"start": SEGS[1]["out"], "end": END(1), "color": "cyan", "strength": 0.35}]
p["zooms"] = [
    {"start": T(0, 303.7), "end": END(0), "scale": 1.12, "x": 0.5, "y": 0.45},
    {"start": T(4, 280.4), "end": END(4), "scale": 1.1, "x": 0.5, "y": 0.4},
    {"start": T(8, 303.7), "end": END(8), "scale": 1.12, "x": 0.5, "y": 0.45},
]
p["ending"] = {"start": FREEZE, "text": "*SPEED × BTS*", "emoji": "💜", "color": PURPLE, "style": "photo", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (SEGS[1]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[1]["dur"], SEGS[1]["dur"]),  # rewind
    (FREEZE, "impact_hit-reverb_01", 0.6, 0, 0),                                        # photo ending
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Can You Feel My Heart" (20). Hook = ibang bahagi ng kanta (60 s), tapos sa kuwento tuloy-tuloy
# mula sa umpisa, nakatapat ang pagtaas sa 15.05 sa unang "GIFT FOR GIFT". Walang loop.
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/20_aura_can-you-feel-my-heart-gigachad.mp3"]
total = p["duration"]
g = 10 ** ((-16.0 - song["lufs"]) / 20)
hook = SEGS[1]["out"] - 0.15
g_start = SEGS[2]["out"]
off = song["drop"] - (GIFT - g_start)          # saan sa kanta magsisimula ang kuwento
assert off >= 0, off
rest = total - g_start
A = "aformat=sample_rates=44100:channel_layouts=stereo"
fc = [
    f"[0:a]atrim=60.0:{60.0 + hook:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.1,afade=t=out:st={hook - 0.25:.3f}:d=0.25,{A}[h]",
    f"anullsrc=r=44100:cl=stereo,atrim=0:{g_start - hook:.3f}[s]",
    f"[0:a]atrim={off:.3f}:{off + rest:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.3,afade=t=out:st={rest - 1.5:.3f}:d=1.5,{A}[b]",
    "[h][s][b]concat=n=3:v=0:a=1[m]",
]
mus = ROOT / "results/BTS_Gift_For_Gift_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / song["file"]),
                "-filter_complex", ";".join(fc), "-map", "[m]", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": "results/BTS_Gift_For_Gift_music.m4a", "loop": False, "start": 0.0, "delay": 0.0,
              "volume": 1.0, "duck": 0.5, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions", "dur", total, "GIFT", GIFT, "freeze", FREEZE, "song offset", round(off, 2))
