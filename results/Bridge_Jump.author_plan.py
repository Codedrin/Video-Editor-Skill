"""Hand-authored na edit ng Bridge_Jump (hook 0-1s = sigaw mula 9.85s, tapos buong video +1.0s)."""
import json
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor import plan as P  # noqa: E402

wp = ROOT / "renderer/public/work/Bridge_Jump/edit.json"
p = json.loads(wp.read_text())


def W(text, s, e, color="white"):
    return {"text": text, "start": s, "end": e, "color": color}


def speech(start, end, lines, y=0.62, size=None):
    c = {"start": start, "end": end, "y": y, "style": "normal", "lines": lines}
    if size:
        c["size"] = size
    return c


def action(text, start, end, color, y=0.27, size=None):
    words = f"*{text}*".split()
    c = {"start": start, "end": end, "y": y, "style": "action", "typing": True,
         "lines": [[W(w, start, end, color) for w in words]]}
    if size:
        c["size"] = size
    return c


caps = [
    # HOOK (flash-forward ng sigaw)
    action("HE WASN'T READY", 0.0, 1.0, "red", y=0.62),
    # "I'm about to jump off the tallest bridge in the world!"
    speech(1.0, 1.94, [[W("I'M", 1.0, 1.22), W("ABOUT", 1.22, 1.32), W("TO", 1.32, 1.44)],
                       [W("JUMP", 1.44, 1.64, "red"), W("OFF", 1.64, 1.8, "red"), W("THE", 1.8, 1.94)]]),
    speech(1.94, 2.86, [[W("TALLEST", 1.94, 2.26, "yellow"), W("BRIDGE", 2.26, 2.68, "yellow")]]),
    speech(2.86, 3.95, [[W("IN", 2.86, 3.22), W("THE", 3.22, 3.36), W("WORLD!", 3.36, 3.64, "green")]]),
    action("WAIT FOR IT", 3.98, 4.35, "red"),
    action("HE ACTUALLY JUMPED", 4.4, 6.25, "green", y=0.22),
    action("FREE FALLING", 6.35, 8.4, "cyan", y=0.62),
    action("SCREAMING FOR HIS LIFE", 10.6, 12.3, "red", y=0.62),
    speech(12.36, 13.6, [[W("WHAT'S", 12.36, 12.82), W("HAPPENING?", 12.82, 13.12, "yellow")]]),
    speech(13.72, 14.7, [[W("WHAT'S", 13.72, 13.94), W("HAPPENING?", 13.94, 14.24, "red")]]),
    speech(14.78, 15.88, [[W("OH", 14.78, 15.06), W("MY", 15.06, 15.28, "magenta"), W("GOSH!", 15.28, 15.64, "magenta")]]),
    action("BACK ON THE BRIDGE", 15.95, 17.6, "green", y=0.62),
    action("BRO IS SHAKING", 17.65, 19.35, "cyan", y=0.62),
    speech(19.42, 20.8, [[W("WAKE", 19.42, 19.96), W("UP", 19.96, 20.22), W("MOM!", 20.22, 20.46, "red")]], y=0.64),
    speech(20.86, 21.85, [[W("WAKE", 20.86, 21.06, "yellow"), W("UP", 21.06, 21.22, "yellow"), W("MOM!", 21.22, 21.44, "red")]], y=0.64, size=1.1),
    speech(21.9, 22.95, [[W("WAKE", 21.9, 22.1, "red"), W("UP", 22.1, 22.34, "red"), W("MOM!", 22.34, 22.64, "red")]], y=0.64, size=1.25),
]
# WAIT FOR IT: mas mahaba, simula sa cut papuntang wide shot
caps[4] = action("WAIT FOR IT", 2.95, 4.3, "red")
caps[2]["end"] = 2.86
p["captions"] = caps

p["emojis"] = [
    {"emoji": "😱", "start": 0.05, "end": 1.0, "x": 0.25, "y": 0.42, "size": 0.17},
    {"emoji": "😱", "start": 10.75, "end": 12.3, "x": 0.27, "y": 0.45, "size": 0.17},
    {"emoji": "🤯", "start": 15.3, "end": 15.88, "x": 0.5, "y": 0.5, "size": 0.16},
    {"emoji": "🥶", "start": 17.7, "end": 19.35, "x": 0.78, "y": 0.5, "size": 0.15},
    {"emoji": "💀", "start": 21.95, "end": 22.95, "x": 0.8, "y": 0.52, "size": 0.15},
]

p["flashes"] = [
    {"time": 0.0, "type": "white", "duration": 0.15, "zoom": True},
    {"time": 0.98, "type": "glitch", "duration": 0.25, "zoom": False},
    {"time": 2.867, "type": "white", "duration": 0.18, "zoom": True},
    {"time": 4.32, "type": "bw", "duration": 0.35, "zoom": False},
    {"time": 6.3, "type": "white", "duration": 0.2, "zoom": True},
    {"time": 10.75, "type": "red", "duration": 0.25, "zoom": True},
    {"time": 12.633, "type": "white", "duration": 0.18, "zoom": True},
    {"time": 15.9, "type": "white", "duration": 0.18, "zoom": True},
    {"time": 21.9, "type": "red", "duration": 0.22, "zoom": False},
]

# bilog + "SPEED" label na sumusunod sa maliit na tumatalon (raw 3.4-5.2s, +1.0)
fall = [(4.4, 0.44, 0.44), (4.6, 0.42, 0.42), (4.8, 0.39, 0.44), (5.0, 0.36, 0.50), (5.2, 0.39, 0.53),
        (5.4, 0.39, 0.54), (5.6, 0.40, 0.53), (5.8, 0.42, 0.53), (6.0, 0.39, 0.58), (6.25, 0.42, 0.61)]
p["circles"] = [{"start": 4.4, "end": 6.28, "keyframes": [{"t": t, "x": x, "y": y} for t, x, y in fall],
                 "size": 0.13, "color": "red"}]
p["nameTags"] = [{"start": 4.45, "end": 6.28, "text": "SPEED", "x": fall[0][1], "y": fall[0][2] - 0.085, "color": "red",
                  "keyframes": [{"t": t, "x": x, "y": y - 0.085} for t, x, y in fall]}]
p["arrows"] = []
p["zooms"] = [
    {"start": 0.0, "end": 0.98, "scale": 1.18, "x": 0.72, "y": 0.27},
    {"start": 10.75, "end": 12.3, "scale": 1.15, "x": 0.72, "y": 0.27},
    {"start": 19.42, "end": 20.8, "scale": 1.08, "x": 0.5, "y": 0.35},
    {"start": 20.86, "end": 21.85, "scale": 1.15, "x": 0.5, "y": 0.35},
    {"start": 21.9, "end": 22.95, "scale": 1.24, "x": 0.5, "y": 0.35},
]
p["tints"] = []
p["ending"] = {"start": 23.0, "text": "*BRO SAW HIS ANCESTORS*", "emoji": "", "color": "#FF5A1F",
               "style": "skull", "freeze": True}

S = "sounds/sfx/"
sfx = [
    (0.0, "impact_boom-bass_01", 0.9),
    (0.02, "typing_keyboard_01", 0.5),       # typing ng hook caption
    (0.9, "glitch_digital-stutter_01", 0.7),  # glitch papunta sa simula
    (2.2, "riser_noise-build_01", 0.55),     # build-up hanggang tumalon (2.12s)
    (2.82, "whoosh_burst_01", 0.8),
    (2.95, "typing_digital_01", 0.45),       # WAIT FOR IT
    (4.25, "whoosh_deep_01", 0.9),           # talon
    (4.32, "impact_hit-reverb_01", 0.85),
    (4.45, "pop_blip_01", 0.6),              # bilog + label
    (6.22, "whoosh_reverse_01", 0.7),
    (6.3, "impact_boom-bass_01", 0.8),       # POV + music drop
    (10.72, "impact_vine-boom_01", 0.9),     # sigaw
    (12.6, "whoosh_soft_01", 0.7),
    (15.3, "pop_stab_01", 0.6),
    (15.86, "whoosh_burst_01", 0.75),
    (17.7, "ding_soft_01", 0.5),
    (19.42, "pop_boop_01", 0.6),
    (20.86, "impact_clap_01", 0.7),
    (21.88, "impact_vine-boom_01", 1.0),     # pangatlong WAKE UP MOM
    (22.85, "whoosh_deep_01", 0.8),          # skull ending
    (23.08, "impact_hit-reverb_01", 1.0),
]
p["sfx"] = [{"time": t, "file": S + f + ".wav", "volume": v} for t, f, v in sfx]

lib = {s["file"]: s for s in P._library()}
song = dict(lib["background-music/02_aura_phonk-hyper-slowed_102bpm.mp3"], loop=True)
m = {"file": song["file"], "loop": True,
     "volume": round(min(10 ** ((P.BED_LUFS - song["lufs"]) / 20), 1.0), 3), "duck": 0.35, "name": song["name"]}
m.update(P._placement(song, 6.3))  # bass drop ng AURA! = paglipat sa POV
p["music"] = m

wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
print("ok", m)
