"""Speed_2027_Message (Jan 8): DOCUMENTARY/commentary mula sa Dubai New Year's Eve stream (1440p60, walang upscale).
Mensahe ni Speed sa fans bago mag-2027 ("Set a goal... write it down"), tapos "Please God, give me a girlfriend".
Narrator: KAI (boses am_puck).
  h  "Right before 2027, iShowSpeed had a message for his fans, and a wish of his own."
  n2 "Minutes before midnight, Speed stopped joking around."
  n3 "Then he made a wish of his own."
  n4 "After that, he read his fans wishes."
"""
import sys
sys.path.insert(0, "python")
from editor.docbuild import build  # noqa: E402

SRC = "raw-videos/drive_irl/irl.webm"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/jan/goal_nar"
SEG = [
    (461.0, 467.0, "h", "single", (0.55, 0.55, 1.0, 0.5)),      # 0 HOOK
    (441.0, 444.3, "n2", "single", (0.66, 0.58, 1.0, 0.5)),     # 1
    (444.3, 449.9, None, "single", (0.58, 0.55, 1.0, 0.5)),     # 2 "Set a goal... What do you want to achieve?"
    (451.3, 459.5, None, "single", (0.55, 0.52, 1.0, 0.5)),     # 3 "Fresh slate... new beginning"
    (461.0, 469.8, None, "single", (0.55, 0.55, 1.0, 0.5)),     # 4 "2027 version of you..."
    (479.2, 485.0, None, "single", (0.55, 0.55, 1.0, 0.5)),     # 5 "Write it down and focus on it."
    (496.7, 500.7, None, "single", (0.55, 0.58, 1.0, 0.5)),     # 6 "You made it past GTA 6."
    (513.0, 516.2, "n3", "single", (0.58, 0.58, 1.0, 0.5)),     # 7
    (516.2, 518.1, None, "single", (0.60, 0.60, 1.0, 0.5)),     # 8 "Please, God, give me a girlfriend."
    (544.6, 547.0, "n4", "single", (0.58, 0.55, 1.0, 0.5)),     # 9
    (547.0, 550.9, None, "single", (0.55, 0.55, 1.0, 0.5)),     # 10 "I want to be a good YouTuber."
    (558.2, 562.0, None, "single", (0.52, 0.52, 1.0, 0.5)),     # 11 "Be better at math... I want to be rich."
    (565.0, 569.3, None, "single", (0.52, 0.52, 1.0, 0.5)),     # 12 "I hope everybody achieve y'all dream."
]
print("ok", build(SRC, SEG, "raw-videos/Speed_2027_Message_cut.mp4", "results/Speed_2027_Message.segs.json", NAR))
