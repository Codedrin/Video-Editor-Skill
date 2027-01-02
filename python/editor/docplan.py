"""Plano (edit.json) para sa documentary/commentary na may KAI (2D anime narrator, boses ng narration):
narrator pill captions, dilaw na "quote" captions para sa totoong sinabi, hook title, SFX, mahinang music, loop ending.

Gamit (sa results/X.author_plan.py):
    from editor.docplan import Doc
    d = Doc("X", nar_dir, lines)
    d.hook(["LINE 1", "LINE 2"], emoji="😱", colors={...})
    d.nar_all(keys={"h": {...}})          # lahat ng narration segment
    d.quote(seg_i, "Text / line 2", [src times...]) ...
    d.gesture(time, "shock", 1.4) ...
    d.finish(ending="*TEXT*", emoji="🔥", song="background-music/...mp3", sfx=[...])
"""
import json
import subprocess
from pathlib import Path

from . import emoji as E
from . import plan as P
from .stickman import envelope

ROOT = Path(__file__).resolve().parents[2]
YEL, RED, CYAN = "#FFD400", "#FF3B30", "#7FDBFF"


def W(text, s, e, color="white"):
    return {"text": text, "start": round(s, 3), "end": round(e, 3), "color": color}


class Doc:
    NY, QY, QT, QB = 0.55, 0.47, 0.37, 0.56  # narrator, quote (single), split itaas, split ibaba

    def __init__(self, name, nar_dir, lines):
        self.name, self.nar_dir, self.lines = name, nar_dir, lines
        self.wp = ROOT / f"renderer/public/work/{name}/edit.json"
        self.p = json.loads(self.wp.read_text())
        self.S = json.loads((ROOT / f"results/{name}.segs.json").read_text())
        self.caps, self.G = [], []
        self.p["watermarkY"] = 0.9
        self.p["captions"] = []

    # ---- oras
    def T(self, i, src):
        return round(self.S[i]["out"] + (src - self.S[i]["a"]), 3)

    def start(self, i):
        return self.S[i]["out"]

    def end(self, i):
        return round(self.S[i]["out"] + self.S[i]["dur"], 3)

    def ts(self, i, *src):
        return [self.T(i, x) for x in src]

    # ---- captions
    def _nar(self, text, s, e, colors):
        ws = text.split()
        step = (e - s) / len(ws)
        row = [W(w, s + k * step, e, colors.get(w, "white")) for k, w in enumerate(ws)]
        lines = [row[j:j + 4] for j in range(0, len(row), 4)] if len(ws) > 5 else [row]
        return {"start": round(s, 3), "end": round(e, 3), "y": self.NY, "style": "narrator", "lines": lines}

    def nar_all(self, colors=None):
        """hatiin ang bawat narration sa 1-2 bahagi (sa kuwit/tuldok) ayon sa haba ng letra."""
        colors = colors or {}
        meta = json.loads((Path(self.nar_dir) / "lines.json").read_text())
        for i, s in enumerate(self.S):
            k = s.get("nar")
            if not k:
                continue
            text, dur = meta[k]["text"], meta[k]["dur"]
            t0, t1 = s["out"] + 0.08, self.end(i) - 0.02
            ws = text.split()
            cut = None
            if len(ws) > 7:  # hatiin sa pinakamalapit na kuwit sa gitna
                cands = [j + 1 for j, w in enumerate(ws[:-1]) if w[-1] in ",."]
                cut = min(cands, key=lambda j: abs(j - len(ws) / 2)) if cands else len(ws) // 2
            parts = [ws] if not cut else [ws[:cut], ws[cut:]]
            total = sum(len(" ".join(x)) for x in parts)
            t = t0
            for j, part in enumerate(parts):
                d = (dur * len(" ".join(part)) / total) if j < len(parts) - 1 else None
                e = t + d if d else t1
                self.caps.append(self._nar(" ".join(part), t, e, colors.get(k, {})))
                t = e

    def quote(self, i, text, src_times, end_src=None, y=None, color=YEL, size=None):
        times = self.ts(i, *src_times)
        end = self.T(i, end_src) if end_src else self.end(i) - 0.03
        if y is None:
            y = self.QT if self.S[i]["layout"] == "split" else self.QY
        parts, k, lines = [x.strip() for x in text.split("/")], 0, []
        for part in parts:
            ws = part.split()
            lines.append([W(w, times[min(k + n, len(times) - 1)], end, color) for n, w in enumerate(ws)])
            k += len(ws)
        c = {"start": round(times[0], 3), "end": round(end, 3), "y": y, "style": "quote", "lines": lines}
        if size:
            c["size"] = size
        self.caps.append(c)

    def hook(self, rows, emoji=None, colors=None, i=0):
        e = self.end(i) - 0.05
        colors = colors or {}
        c = {"start": 0.0, "end": e, "y": 0.11, "style": "normal", "size": 1.0,
             "lines": [[W(w, 0, e, colors.get(w, "white")) for w in r.split()] for r in rows]}
        if emoji:
            c["emoji"], c["emojiAt"] = emoji, 0.3
        self.caps.append(c)

    def big(self, t0, t1, text, y=0.3, color=YEL, emoji=None, size=1.2):
        c = {"start": round(t0, 3), "end": round(t1, 3), "y": y, "style": "normal", "size": size,
             "lines": [[W(w, t0, t1, color) for w in text.split()]]}
        if emoji:
            c["emoji"], c["emojiAt"] = emoji, round(t0 + 0.1, 3)
        self.caps.append(c)

    def gesture(self, t, kind, dur=1.3):
        self.G.append({"time": round(t, 3), "type": kind, "duration": dur})

    # ---- tapusin
    def finish(self, ending, ending_emoji, song, sfx=(), flashes=(), zooms_on_nar=True, music_lufs=-25.0, duck=0.55):
        p = self.p
        p["captions"] = self.caps
        for k in ("emojis", "nameTags", "arrows", "circles", "titleCards", "tints", "grades", "stamps", "progress"):
            p[k] = []
        p["zooms"] = [{"start": s["out"], "end": self.end(i), "scale": 1.06, "x": 0.5, "y": 0.45}
                      for i, s in enumerate(self.S) if zooms_on_nar and s.get("nar") and i > 0 and s["layout"] == "single"]
        freeze = self.end(len(self.S) - 1) - 0.05
        p["flashes"] = list(flashes)
        p["ending"] = {"start": freeze, "text": ending, "emoji": ending_emoji, "color": YEL, "style": "photo", "freeze": True, "fade": False}
        base = [(freeze, "impact_hit-reverb_01", 0.5)]
        p["sfx"] = sorted(({"time": round(t, 3), "file": f"sounds/sfx/{f}.wav", "volume": v} for t, f, v in [*sfx, *base]),
                          key=lambda x: x["time"])
        env = envelope([(f"{self.nar_dir}/{s['nar']}.wav", s["out"] + 0.12) for s in self.S if s.get("nar")], p["duration"], p["fps"])
        p["stickman"] = [{"start": 0.0, "end": p["duration"], "x": 0.22, "y": 1.02, "size": 0.36, "env": env, "envFps": p["fps"],
                          "char": "kai", "art": "chars/kai_base.png", "gestures": sorted(self.G, key=lambda g: g["time"])}]
        lib = {s["file"]: s for s in P._library()}
        sg = lib[song]
        total = p["duration"]
        g = 10 ** ((music_lufs - sg["lufs"]) / 20)
        A = "aformat=sample_rates=44100:channel_layouts=stereo"
        fc = f"[0:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume={g:.3f},afade=t=in:d=0.4,afade=t=out:st={total - 0.5:.3f}:d=0.5,{A}[m]"
        mus = ROOT / f"results/{self.name}_music.m4a"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / song), "-filter_complex", fc, "-map", "[m]", "-vn",
                        "-c:a", "aac", "-b:a", "256k", str(mus)], check=True)
        p["music"] = {"file": f"results/{self.name}_music.m4a", "loop": False, "start": 0.0, "delay": 0.0, "volume": 1.0,
                      "duck": duck, "name": sg["name"]}
        E.resolve_emojis(p)
        self.wp.write_text(json.dumps(p, ensure_ascii=False, indent=1))
        print("ok", self.name, len(self.caps), "captions", total, "s")
        return freeze
