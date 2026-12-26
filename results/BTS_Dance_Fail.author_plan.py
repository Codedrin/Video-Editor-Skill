"""BTS_Dance_Fail: nagkamali si Speed sa BTS dance practice, tinuruan siya, nakuha rin, tapos "BANG BANGTAN!" chant.
Hook: "I messed up" x4 -> rewind -> practice -> "wait, I think I messed up" -> "just do it like a spin" ->
"we gotta follow you" -> "3, 2, 1… SWIM!" (drop) -> backstage "BANG BANGTAN!" -> selfie -> ending.
Music: "Cool chill flex" (06) habang nagpa-practice, tapos "Hype funk (chaos)" (03) mula sa "ONE!". Walang loop."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/BTS_Dance_Fail/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("BTS_Dance_Fail.segs.json").read_text())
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
DROP_T = T(6, 440.44)            # "ONE!" -> sabay-sabay silang sumayaw
FREEZE = T(8, 491.55)            # group selfie: si Speed + BTS sa likod
caps = [
    # ---------- HOOK
    action("SPEED JOINED BTS DANCE PRACTICE", 0.05, END(0) - 0.03, "yellow", y=0.12, size=0.95, emoji="😭", type_dur=0.35),
    say("I MESSED UP", T(0, 422.5), T(0, 422.75), T(0, 423.05)),
    say("I MESSED UP", T(0, 423.08), T(0, 423.3), T(0, 423.48), size=1.12),
    say("I MESSED UP", T(0, 423.5), T(0, 423.75), T(0, 424.25), size=1.25),
    say("I MESSED UP", T(0, 424.28), T(0, 424.5), END(0), {"MESSED": "red", "UP": "red"}, size=1.4, emoji="😭", emoji_at=T(0, 424.4)),
    action("MOMENTS EARLIER", SEGS[1]["out"], END(1), "white", y=0.5, type_dur=0.2),
    # ---------- kuwento
    action("DANCE PRACTICE WITH BTS", SEGS[2]["out"] + 0.03, END(2) - 0.03, PURPLE, y=0.12, emoji="💜", type_dur=0.3),
    say("3, 2, 1...", T(2, 405.12), T(2, 407.0), END(2)),
    say("WAIT...", T(3, 417.36), T(3, 417.5), T(3, 419.2)),
    say("I THINK I / MESSED UP", T(3, 419.22), T(3, 420.1), T(3, 420.56), {"MESSED": "red", "UP.": "red", "UP": "red"}),
    say("I MESSED / UP", T(3, 420.58), T(3, 421.2), END(3), {"MESSED": "red", "UP": "red"}, size=1.15, emoji="😭", emoji_at=T(3, 421.0)),
    say("YOU GOTTA DO IT / RIGHT BESIDE ME", T(4, 425.58), T(4, 427.1), T(4, 427.6)),
    say("OR JUST DO / A SPIN", T(4, 427.62), T(4, 428.2), END(4), {"SPIN": "cyan"}),
    say("WE GOTTA / FOLLOW YOU", T(5, 432.9), T(5, 434.0), T(5, 434.18), {"FOLLOW": PURPLE, "YOU": PURPLE}),
    say("FOLLOW / ME?", T(5, 434.2), T(5, 434.6), T(5, 434.95), {"ME?": "yellow"}, size=1.15),
    say("YOUR KOREAN IS / OUR KOREAN", T(5, 434.96), T(5, 435.85), END(5)),
    action("TAKE 2", SEGS[6]["out"] + 0.03, END(6) - 0.03, "yellow", y=0.12, emoji="🎤", type_dur=0.15),
    say("LET'S GO!", T(6, 438.95), T(6, 439.05), T(6, 439.1)),
    say("3, 2, 1!", T(6, 439.12), T(6, 440.44), T(6, 443.8), {"1!": "green"}),
    say("SWIM!", T(6, 443.84), T(6, 443.9), END(6), {"SWIM!": "green"}, size=1.4),
    action("BACKSTAGE", SEGS[7]["out"] + 0.03, T(7, 485.5), "white", y=0.12, type_dur=0.2),
    say("I SAID / BANGTAN BANGTAN", T(7, 483.0), T(7, 484.6), T(7, 484.78), {"BANGTAN": PURPLE}),
    say("WE GO LIKE / BANG BANGTAN", T(7, 484.78), T(7, 486.3), T(7, 487.3), {"BANG": PURPLE, "BANGTAN": PURPLE}),
    say("LET'S / GO!", T(7, 487.36), T(7, 488.1), T(7, 488.82)),
    say("BANG / BANGTAN!", T(7, 488.84), T(7, 489.3), END(7), {"BANG": PURPLE, "BANGTAN!": PURPLE}, size=1.4, emoji="💜", emoji_at=T(7, 489.2)),
    say("SAY WHAT'S / UP", T(8, 490.22), T(8, 491.3), FREEZE),
]
p["captions"] = caps
p["emojis"] = []
p["nameTags"], p["arrows"], p["circles"] = [], [], []

p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": T(0, 424.28), "type": "red", "duration": 0.2, "zoom": True},
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": T(3, 420.58), "type": "red", "duration": 0.15, "zoom": False},
    {"time": DROP_T, "type": "white", "duration": 0.3, "zoom": True},
    {"time": T(6, 443.84), "type": "green", "duration": 0.2, "zoom": True},
    {"time": T(7, 488.84), "type": "magenta", "duration": 0.25, "zoom": True},
]
for c in [SEGS[i]["out"] for i in range(2, len(SEGS))]:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.07, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[1]["out"], "end": END(1), "color": "cyan", "strength": 0.35},
    {"start": T(3, 420.58), "end": END(3), "color": "red", "strength": 0.12},
]
p["zooms"] = [
    {"start": T(0, 424.28), "end": END(0), "scale": 1.15, "x": 0.5, "y": 0.35},
    {"start": T(3, 420.58), "end": END(3), "scale": 1.12, "x": 0.5, "y": 0.35},
    {"start": T(5, 434.2), "end": T(5, 434.95), "scale": 1.12, "x": 0.5, "y": 0.35},
    {"start": T(7, 488.84), "end": END(7), "scale": 1.1, "x": 0.5, "y": 0.45},
]
p["ending"] = {"start": FREEZE, "text": "*BTS HAS 8 MEMBERS NOW*", "emoji": "💜", "color": PURPLE, "style": "emoji", "freeze": True, "y": 0.2}

S = "sounds/sfx/"
sfx = [
    (SEGS[1]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[1]["dur"], SEGS[1]["dur"]),  # rewind
    (FREEZE + 0.05, "impact_hit-reverb_01", 0.6, 0, 0),                                  # ending
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC (v2, walang loop): "Cool chill flex" (06) sa hook at practice, tuloy-tuloy, ang sariling akyat ng kanta
# tumatapat sa take 2. Sa "ONE!": "Hype funk (chaos)" (03) mula umpisa; ang drop nito (4.78) tumatama sa cut papuntang backstage.
lib = {s["file"]: s for s in P._library()}
chill = lib["background-music/06_flex_cool-chill_94bpm.mp3"]
funk = lib["background-music/03_hype_funk-chaos_97bpm.mp3"]
total = p["duration"]
TARGET = -16.0
g1, g2 = 10 ** ((TARGET - chill["lufs"]) / 20), 10 ** ((TARGET + 4 - funk["lufs"]) / 20)   # +4 dB: mas malakas ang bagsak sa "ONE!"
hook = SEGS[1]["out"] - 0.15
g_start = SEGS[2]["out"]
story = DROP_T - g_start
c_end = chill["duration"]
fend = total - DROP_T
fc = [
    f"[0:a]atrim=0:{hook:.3f},asetpts=PTS-STARTPTS,volume={g1:.3f},afade=t=out:st={hook - 0.25:.3f}:d=0.25,"
    f"aformat=sample_rates=44100:channel_layouts=stereo[h]",
    f"anullsrc=r=44100:cl=stereo,atrim=0:{g_start - hook:.3f}[s]",
    f"[0:a]atrim={c_end - story:.3f}:{c_end:.3f},asetpts=PTS-STARTPTS,volume={g1:.3f},afade=t=in:d=0.3,"
    f"aformat=sample_rates=44100:channel_layouts=stereo[c]",
    f"[1:a]atrim=0:{fend:.3f},asetpts=PTS-STARTPTS,volume={g2:.3f},afade=t=out:st={fend - 1.2:.3f}:d=1.2,"
    f"aformat=sample_rates=44100:channel_layouts=stereo[f]",
    "[h][s][c][f]concat=n=4:v=0:a=1[m]",
]
mus = ROOT / "results/BTS_Dance_Fail_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / chill["file"]), "-i", str(ROOT / funk["file"]),
                "-filter_complex", ";".join(fc), "-map", "[m]", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": "results/BTS_Dance_Fail_music.m4a", "loop": False, "start": 0.0, "delay": 0.0,
              "volume": 1.0, "duck": 0.5, "name": f'{chill["name"]} -> {funk["name"]}'}
pieces = ["chill 0-%.2f" % hook, "chill %.2f-%.2f" % (c_end - story, c_end), "funk 0-%.2f (drop sa %.2f)" % (fend, DROP_T + 4.78)]

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions", "dur", total, "DROP", DROP_T, "freeze", FREEZE, "pieces", pieces)
