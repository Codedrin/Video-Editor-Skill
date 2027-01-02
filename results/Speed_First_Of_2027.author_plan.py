"""Speed_First_Of_2027: plano (KAI narrator, pill captions, dilaw na quotes). Music: "Murder in my mind" (18)."""
import sys
sys.path.insert(0, "/home/user/video-editor-skill/python")
from editor.docplan import Doc, YEL, RED  # noqa: E402

d = Doc("Speed_First_Of_2027", "/tmp/claude-0/s/821681030344/scratchpad/jan/sui_nar", None)
d.hook(["SPEED'S FIRST", "SUI OF 2027"], emoji="🐐", colors={"SUI": YEL, "2027": YEL})
d.nar_all({"h": {"iShowSpeed": YEL, "firsts": YEL, "weird": YEL}, "n2": {"confession.": YEL},
           "n3": {"further.": YEL}, "n4": {"backflip": YEL}})
d.quote(2, "I can't believe I / made it to 2027.", [942.2, 942.4, 942.5, 942.6, 942.7, 942.9, 943.0, 943.1, 943.2], 945.4)
d.quote(2, "You know what's so crazy?", [946.5, 946.7, 946.8, 946.9, 947.0], 948.6)
d.quote(2, "I haven't seen a shower / since last year.", [948.7, 949.1, 949.3, 949.4, 949.5, 949.7, 950.0, 950.3], size=1.1)
d.quote(4, "Now I really haven't took / a shower since last year.", [1215.3, 1215.8, 1216.3, 1216.5, 1216.8, 1216.9, 1217.0, 1217.3, 1217.5, 1217.8], 1218.9)
d.quote(4, "I haven't brushed my teeth / since last year.", [1219.0, 1219.2, 1219.3, 1219.4, 1219.6, 1219.8, 1219.9, 1220.1], 1222.8)
d.quote(4, "That's crazy.", [1222.9, 1223.1])
d.quote(5, "I haven't barked / since last year.", [1224.5, 1224.7, 1224.9, 1225.1, 1225.3, 1225.5], 1226.0)
d.quote(5, "First bark of the year.", [1226.1, 1226.4, 1227.4, 1228.0, 1228.1], 1228.3)
d.quote(5, "Wait, I already did my / first backflip for the year.", [1228.4, 1230.9, 1231.0, 1231.1, 1231.2, 1231.3, 1231.5, 1232.0, 1232.1, 1232.2])
d.quote(7, "Let me do my first / SUI for the year.", [1233.3, 1233.5, 1234.1, 1234.1, 1234.3, 1234.5, 1234.8, 1235.8, 1235.9], 1237.4)
d.big(d.T(7, 1237.6), d.T(7, 1239.6), "SIUUU!", y=0.27, color=YEL, emoji="🐐", size=1.8)
d.quote(8, "Habibi.", [1252.1], 1254.1, size=1.2)
d.quote(8, "Habibi.", [1254.2], 1258.0, size=1.2)
d.quote(8, "What a performance.", [1258.1, 1258.6, 1258.7])
# KAI reaksyon
d.gesture(d.T(0, 1237.6), "shock", 1.4)
d.gesture(d.start(1) + 0.3, "think", 1.5)
d.gesture(d.T(2, 948.7), "facepalm", 1.8)
d.gesture(d.start(3) + 0.2, "point", 1.4)
d.gesture(d.T(4, 1219.0), "facepalm", 1.5)
d.gesture(d.T(5, 1226.1), "laugh", 1.6)
d.gesture(d.start(6) + 0.1, "point", 1.4)
d.gesture(d.T(7, 1237.6), "shock", 1.5)
d.gesture(d.T(8, 1252.1), "wave", 1.4)
d.gesture(d.T(8, 1258.1), "laugh", 1.4)
sfx = [(d.start(6) - 0.1, "whoosh_reverse_01", 0.3), (d.end(6) - 0.1, "whoosh_reverse_01", 0.25),
       (d.T(7, 1237.6), "impact_bass_01", 0.3)]
fl = [{"time": d.T(7, 1237.6), "type": "white", "duration": 0.08, "zoom": True}]
d.finish("*FIRSTS OF 2027*", "🐐", "background-music/18_phonk_murder-in-my-mind-kordhell.mp3", sfx=sfx, flashes=fl)
