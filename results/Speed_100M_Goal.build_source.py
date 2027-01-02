"""Speed_100M_Goal (Jan 4): DOCUMENTARY/commentary mula sa Dubai New Year's Eve stream (1440p60, walang upscale).
Nagtawaran si Speed sa sarili niyang goal para sa 2027 (100M -> "too far" -> 75 -> 80 -> 100M subs), tapos inasar si Jamal.
Narrator: KAI (boses am_puck).
  h  "iShowSpeed just set his biggest goal for 2027, and even he couldn't believe he said it."
  n2 "Minutes before midnight in Dubai, Speed looked back at his year."
  n3 "Then he set a goal for the new year."
  n4 "Then he picked a goal for Jamal."
"""
import sys
sys.path.insert(0, "python")
from editor.docbuild import build  # noqa: E402

SRC = "raw-videos/drive_irl/irl.webm"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/jan/subs_nar"
SEG = [
    (252.0, 257.8, "h", "single", (0.62, 0.55, 1.0, 0.5)),       # 0 HOOK: "I don't know how I'm gonna get 100 million subs"
    (198.6, 202.8, "n2", "single", (0.60, 0.64, 1.0, 0.5)),      # 1 si Speed at Jamal sa railing
    (202.8, 208.9, None, "single", (0.66, 0.66, 1.0, 0.5)),      # 2 "2026 was a crazy freaking year... stupid crazy... dumb crazy."
    (220.6, 222.6, "n3", "single", (0.42, 0.42, 1.0, 0.5)),      # 3 Burj Khalifa
    (229.7, 241.0, None, "single", (0.60, 0.60, 1.0, 0.5)),      # 4 "Let me set out some goals... 100 million. No, that's crazy... too far. 75."
    (242.1, 243.3, None, "single", (0.62, 0.62, 1.0, 0.5)),      # 5 "I'll say 80."
    (246.5, 250.5, None, "single", (0.58, 0.58, 1.0, 0.5)),      # 6 "100. 2027. I'm going for 100 million subs."
    (252.0, 258.5, None, "single", (0.62, 0.55, 1.0, 0.5)),      # 7 "I'm bragging on YouTube... I don't even know why I said that"
    (268.9, 270.9, "n4", "single", (0.60, 0.55, 1.0, 0.5)),      # 8 kay Jamal
    (283.6, 287.6, None, "split", ((0.32, 0.45, 1.0), (0.85, 0.45, 1.1))),  # 9 "Yo, this year, you're losing weight." / "Okay, sorry."
]
print("ok", build(SRC, SEG, "raw-videos/Speed_100M_Goal_cut.mp4", "results/Speed_100M_Goal.segs.json", NAR))
