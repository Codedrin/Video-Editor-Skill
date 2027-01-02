"""Speed_100M_Goal: plano (KAI narrator, pill captions, dilaw na quotes, malaking numero sa tawaran). Music: "Metamorphosis" (15)."""
import sys
sys.path.insert(0, "/home/user/video-editor-skill/python")
from editor.docplan import Doc, YEL, RED  # noqa: E402

d = Doc("Speed_100M_Goal", "/tmp/claude-0/s/821681030344/scratchpad/jan/subs_nar", None)
d.hook(["SPEED'S 2027 GOAL", "IS INSANE"], emoji="🤯", colors={"2027": YEL, "INSANE": RED})
d.nar_all({"h": {"iShowSpeed": YEL, "biggest": YEL, "goal": YEL}, "n2": {"midnight": YEL, "Dubai,": YEL},
           "n3": {"goal": YEL}, "n4": {"Jamal.": YEL}})
d.quote(2, "2026 was a crazy / freaking year, bro.", [202.9, 203.4, 203.6, 203.7, 204.2, 204.5, 205.0], 205.6)
d.quote(2, "I went stupid crazy.", [205.7, 206.1, 206.3, 206.5], 208.1)
d.quote(2, "I went dumb crazy.", [208.2, 208.2, 208.4, 208.6])
d.quote(4, "Let me set out / some goals for myself.", [229.8, 229.9, 230.0, 230.2, 230.2, 230.4, 230.6, 230.7], 232.4)
d.quote(4, "2027...", [232.5], 233.9)
d.quote(4, "No, no, / that's crazy.", [235.3, 235.6, 235.7, 236.0], 236.7)
d.quote(4, "That's too far.", [236.8, 237.1, 237.2], 239.4)
d.quote(6, "I'm going for / 100 million subs.", [249.3, 249.4, 249.5, 249.7, 250.0, 250.2], size=1.1)
d.quote(7, "Stupid crazy.", [253.6, 254.0], 254.9)
d.quote(7, "I don't know how I'm gonna / get 100 million subs.", [255.0, 255.1, 255.2, 255.3, 255.5, 255.6, 255.7, 255.8, 256.0, 256.2], 256.4)
d.quote(7, "I don't even know / why I said that.", [256.5, 256.6, 256.6, 256.7, 256.8, 257.0, 257.1])
d.quote(9, "Yo, this year, / you're losing weight.", [283.7, 284.2, 284.7, 285.0, 285.1, 285.3], 286.8, size=1.1)
d.quote(9, "Okay, sorry.", [286.9, 287.3])
# malalaking numero habang nagtatawaran
for src, txt, col in [(234.0, "100M?!", YEL), (239.5, "75M", "white"), (242.7, "80M", "white"), (246.8, "100M!", YEL)]:
    i = 4 if src < 241 else (5 if src < 244 else 6)
    t0 = d.T(i, src)
    d.big(t0, min(t0 + 1.2, d.end(i) - 0.03), txt, y=0.27, color=col, size=1.9)
# KAI reaksyon
d.gesture(1.2, "shock", 1.4)
d.gesture(d.start(1) + 0.4, "think", 1.6)
d.gesture(d.T(2, 206.3), "laugh", 1.3)
d.gesture(d.start(3) + 0.2, "point", 1.4)
d.gesture(d.T(4, 234.0), "shock", 1.3)
d.gesture(d.T(4, 239.5), "shrug", 1.3)
d.gesture(d.T(6, 249.3), "shock", 1.4)
d.gesture(d.T(7, 256.5), "facepalm", 1.5)
d.gesture(d.start(8) + 0.2, "point", 1.4)
d.gesture(d.T(9, 285.0), "laugh", 1.8)
sfx = [(d.T(4, 234.0), "pop_01", 0.45), (d.T(4, 239.5), "pop_01", 0.4), (d.T(5, 242.7), "pop_01", 0.4), (d.T(6, 246.8), "impact_bass_01", 0.35)]
fl = [{"time": d.T(6, 246.8), "type": "white", "duration": 0.08, "zoom": True}]
d.finish("*100M OR NOTHING*", "🔥", "background-music/15_phonk_metamorphosis-interworld.mp3", sfx=sfx, flashes=fl)
