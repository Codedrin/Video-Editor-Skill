"""Jamal_Soba: wanko soba contest, si Jamal laban sa world champion. Natalo si Jamal, 45 laban sa 51.
Hook: "3, 2, 1, FINISH!" -> rewind -> sigawan -> bilangan -> flex ng champion -> skull ending (Jamal series).
Music: "Tension -> beat switch" (05), ang beat switch tumatama sa "FINISH!"."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

wp = ROOT / "renderer/public/work/Jamal_Soba/edit.json"
p = json.loads(wp.read_text())
p.pop("watermarkY", None)
SEGS = json.loads(Path(__file__).with_name("Jamal_Soba.segs.json").read_text())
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




FINISH = T(7, 28.24)
caps = [
    # ---------- HOOK
    action("JAMAL VS WORLD CHAMPION", 0.05, END(0) - 0.03, "yellow", y=0.12, size=1.0, emoji="🍜", type_dur=0.3),
    say("3, 2, 1...", T(0, 26.32), T(0, 27.9), T(0, 28.22)),
    say("FINISH!", T(0, 28.24), T(0, 28.3), END(0) - 0.03, {"FINISH!": "red"}, size=1.35),
    action("30 SECONDS EARLIER", SEGS[1]["out"], END(1), "white", y=0.5, type_dur=0.2),
    # ---------- kuwento
    say("WANKO SOBA / CHALLENGE", T(2, 0.0), T(2, 0.9), T(2, 1.06), {"WANKO": "yellow", "SOBA": "yellow"}),
    say("WHO CAN / EAT MORE?", T(2, 1.06), T(2, 1.6), T(2, 1.86)),
    say("JAMAL OR THE / WORLD CHAMPION?", T(2, 1.86), T(2, 3.0), END(2), {"JAMAL": "cyan", "CHAMPION?": "red"}, emoji="🏆", emoji_at=T(2, 2.7)),
    say("LET'S / GO!", T(3, 3.34), T(3, 3.8), END(3), {"GO!": "green"}, size=1.2),
    say("COME ON / JAMAL", T(4, 5.72), T(4, 6.5), T(4, 7.6), {"JAMAL": "cyan"}),
    say("COME ON BRO / YOU'RE LOSING!", T(4, 7.7), T(4, 9.0), END(4), {"LOSING!": "red"}, emoji="😭", emoji_at=T(4, 8.8)),
    say("COME ON / JAMAL", T(5, 13.94), T(5, 14.5), T(5, 14.78), {"JAMAL": "cyan"}),
    say("HE'S KILLING BRO / HE'S WINNING RIGHT NOW!", T(5, 14.78), T(5, 16.3), END(5), {"WINNING": "red"}),
    say("AGAIN / JAMAL!", T(6, 17.72), T(6, 18.5), END(6), {"JAMAL!": "cyan"}, size=1.15),
    say("3, 2, 1...", T(7, 26.32), T(7, 27.9), T(7, 28.22)),
    say("FINISH!", FINISH, FINISH + 0.06, END(7), {"FINISH!": "red"}, size=1.35),
    action("WORLD CHAMPION", SEGS[8]["out"] + 0.03, T(8, 35.0), "red", y=0.15, emoji="🏆", type_dur=0.25),
    say("THAT'S 50...", T(8, 34.08), T(8, 35.3), T(8, 35.5)),
    say("51", T(8, 35.5), T(8, 35.6), END(8), {"51": "red"}, size=1.6),
    action("JAMAL", SEGS[9]["out"] + 0.03, T(9, 40.0), "cyan", y=0.15, emoji="🍜", type_dur=0.2),
    say("AND THIS... / HE HAS", T(9, 37.58), T(9, 39.5), T(9, 40.04)),
    say("45", T(9, 40.04), T(9, 40.2), END(9), {"45": "cyan"}, size=1.6, emoji="💀", emoji_at=T(9, 40.6)),
]
p["captions"] = caps
p["emojis"] = []
p["nameTags"], p["arrows"], p["circles"] = [], [], []

FREEZE = round(SEGS[10]["out"] + 0.55, 3)    # 43.4 s: champion nakataas ang kamao
p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": T(0, 28.24), "type": "red", "duration": 0.2, "zoom": True},
    {"time": SEGS[1]["out"], "type": "glitch", "duration": 0.3, "zoom": False},
    {"time": FINISH, "type": "white", "duration": 0.25, "zoom": True},
    {"time": T(8, 35.5), "type": "red", "duration": 0.2, "zoom": True},     # 51
    {"time": T(9, 40.04), "type": "bw", "duration": 0.45, "zoom": False},   # 45 (talo)
]
for c in [SEGS[i]["out"] for i in range(2, len(SEGS))]:
    if all(abs(c - f["time"]) > 0.2 for f in p["flashes"]):
        p["flashes"].append({"time": c, "type": "white", "duration": 0.07, "zoom": False})
p["flashes"].sort(key=lambda f: f["time"])
p["tints"] = [
    {"start": SEGS[1]["out"], "end": END(1), "color": "cyan", "strength": 0.35},
    {"start": T(4, 7.7), "end": END(4), "color": "red", "strength": 0.12},
    {"start": T(8, 35.5), "end": END(8), "color": "red", "strength": 0.15},
]
p["zooms"] = [
    {"start": T(0, 28.24), "end": END(0), "scale": 1.12, "x": 0.5, "y": 0.35},
    {"start": FINISH, "end": END(7), "scale": 1.12, "x": 0.5, "y": 0.35},
    {"start": T(8, 35.5), "end": END(8), "scale": 1.12, "x": 0.5, "y": 0.45},
    {"start": T(9, 40.04), "end": END(9), "scale": 1.12, "x": 0.5, "y": 0.45},
]
p["ending"] = {"start": FREEZE, "text": "*JAMAL FINALLY MET HIS MATCH*", "emoji": "💀", "color": "#FF5A1F", "style": "skull", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (SEGS[1]["out"], "whoosh_reverse_01", 0.75, 1.39 - SEGS[1]["dur"], SEGS[1]["dur"]),   # rewind
    (T(0, 28.24), "impact_bass_01", 0.5, 0, 0),           # FINISH (hook)
    (T(8, 35.5), "impact_bass_01", 0.55, 0, 0),           # 51 (reveal)
    (T(9, 40.04), "impact_drone-hit_01", 0.5, 0, 0),      # 45 (talo, B&W)
    (FREEZE, "impact_hit-reverb_01", 0.75, 0, 0),         # skull ending
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v, **({"seek": round(sk, 3)} if sk else {}),
                    **({"dur": round(d, 3)} if d else {})} for t, f, v, sk, d in sfx), key=lambda x: x["time"])

# ---------- MUSIC: "Tension -> beat switch" (05), hindi pa nagagamit. Tension habang nagkakainan,
# ang beat switch (11.5 s ng kanta) tumatama sa "FINISH!". Inulit ang 3 bar pagkatapos ng switch para umabot sa dulo.
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/05_tension_beat-switch_88bpm.mp3"]
BAR = 4 * 60 / 88
DROP = song["drop"]
L = DROP + 3 * BAR
mus = ROOT / "results/Jamal_Soba_music.m4a"
src = str(ROOT / song["file"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", src, "-filter_complex",
                f"[0:a]atrim=0:{L:.3f},asetpts=PTS-STARTPTS[a];[1:a]atrim={DROP:.3f}:{L:.3f},asetpts=PTS-STARTPTS[b];"
                f"[a][b]acrossfade=d=0.04:c1=tri:c2=tri", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": "results/Jamal_Soba_music.m4a", "loop": False, "start": 0.0, "delay": round(FINISH - DROP, 3),
              "volume": round(min(10 ** ((-17.0 - song["lufs"]) / 20), 1.0), 3), "duck": 0.45, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions", "dur", p["duration"], "FINISH", FINISH, "music delay", p["music"]["delay"], "freeze", FREEZE)
