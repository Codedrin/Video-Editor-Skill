"""Speed_Dubai_Midnight (Jan 5): DOCUMENTARY/commentary mula sa Dubai New Year's Eve stream (1440p60, walang upscale).
Countdown sa Burj Khalifa, backflip ni Speed pagpatak ng 2027 (pangako kay Jamal), fireworks, at ang reaksyon niya.
Narrator: KAI (boses am_puck).
  h  "At midnight in Dubai, iShowSpeed welcomed 2027 in the most Speed way possible."
  n2 "Speed spent New Year's Eve at the Burj Khalifa, with Jamal by his side."
  n3 "Then the final countdown began."
  n4 "And the whole tower exploded with fireworks."
"""
import sys
sys.path.insert(0, "python")
from editor.docbuild import build  # noqa: E402

SRC = "raw-videos/drive_irl/irl.webm"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/jan/mid_nar"
SEG = [
    (695.2, 701.2, "h", "single", (0.60, 0.60, 1.0, 0.5)),      # 0 HOOK: backflip pagpatak ng 2027
    (573.0, 577.2, "n2", "single", (0.48, 0.50, 1.0, 0.5)),     # 1 Burj + si Speed at Jamal
    (606.3, 609.8, None, "single", (0.62, 0.62, 1.0, 0.5)),     # 2 "Backflip. I backflip and you do your dance."
    (612.0, 616.7, None, "single", (0.60, 0.60, 1.0, 0.5)),     # 3 "One more minute, bro... You ready, Jamal?"
    (676.0, 678.0, "n3", "single", (0.58, 0.58, 1.0, 0.5)),     # 4 countdown
    (682.9, 689.3, None, "single", (0.62, 0.62, 1.0, 0.5)),     # 5 "Six... Four..." -> HAPPY NEW YEAR 2027
    (689.3, 701.0, None, "single", (0.62, 0.62, 1.0, 0.5)),     # 6 Burj naging berde -> BACKFLIP -> sayaw ni Jamal
    (735.0, 737.6, "n4", "single", (0.52, 0.52, 1.0, 0.5)),     # 7 fireworks
    (719.4, 724.7, None, "single", (0.58, 0.58, 1.0, 0.5)),     # 8 "I don't believe it right now."
    (729.5, 733.8, None, "single", (0.60, 0.60, 1.0, 0.5)),     # 9 "It's just beautiful. I'm happy right now."
    (743.3, 751.0, None, "single", (0.66, 0.66, 1.0, 0.5)),     # 10 "Take in the greatness of the new year. 2027, baby."
]
print("ok", build(SRC, SEG, "raw-videos/Speed_Dubai_Midnight_cut.mp4", "results/Speed_Dubai_Midnight.segs.json", NAR))
