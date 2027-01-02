"""Speed_First_Of_2027 (Jan 7): DOCUMENTARY/commentary mula sa Dubai New Year's Eve stream (1440p60, walang upscale).
"Haven't showered since last year", unang bark, unang backflip, unang SUI ng 2027. Narrator: KAI (boses am_puck).
  h  "iShowSpeed started 2027 by doing all of his firsts of the year, and it got weird fast."
  n2 "A few minutes into 2027, Speed made a confession."
  n3 "After the fireworks, he took it even further."
  n4 "He already did his backflip at midnight."
"""
import sys
sys.path.insert(0, "python")
from editor.docbuild import build  # noqa: E402

SRC = "raw-videos/drive_irl/irl.webm"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/jan/sui_nar"
SEG = [
    (1234.6, 1240.6, "h", "single", (0.66, 0.50, 1.0, 0.5)),     # 0 HOOK: unang SUI
    (933.2, 936.8, "n2", "single", (0.52, 0.50, 1.2, 0.62)),     # 1 Burj, si Speed
    (942.1, 950.6, None, "single", (0.48, 0.48, 1.25, 0.62)),    # 2 "I can't believe I made it to 2027 ... haven't seen a shower since last year."
    (1209.0, 1212.2, "n3", "single", (0.60, 0.64, 1.0, 0.5)),    # 3
    (1215.2, 1223.3, None, "single", (0.66, 0.66, 1.0, 0.5)),    # 4 shower / toothbrush
    (1224.4, 1232.4, None, "single", (0.66, 0.70, 1.0, 0.5)),    # 5 unang bark, "already did my first backflip"
    (695.6, 697.9, "n4", "single", (0.60, 0.60, 1.0, 0.5)),      # 6 flashback: backflip sa midnight
    (1233.2, 1240.2, None, "single", (0.68, 0.48, 1.0, 0.5)),    # 7 "Let me do my first SUI for the year. Suuuu."
    (1251.6, 1259.8, None, "single", (0.40, 0.78, 1.0, 0.5)),    # 8 "Habibi. Habibi. What a performance."
]
print("ok", build(SRC, SEG, "raw-videos/Speed_First_Of_2027_cut.mp4", "results/Speed_First_Of_2027.segs.json", NAR))
