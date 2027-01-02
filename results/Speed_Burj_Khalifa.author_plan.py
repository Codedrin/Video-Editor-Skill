"""Speed_Burj_Khalifa: plano (KAI narrator, pill captions, dilaw na quotes, split screen). Music: "Can You Feel My Heart" (20)."""
import sys
sys.path.insert(0, "/home/user/video-editor-skill/python")
from editor.docplan import Doc, YEL, RED  # noqa: E402

d = Doc("Speed_Burj_Khalifa", "/tmp/claude-0/s/821681030344/scratchpad/jan/burj_nar", None)
d.hook(["HIS FACE ON THE", "BURJ KHALIFA?!"], emoji="😱", colors={"BURJ": YEL, "KHALIFA?!": YEL})
d.nar_all({"h": {"iShowSpeed": YEL, "tallest": YEL, "building": YEL}, "n2": {"fireworks": YEL}, "n3": {"surprise.": YEL},
           "n4": {"own": YEL, "brand.": YEL}, "n5": {"couldn't": YEL, "believe": YEL}})
d.quote(3, "Here we go. / This is a little surprise, man.", [1392.1, 1392.3, 1392.4, 1393.4, 1393.6, 1393.7, 1393.9, 1394.0, 1394.7], 1395.1)
d.quote(3, "What? / One year.", [1395.2, 1397.5, 1397.9], size=1.1)
d.quote(5, "It's me on a / Burj Khalifa!", [1416.3, 1416.4, 1416.5, 1416.7, 1416.8, 1417.1], 1418.7)
d.quote(5, "Say wallahi.", [1418.8, 1419.4])
d.quote(7, "That's my Balun!", [1436.0, 1436.2, 1436.3], size=1.15)
d.quote(8, "I just hopped on a / Burj Khalifa!", [1447.5, 1447.8, 1448.0, 1448.2, 1448.2, 1448.5, 1448.7], 1450.3)
d.quote(8, "I just hopped on a / Burj Khalifa!", [1450.4, 1450.8, 1451.0, 1451.2, 1451.3, 1451.4, 1451.6], 1453.2)
d.quote(8, "I JUST HOPPED / ON A BURJ KHALIFA!", [1453.3, 1453.4, 1453.6, 1453.8, 1453.9, 1454.0, 1454.3], size=1.15)
d.quote(9, "Who's on a / Burj Khalifa?", [1462.6, 1463.0, 1463.2, 1463.2, 1463.5], 1467.0)
d.quote(9, "I'm becoming / the biggest.", [1467.5, 1467.5, 1467.7, 1467.9], size=1.1)
# KAI reaksyon
d.gesture(1.0, "shock", 1.5)
d.gesture(d.start(1) + 0.3, "point", 1.6)
d.gesture(d.start(2) + 0.5, "think", 1.6)
d.gesture(d.T(3, 1397.4), "shock", 1.2)
d.gesture(d.start(4) + 0.2, "point", 1.6)
d.gesture(d.T(5, 1416.3), "shock", 1.5)
d.gesture(d.start(6) + 0.1, "laugh", 1.4)
d.gesture(d.T(7, 1436.0), "laugh", 1.3)
d.gesture(d.T(8, 1447.5), "shock", 1.4)
d.gesture(d.T(8, 1453.3), "wave", 1.3)
d.gesture(d.T(9, 1467.1), "laugh", 1.5)
sfx = [(d.start(1), "impact_boom-bass_01", 0.3),          # fireworks
       (d.start(4) - 0.1, "whoosh_soft_01", 0.35), (d.start(5) - 0.1, "whoosh_soft_01", 0.35), (d.start(7) - 0.1, "whoosh_soft_01", 0.35),
       (d.T(5, 1416.3), "impact_bass_01", 0.3)]
fl = [{"time": d.start(1), "type": "white", "duration": 0.08, "zoom": True}, {"time": d.start(5), "type": "white", "duration": 0.08, "zoom": True}]
d.finish("*SPEED ON THE BURJ*", "🔥", "background-music/20_aura_can-you-feel-my-heart-gigachad.mp3", sfx=sfx, flashes=fl)
