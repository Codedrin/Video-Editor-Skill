"""Speed_Dubai_Midnight: plano (KAI narrator, pill captions, dilaw na quotes). Music: "Live Another Day" (17)."""
import sys
sys.path.insert(0, "/home/user/video-editor-skill/python")
from editor.docplan import Doc, YEL, RED  # noqa: E402

d = Doc("Speed_Dubai_Midnight", "/tmp/claude-0/s/821681030344/scratchpad/jan/mid_nar", None)
d.hook(["HOW SPEED STARTED", "2027 IN DUBAI"], emoji="🎆", colors={"2027": YEL, "DUBAI": YEL})
d.nar_all({"h": {"midnight": YEL, "iShowSpeed": YEL, "2027": YEL}, "n2": {"Burj": YEL, "Khalifa,": YEL, "Jamal": YEL},
           "n3": {"countdown": YEL}, "n4": {"fireworks.": YEL}})
d.quote(2, "I backflip and / you do your dance.", [607.4, 607.6, 608.0, 608.2, 608.2, 608.4, 608.5], 609.0)
d.quote(2, "I got you.", [609.4, 609.5, 609.6])
d.quote(3, "One more minute, bro.", [612.1, 612.2, 612.3, 612.6], 614.1)
d.quote(3, "You ready, Jamal?", [616.1, 616.3, 616.5])
d.big(d.T(6, 689.4), d.T(6, 693.5), "HAPPY 2027!", y=0.27, color=YEL, emoji="🎉", size=1.6)
d.big(d.T(6, 696.0), d.T(6, 698.0), "BACKFLIP!", y=0.27, color=YEL, size=1.6)
d.quote(8, "I don't believe it.", [719.6, 719.6, 719.8, 720.2], 722.5)
d.quote(8, "I don't believe it / right now.", [722.6, 723.3, 723.7, 723.7, 724.3, 724.5])
d.quote(9, "It's just beautiful.", [729.7, 730.2, 730.2], 731.7)
d.quote(9, "I'm happy right now.", [731.8, 732.5, 732.8, 733.5])
d.quote(10, "Take in the greatness / of the new year.", [745.2, 745.7, 745.9, 746.0, 746.4, 747.8, 748.0, 748.1], 749.4)
d.quote(10, "2027, baby!", [749.5, 750.8], size=1.2)
# KAI reaksyon
d.gesture(d.T(0, 696.0), "shock", 1.5)
d.gesture(d.start(1) + 0.4, "point", 1.6)
d.gesture(d.T(2, 607.4), "laugh", 1.3)
d.gesture(d.start(4) + 0.1, "think", 1.6)
d.gesture(d.T(6, 689.4), "wave", 1.5)
d.gesture(d.T(6, 696.0), "shock", 1.5)
d.gesture(d.start(7) + 0.2, "point", 1.6)
d.gesture(d.T(9, 731.8), "laugh", 1.4)
d.gesture(d.T(10, 749.5), "wave", 1.4)
sfx = [(d.T(0, 696.0), "whoosh_01", 0.35), (d.T(6, 689.4), "impact_boom-bass_01", 0.3), (d.T(6, 696.0), "whoosh_01", 0.35),
       (d.start(7), "impact_boom-bass_01", 0.3), (d.start(8) - 0.1, "whoosh_soft_01", 0.3)]
fl = [{"time": d.T(6, 689.4), "type": "white", "duration": 0.08, "zoom": True}]
d.finish("*HAPPY 2027*", "🎆", "background-music/17_phonk_live-another-day-kordhell.mp3", sfx=sfx, flashes=fl)
