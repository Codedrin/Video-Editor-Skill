"""Speed_Teaches_Selfie: DOCUMENTARY / storytime style (gaya ng reference na Fake Balun).
AI narrator (Kokoro am_michael) sa itim na pill; totoong sinabi ni Speed sa dilaw na may “quotes”; split screen sa usapan.
Mahinang background music ("Headlights (slowed)", 10) at SFX sa mga nakikitang aksyon. Loop ending (walang fade)."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402
from editor import emoji as E  # noqa: E402

NAME = "Speed_Teaches_Selfie"
wp = ROOT / f"renderer/public/work/{NAME}/edit.json"
p = json.loads(wp.read_text())
SEGS = json.loads(Path(__file__).with_name(f"{NAME}.segs.json").read_text())
p["watermarkY"] = 0.84
NY, QY, QS = 0.715, 0.6, 0.5   # narrator pill, quote (single), quote (split: sa linya ng hati)
YEL, RED = "#FFD400", "#FF3B30"


def T(i, src):
    s = SEGS[i]
    return round(s["out"] + (src - s["a"]), 3)


def END(i):
    return round(SEGS[i]["out"] + SEGS[i]["dur"], 3)


def W(text, s, e, color="white"):
    return {"text": text, "start": round(s, 3), "end": round(e, 3), "color": color}


def nar(text, s, e, colors=None):
    """narrator pill: buong parirala, may kulay ang keyword."""
    ws = text.split()
    step = (e - s) / len(ws)
    return {"start": round(s, 3), "end": round(e, 3), "y": NY, "style": "narrator",
            "lines": [[W(w, s + k * step, e, (colors or {}).get(w, "white")) for k, w in enumerate(ws)]]}


def quote(text, times, end, y=QY, colors=None, size=None):
    """quote: mga salita na lumalabas sa oras ng pagkakasabi (times = simula ng bawat salita, cut-time)."""
    parts = [x.strip() for x in text.split("/")]
    lines, k = [], 0
    for part in parts:
        ws = part.split()
        lines.append([W(w, times[min(k + i, len(times) - 1)], end, (colors or {}).get(w, YEL)) for i, w in enumerate(ws)])
        k += len(ws)
    c = {"start": round(times[0], 3), "end": round(end, 3), "y": y, "style": "quote", "lines": lines}
    if size:
        c["size"] = size
    return c


def ts(i, *src):
    return [T(i, x) for x in src]


caps = [
    # ---------- HOOK (selfie nila = pahiwatig ng payoff) + title
    {"start": 0.0, "end": END(0) - 0.05, "y": 0.13, "style": "normal", "size": 1.05,
     "lines": [[W("SPEED", 0.0, END(0)), W("IN", 0.0, END(0)), W("JAPAN", 0.0, END(0), RED)]]},
    nar("iShowSpeed met a little fan in Japan,", 0.0, 2.5, {"iShowSpeed": YEL, "Japan,": YEL}),
    nar("who didn't know how to take a selfie.", 2.5, END(0) - 0.02, {"selfie.": YEL}),
    # ---------- konteksto
    nar("During his stream,", SEGS[1]["out"] - 0.15, 5.72),
    nar("fans ran up to Speed's car.", 5.72, END(1) - 0.02, {"car.": YEL}),
    quote("Are you my / fan too, bro?", ts(2, 3.2, 3.4, 4.8, 4.9, 5.1, 5.4), END(2) - 0.02, y=QS),
    quote("Bro, here, you're / NOT giving to me.", ts(3, 12.1, 12.6, 12.8, 12.8, 12.9, 13.1, 13.2), T(3, 13.45)),
    quote("He don't know how to / take a picture, bro.", ts(3, 13.5, 13.6, 13.7, 14.1, 14.2, 14.2, 14.3, 14.4, 14.7), END(3) - 0.02,
          colors={"He": "white", "don't": "white", "know": "white", "how": "white", "to": "white", "picture,": YEL}),
    # ---------- twist
    nar("But instead of driving away,", SEGS[4]["out"] - 0.25, 15.05, {"driving": "white"}),
    nar("Speed did something nobody expected.", 15.05, END(4) - 0.02, {"nobody": YEL, "expected.": YEL}),
    # ---------- tinuruan
    quote("Look, look.", ts(5, 15.8, 16.3), T(5, 16.75), y=QS),
    quote("This is how you / take a selfie, G.", ts(5, 16.8, 16.9, 17.0, 17.0, 17.1, 17.2, 17.3, 17.7), T(5, 18.35), y=QS),
    quote("Come here.", ts(5, 18.4, 18.6), END(5) - 0.02, y=QS),
    quote("You gotta / point it UP, bro.", ts(6, 20.5, 20.9, 21.2, 22.3, 22.5, 22.8), END(6) - 0.02),
    quote("Alright, now press / the white one.", ts(7, 24.0, 24.3, 24.3, 24.5, 24.7, 25.1), T(7, 25.35)),
    quote("Press the / white one.", ts(7, 25.4, 25.6, 25.7, 25.8), END(7) - 0.02),
    quote("That's how you take / a selfie, bro.", ts(8, 29.3, 29.7, 29.8, 29.9, 30.0, 30.2, 30.5), END(8) - 0.02,
          colors={"selfie,": "white", "bro.": "white", "That's": YEL}),
    # ---------- sorpresa
    nar("Then the fans had a surprise for him.", SEGS[9]["out"] + 0.05, END(9) - 0.02, {"surprise": YEL}),
    quote("Oh, you give me / one piece!", ts(10, 33.3, 33.7, 33.8, 33.9, 34.0, 34.3), T(10, 34.95)),
    quote("Yes!", ts(10, 35.0), END(10) - 0.05, size=1.2),
]
p["captions"] = caps
p["emojis"], p["nameTags"], p["arrows"], p["circles"], p["titleCards"] = [], [], [], [], []
p["flashes"] = [
    {"time": SEGS[2]["out"], "type": "white", "duration": 0.08, "zoom": False},
    {"time": SEGS[4]["out"], "type": "white", "duration": 0.08, "zoom": False},
    {"time": SEGS[10]["out"], "type": "white", "duration": 0.1, "zoom": True},
]
p["tints"], p["grades"], p["stamps"], p["progress"] = [], [], [], []
# documentary na dahan-dahang zoom sa mga bahaging may narrator
p["zooms"] = [{"start": SEGS[i]["out"], "end": END(i), "scale": 1.07, "x": 0.5, "y": 0.45} for i in (1, 4, 9)]
FREEZE = END(10) - 0.05
p["ending"] = {"start": FREEZE, "text": "*FAN FOR LIFE*", "emoji": "🫶", "color": YEL, "style": "photo", "freeze": True, "fade": False}
S = "sounds/sfx/"
SHUTTER = SEGS[8]["out"]        # "That's how you take a selfie": kuha ang litrato
GIFT = T(10, 33.85)             # inabot ang kahon
sfx = [
    (SEGS[2]["out"] - 0.12, "whoosh_soft_01", 0.4),        # nahati ang screen (split)
    (SEGS[5]["out"] - 2.05, "riser_noise-build_01", 0.22),  # "...nobody expected" -> papunta sa pagtuturo
    (SEGS[5]["out"], "impact_bass_01", 0.45),              # nagsimulang magturo si Speed (split + flash)
    (SHUTTER, "flash_camera-shutter_01", 0.7),             # kuha ang selfie (may white flash)
    (SEGS[10]["out"] - 0.1, "whoosh_soft_01", 0.35),       # lumabas ang regalo
    (GIFT, "pop_01", 0.5),                                 # inabot ang kahon
    (FREEZE, "impact_hit-reverb_01", 0.5),                 # photo freeze
]
p["sfx"] = sorted(({"time": round(t, 3), "file": S + f + ".wav", "volume": v} for t, f, v in sfx), key=lambda x: x["time"])
p["flashes"] += [{"time": SEGS[5]["out"], "type": "white", "duration": 0.08, "zoom": True},
                 {"time": SHUTTER, "type": "white", "duration": 0.14, "zoom": False}]

# ---------- MAHINANG MUSIC (gusto ng user): "Headlights (slowed)" (10), malayo sa ilalim ng boses (-23 LUFS bago i-duck).
# (20 s lang ang "Cool chill flex", kaya mawawala sa gitna; ayaw ng user ng paulit-ulit na loop.)
# Tuloy-tuloy mula sa simula; kasama pa rin ang mga SFX.
lib = {s["file"]: s for s in P._library()}
song = lib["background-music/10_emotional_headlights-slowed.mp3"]
total = p["duration"]
g = 10 ** ((-23.0 - song["lufs"]) / 20)
A = "aformat=sample_rates=44100:channel_layouts=stereo"
fc = [f"[0:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.4,afade=t=out:st={total - 0.5:.3f}:d=0.5,{A}[m]"]
mus = ROOT / f"results/{NAME}_music.m4a"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / song["file"]), "-filter_complex", ";".join(fc),
                "-map", "[m]", "-vn", "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
p["music"] = {"file": f"results/{NAME}_music.m4a", "loop": False, "start": 0.0, "delay": 0.0,
              "volume": 1.0, "duck": 0.6, "name": song["name"]}
E.resolve_emojis(p)
wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", len(caps), "captions dur", p["duration"], "freeze", FREEZE, "sfx", len(sfx))
