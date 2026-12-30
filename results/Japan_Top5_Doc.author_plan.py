"""Japan_Top5_Doc: DOCUMENTARY compilation ("TOP 5 CRAZIEST MOMENTS IN JAPAN", countdown #5 -> #1).
AI narrator (Michael) sa itim na pill na nagpapaliwanag ng bawat moment; mga sinabi ng tao sa dilaw na may "quotes";
malaking numero at label sa bawat #, COUNTDOWN bar (90% sa hook bilang pahiwatig), loop ending.
Mahinang music: "RAPTURE" (14). SFX sa mga nakikitang aksyon lang."""
import json
import subprocess
import sys
from itertools import groupby
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

NAME = "Japan_Top5_Doc"
wp = ROOT / f"renderer/public/work/{NAME}/edit.json"
p = json.loads(wp.read_text())
SEGS = json.loads(Path(__file__).with_name(f"{NAME}.segs.json").read_text())
WORDS = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/s/821681030344/scratchpad/comp/words_doc.json").read_text())
LINES = {
    "h": "The five craziest moments of iShowSpeed in Japan. And number one is insane.",
    "r5": "Number five. Speed rode a decorated horse, in a festival parade.",
    "r4": "Number four. Then Jamal climbed on a horse too, and started singing.",
    "r3": "Number three. While meeting fans, Speed suddenly dropped down, and started breakdancing.",
    "r2": "Number two. A real samurai master showed them how to cut, with a safety sword.",
    "r1": "And number one. It was Speed's turn to become a samurai.",
}
NAR_DUR = {"h": 5.12, "r5": 4.21, "r4": 3.92, "r3": 4.95, "r2": 5.09, "r1": 3.38}
KEY = {"five", "craziest", "insane.", "Japan.", "horse,", "parade.", "Jamal", "singing.", "breakdancing.", "samurai",
       "safety", "sword.", "Speed's", "samurai.", "Number", "number"}
p["watermarkY"] = 0.84
NY, QY = 0.715, 0.6
YEL, RED = "#FFD400", "#FF3B30"


def T(i, src):
    s = SEGS[i]
    return round(s["out"] + (src - s["a"]), 3)


def END(i):
    return round(SEGS[i]["out"] + SEGS[i]["dur"], 3)


def W(text, s, e, color="white"):
    return {"text": text, "start": round(s, 3), "end": round(e, 3), "color": color}


def narration(i):
    """hatiin ang linya sa mga parirala (kuwit/tuldok), oras ayon sa dami ng letra."""
    s = SEGS[i]; k = s["nar"]
    t0, dur = s["out"] + 0.12, NAR_DUR[k]
    chunks, cur = [], []
    for w in LINES[k].split():
        cur.append(w)
        if w[-1] in ".," or len(cur) >= 5:
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    total = sum(len(" ".join(c)) for c in chunks)
    out, t = [], t0
    for j, c in enumerate(chunks):
        d = dur * len(" ".join(c)) / total
        e = t + d if j < len(chunks) - 1 else END(i) - 0.03
        step = d / len(c)
        out.append({"start": round(t - (0.1 if j == 0 else 0), 3), "end": round(e, 3), "y": NY, "style": "narrator",
                    "lines": [[W(w, t + n * step, e, YEL if w in KEY else "white") for n, w in enumerate(c)]]})
        t += d
    return out


def quotes(i, skip=()):
    """mga totoong sinabi: hatiin sa tuldok/tanong o bawat 5 salita; 2 linya kapag >3 salita."""
    ws = [w for w in WORDS if w["seg"] == i and w["text"] not in skip]
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if w["text"][-1] in ".?!" or len(cur) >= 5:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    caps = []
    for j, c in enumerate(out):
        end = out[j + 1][0]["start"] - 0.03 if j + 1 < len(out) else END(i) - 0.03
        txt = [w["text"] for w in c]
        cut = (len(txt) + 1) // 2 if len(txt) > 3 else len(txt)
        lines = [txt[:cut], txt[cut:]] if cut < len(txt) else [txt]
        k, L = 0, []
        for line in lines:
            L.append([W(x, c[k + n]["start"], end, YEL) for n, x in enumerate(line)]); k += len(line)
        caps.append({"start": round(c[0]["start"], 3), "end": round(end, 3), "y": QY, "style": "quote", "lines": L})
    return caps


START = {r: next(s["out"] for s in SEGS if s["rank"] == r) for r in "54321"}
END_R = {r: max(s["out"] + s["dur"] for s in SEGS if s["rank"] == r) for r in "54321"}
CUT2, CUT1 = T(10, 130.1), T(13, 74.97)
FLIP = T(7, 20.2)
SAMURAI = T(14, 85.3)
FREEZE = END(14) - 0.05
TITLES = {"5": ("#5 · FESTIVAL HORSE", "🐴"), "4": ("#4 · JAMAL'S OLD TOWN ROAD", "🤠"),
          "3": ("#3 · SURPRISE BREAKDANCE", "🕺"), "2": ("#2 · THE SAFETY SWORD", "⚔️"), "1": ("#1 · SPEED THE SAMURAI", "⚔️")}

caps = [{"start": 0.0, "end": END(0) - 0.05, "y": 0.19, "style": "normal", "size": 0.9,
         "lines": [[W("TOP", 0, END(0)), W("5", 0, END(0), YEL), W("MOMENTS", 0, END(0))],
                   [W("SPEED", 0, END(0)), W("IN", 0, END(0)), W("JAPAN", 0, END(0), RED)]]}]
for i, s in enumerate(SEGS):
    if s["nar"]:
        caps += narration(i)
for r in "54321":
    t0, (title, em) = START[r], TITLES[r]
    caps.append({"start": round(t0 + 0.02, 3), "end": round(t0 + 0.8, 3), "y": 0.43, "style": "normal", "size": 2.8,
                 "lines": [[W(f"#{r}", t0 + 0.02, t0 + 0.8, YEL)]]})
    caps.append({"start": round(t0 + 0.05, 3), "end": round((END_R[r] if r != "1" else FREEZE) - 0.03, 3), "y": 0.19,
                 "style": "action", "typing": True, "typeDuration": 0.35, "emoji": em, "emojiAt": round(t0 + 0.4, 3),
                 "lines": [[W(w, t0 + 0.05, END_R[r], "white") for w in f"*{title}*".split()]]})
caps += quotes(2) + quotes(4) + quotes(5) + quotes(9) + quotes(14)
caps += [
    {"start": round(FLIP - 0.05, 3), "end": round(FLIP + 1.3, 3), "y": QY, "style": "normal", "emoji": "🤯", "emojiAt": round(FLIP + 0.1, 3),
     "lines": [[W("WAIT", FLIP - 0.05, FLIP + 1.3), W("WHAT?!", FLIP + 0.1, FLIP + 1.3, YEL)]]},
    {"start": round(T(11, 140.0), 3), "end": round(T(11, 141.9), 3), "y": QY, "style": "quote",
     "lines": [[W("What", T(11, 140.0), T(11, 141.9), YEL), W("the", T(11, 140.15), T(11, 141.9), YEL), W("hell?!", T(11, 140.35), T(11, 141.9), YEL)]]},
    {"start": round(T(11, 142.0), 3), "end": round(END(11) - 0.03, 3), "y": QY, "style": "quote", "size": 1.2,
     "lines": [[W("Sensei!", T(11, 142.0), END(11), YEL)]]},
]
p["captions"] = caps
p["emojis"], p["nameTags"], p["arrows"], p["circles"], p["titleCards"], p["stamps"], p["grades"], p["tints"] = [], [], [], [], [], [], [], []
p["flashes"] = [{"time": START[r], "type": "white", "duration": 0.1, "zoom": True} for r in "54321"]
p["flashes"] += [{"time": CUT2, "type": "white", "duration": 0.08, "zoom": True}, {"time": CUT1, "type": "white", "duration": 0.1, "zoom": True},
                 {"time": SAMURAI, "type": "yellow", "duration": 0.15, "zoom": True}]
p["zooms"] = [{"start": s["out"], "end": END(i), "scale": 1.07, "x": 0.5, "y": 0.45} for i, s in enumerate(SEGS) if s["nar"] and i > 0]
p["ending"] = {"start": FREEZE, "text": "*SAMURAI SPEED*", "emoji": "⚔️", "color": YEL, "style": "photo", "freeze": True, "fade": False}


def step(t, v0, v1):
    return [[t, v0], [t + 0.3, v1]]


p["progress"] = [{"start": 0.0, "end": p["duration"], "label": "COUNTDOWN", "color": YEL, "keyframes": [
    [0.0, 88], [END(0) - 0.05, 90], *step(START["5"], 0, 10), *step(START["4"], 10, 30), *step(START["3"], 30, 50),
    *step(START["2"], 50, 70), *step(START["1"], 70, 85), *step(SAMURAI, 85, 100)]}]

S = "sounds/sfx/"
sfx = [(START[r] - 0.2, "whoosh_01", 0.4) for r in "54321"] + [(START[r] + 0.02, "pop_01", 0.45) for r in "54321"]
sfx += [(FLIP - 0.1, "whoosh_soft_01", 0.45), (CUT2 - 0.15, "whoosh_burst_01", 0.5), (CUT2, "impact_snap_01", 0.55),
        (CUT1 - 0.15, "whoosh_burst_01", 0.5), (CUT1, "impact_snap_01", 0.6), (FREEZE, "impact_hit-reverb_01", 0.5)]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])

lib = {s["file"]: s for s in P._library()}
song = lib["background-music/14_phonk_rapture-interworld.mp3"]
total = p["duration"]
g = 10 ** ((-25.0 - song["lufs"]) / 20)
A = "aformat=sample_rates=44100:channel_layouts=stereo"
fc = [f"[0:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.3,afade=t=out:st={total - 0.5:.3f}:d=0.5,{A}[m]"]
mus = ROOT / f"results/{NAME}_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / song["file"]), "-filter_complex", ";".join(fc),
                "-map", "[m]", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": f"results/{NAME}_music.m4a", "loop": False, "start": 0.0, "delay": 0.0, "volume": 1.0, "duck": 0.55, "name": song["name"]}

E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions dur", total, "starts", START, "freeze", FREEZE)
