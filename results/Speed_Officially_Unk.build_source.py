"""Speed_Officially_Unk (Jan 6): DOCUMENTARY/commentary mula sa Dubai New Year's Eve stream (1440p60, walang upscale).
Si Speed (22 na ngayong taon) vs si Jamal (magiging 18): "I'm Unk", "he never had a girlfriend", "Is Unk 25 plus?".
Narrator: KAI (boses am_puck).
  h  "iShowSpeed is turning 22 this year, and on New Year's night, he finally admitted it."
  n2 "Right after midnight, Speed found out Jamal is turning 18."
  n3 "Then he told the whole chat Jamal's secret."
  n4 "A few minutes later, he brought it up again."
"""
import sys
sys.path.insert(0, "python")
from editor.docbuild import build  # noqa: E402

SRC = "raw-videos/drive_irl/irl.webm"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/jan/unk_nar"
SEG = [
    (1295.8, 1301.8, "h", "single", (0.72, 0.74, 1.0, 0.5)),     # 0 HOOK: "I'm officially unk"
    (1001.0, 1005.0, "n2", "single", (0.74, 0.76, 1.25, 0.62)),  # 1 fireworks, si Speed sa railing
    (1005.0, 1008.1, None, "single", (0.76, 0.76, 1.25, 0.62)),  # 2 "Damn, you turning 18? ... I'm turning 22, bro."
    (1008.7, 1016.2, None, "single", (0.62, 0.60, 1.0, 0.5)),    # 3 "You unk for real... YouTube for 10 years"
    (1033.2, 1036.2, None, "single", (0.78, 0.78, 1.3, 0.65)),   # 4 "You about to be a grown man."
    (1036.2, 1037.7, "n3", "single", (0.78, 0.78, 1.3, 0.65)),   # 5
    (1037.7, 1044.7, None, "single", (0.80, 0.80, 1.3, 0.65)),   # 6 "He never had a girlfriend... I never had one either."
    (1318.4, 1321.4, "n4", "single", (0.76, 0.76, 1.0, 0.5)),    # 7
    (1295.8, 1306.0, None, "single", (0.72, 0.74, 1.0, 0.5)),    # 8 "I'm officially unk. ... You unk too. ... I ain't unk yet."
    (1309.9, 1315.6, None, "single", (0.62, 0.66, 1.0, 0.5)),    # 9 "You about to be 18, bro. You can legally do things."
    (1325.3, 1330.0, None, "single", (0.76, 0.76, 1.0, 0.5)),    # 10 "Is unk 25 plus or no?"
]
print("ok", build(SRC, SEG, "raw-videos/Speed_Officially_Unk_cut.mp4", "results/Speed_Officially_Unk.segs.json", NAR))
