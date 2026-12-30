"""Jamal_Dumpling_Stickman: COMMENTARY na may 3D STICKMAN narrator (bagong format).
Parehong kuwento at cut ng Jamal_Ate_My_Dumpling, pero ang nagkukuwento ay isang 3D stickman sa kaliwang ibaba
(renderer/src/components/Stickman.tsx): bumubuka ang bibig ayon sa boses ni Michael, kumukumpas habang nagsasalita,
nanonood/nagre-react habang totoong audio ang tumatakbo. Kailangan munang patakbuhin ang Jamal_Ate_My_Dumpling.author_plan.py."""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path("/home/user/video-editor-skill")
sys.path.insert(0, str(ROOT / "python"))
from editor.stickman import envelope  # noqa: E402

SRC, NAME = "Jamal_Ate_My_Dumpling", "Jamal_Dumpling_Stickman"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/dump/nar"
src = ROOT / f"renderer/public/work/{SRC}"
dst = ROOT / f"renderer/public/work/{NAME}"
dst.mkdir(parents=True, exist_ok=True)
for f in ("prepped.mp4", "audio.m4a", "visual.mp4"):
    if not (dst / f).exists():
        shutil.copy(src / f, dst / f)
p = json.loads((src / "edit.json").read_text())
p["name"], p["video"] = NAME, f"work/{NAME}/prepped.mp4"
SEGS = json.loads((ROOT / f"results/{SRC}.segs.json").read_text())

# layout: nasa kaliwang ibaba ang stickman (paa sa 0.97, taas 34% ng frame) kaya itinaas ang narrator captions
for c in p["captions"]:
    if c.get("style") == "narrator":
        c["y"] = 0.585
p["watermarkY"] = 0.9


def S(i):
    return SEGS[i]["out"]


def E(i):
    return SEGS[i]["out"] + SEGS[i]["dur"]


env = envelope([(f"{NAR}/{s['nar']}.wav", s["out"] + 0.12) for s in SEGS if s.get("nar")], p["duration"], p["fps"])
G = [
    (S(0) + 2.7, "point", 1.6),      # "...and he blamed Jamal" -> tumuturo
    (S(2) + 0.2, "think", 1.1),      # "Where did my dumpling go?"
    (S(4) + 0.2, "shrug", 1.3),      # "Chad, did I have a dumpling?"
    (S(5) + 0.2, "point", 1.2),      # "Then he looked at Jamal."
    (S(7) + 0.1, "shrug", 1.3),      # Jamal: "I didn't."
    (S(8) + 1.5, "facepalm", 1.6),   # "I don't know dumpling."
    (S(9) + 0.9, "think", 1.6),      # "something nobody expected happened"
    (S(10) + 0.2, "shock", 1.4),     # lumabas ang bagong dumpling
    (S(12) + 0.3, "point", 1.4),     # "Their driver, Henry..."
    (S(13) + 0.1, "laugh", 1.4),     # "Thank you, Henry."
]
p["stickman"] = [{"start": 0.0, "end": p["duration"], "x": 0.2, "y": 0.985, "size": 0.4, "env": env, "envFps": p["fps"],
                  "facing": 0.25, "color": "#FFD400",
                  "gestures": [{"time": round(t, 3), "type": k, "duration": d} for t, k, d in G]}]
(dst / "edit.json").write_text(json.dumps(p, ensure_ascii=False))
print("ok", NAME, p["duration"])
