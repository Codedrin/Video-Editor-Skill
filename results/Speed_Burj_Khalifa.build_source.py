"""Speed_Burj_Khalifa (Jan 3): DOCUMENTARY/commentary mula sa Dubai New Year's Eve stream (1440p60, walang upscale).
Pagkatapos ng fireworks, ipinakita sa Burj Khalifa ang sariling brand ni Speed. Narrator: KAI (boses am_puck).
  h  "iShowSpeed was celebrating New Year's in Dubai, when the tallest building in the world surprised him."
  n2 "It was New Year's Eve, and Speed watched the fireworks at the Burj Khalifa."
  n3 "But after midnight, his team had one more surprise."
  n4 "The Burj Khalifa lit up with his own brand."
  n5 "Speed couldn't believe what he was seeing."
"""
import sys
sys.path.insert(0, "python")
from editor.docbuild import build  # noqa: E402

SRC = "raw-videos/drive_irl/irl.webm"
NAR = "/tmp/claude-0/s/821681030344/scratchpad/jan/burj_nar"
SEG = [
    (1445.6, 1451.6, "h", "single", (0.51, 0.56, 1.0, 0.5)),     # 0 HOOK: hawak ang mukha, nasa likod ang Burj
    (1045.0, 1049.2, "n2", "single", (0.55, 0.55, 1.0, 0.5)),    # 1 fireworks sa Burj Khalifa
    (1386.4, 1391.9, "n3", "single", (0.62, 0.62, 1.0, 0.5)),    # 2 si Speed sa railing
    (1391.9, 1398.4, None, "single", (0.55, 0.55, 1.0, 0.5)),    # 3 "Here we go. This is a little surprise, man. What? One year."
    (1400.6, 1403.2, "n4", "split", ((0.45, 0.45, 1.0), (0.80, 0.45, 1.2))),  # 4 ang brand sa Burj
    (1415.8, 1420.3, None, "split", ((0.45, 0.45, 1.0), (0.75, 0.45, 1.0))),  # 5 "It's me on a Burj Khalifa. Say walaahi."
    (1426.4, 1428.6, "n5", "single", (0.50, 0.50, 1.0, 0.5)),    # 6 nakangiti, Burj sa likod
    (1433.6, 1437.3, None, "split", ((0.47, 0.45, 1.0), (0.82, 0.45, 1.0))),  # 7 "That's my balloon."
    (1446.0, 1454.7, None, "single", (0.51, 0.60, 1.0, 0.5)),    # 8 "I just hopped on a Burj Khalifa" x3
    (1462.3, 1469.8, None, "single", (0.45, 0.45, 1.0, 0.5)),    # 9 "Who's on a Burj Khalifa? ... I'm becoming the biggest."
]
print("ok", build(SRC, SEG, "raw-videos/Speed_Burj_Khalifa_cut.mp4", "results/Speed_Burj_Khalifa.segs.json", NAR))
