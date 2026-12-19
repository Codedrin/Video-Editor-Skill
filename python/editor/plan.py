"""Step 3: gumawa ng edit.json (timeline ng captions, emoji, flashes, SFX, ending).

Ang edit.json ay puwedeng i-edit nang mano-mano bago i-render: dito ilalagay ang
arrows, tracking circles, name tags, title cards at iba pang detalye.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

from .common import AUDIO_EXT, MUSIC_DIR, ROOT, SFX_DIR, duration, read_json

# ---------------------------------------------------------------- keywords
POSITIVE = set("""
yes yeah yep yo lets let's go win won winner finally found good great nice love loved
thank thanks amazing awesome perfect best happy wow w goat fire clean cleaned beautiful
oo opo panalo salamat galing ganda sarap ayos astig solid lodi idol saya nanalo nakuha
""".split())
NEGATIVE = set("""
no not don't dont can't cant won't wont never gone lost hell damn stop wait wrong broke
broken dead die died fail failed bad worst hate scared crazy mad angry fight hit hurt
hindi wala ayaw patay sira bawal takot galit sakit talo nawala lagot hala putek grabe
""".split())
EMOTIONAL = set("""
life heart miss sorry family mom mother dad father cry crying dream dreams proud
mahal buhay pamilya nanay tatay iyak pangarap puso
""".split())
STOP = set("""
the a an and or but so to of in on at for with is are was were be been am i you he she
it we they me my your his her our their this that these those do does did have has had
just like um uh oh ah ang ng sa na ay si ni mga ko mo niya ka ako ikaw siya kami tayo
sila ito iyan iyon po ba pa din rin lang naman
it's i'm that's what's you're we're they're there's here's he's she's i'll you'll we'll i've you've
can will would could should what when where who how why then than there here also very really
""".split())

EMOJI_RULES = [
    (r"\b(haha+|hahaha+|lol|lmao|funny|tawa|joke)\b", "😂"),
    (r"\b(love|mahal|heart|puso)\b", "❤️"),
    (r"\b(cry|crying|sad|iyak|umiyak)\b", "😭"),
    (r"\b(fire|hot|init|lit)\b", "🔥"),
    (r"\b(dead|died|patay|skull)\b", "💀"),
    (r"\b(omg|grabe|shock|shocked)\b", "😱"),
    (r"\b(money|pera|cash|rich|dollars?|pesos?)\b", "💰"),
    (r"\b(crazy|insane|mind)\b", "🤯"),
    (r"\b(think|thinking|maybe|siguro|baka)\b", "🤔"),
    (r"\b(look|looking|tingnan|see)\b", "👀"),
    (r"\b(cold|lamig)\b", "🥶"),
    (r"\b(goat|best)\b", "🐐"),
]

# Pangalan ng SFX file -> uri (hinahanap sa filename sa sounds/sfx/)
SFX_KEYS = {
    "whoosh": ["whoosh", "swoosh", "swish", "transition"],
    "flash": ["flash", "camera", "shutter"],
    "impact": ["impact", "boom", "hit", "punch", "bass", "thud"],
    "pop": ["pop", "bubble"],
    "ding": ["ding", "bell", "chime"],
    "typing": ["typing", "type", "keyboard"],
    "riser": ["riser", "rise", "build"],
    "glitch": ["glitch", "static"],
}
# NOTE: "click" ay sakop ng typing


def _clean(w: str) -> str:
    return re.sub(r"[^\w']", "", w.lower())


def _sentiment(words: list[str]) -> str:
    c = [_clean(w) for w in words]
    if any(w in NEGATIVE for w in c):
        return "negative"
    if any(w in EMOTIONAL for w in c):
        return "emotional"
    if any(w in POSITIVE for w in c):
        return "positive"
    return "neutral"


SENT_COLOR = {"positive": "green", "negative": "red", "emotional": "magenta", "neutral": "yellow"}


# ---------------------------------------------------------------- captions
def _phrases(words: list[dict], max_words: int = 5, gap: float = 0.3) -> list[list[dict]]:
    out, cur = [], []
    for w in words:
        if cur and (
            len(cur) >= max_words
            or w["start"] - cur[-1]["end"] > gap
            or re.search(r"[.!?,]$", cur[-1]["text"])
            or cur[-1].get("eos")
        ):
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def _split_lines(phrase: list[dict], max_chars: int = 18) -> list[list[dict]]:
    if len(phrase) <= 4 and sum(len(w["text"]) + 1 for w in phrase) <= max_chars + 1:
        return [phrase]
    best, best_score = 1, 1e9
    for i in range(1, len(phrase)):
        a = sum(len(w["text"]) + 1 for w in phrase[:i])
        b = sum(len(w["text"]) + 1 for w in phrase[i:])
        score = abs(a - b) + (0 if re.search(r"[,.!?]$", phrase[i - 1]["text"]) else 3)
        if score < best_score:
            best, best_score = i, score
    return [phrase[:best], phrase[best:]]


def _color_line(line: list[dict], sentiment: str) -> list[dict]:
    cleaned = [_clean(w["text"]) for w in line]
    colors = ["white"] * len(line)
    line_sent = _sentiment([w["text"] for w in line])
    # kulay ng keyword: ayon sa emosyon ng linyang ito; dilaw kung neutral
    accent = SENT_COLOR[line_sent] if line_sent != "neutral" else SENT_COLOR[sentiment]
    if line_sent == "neutral" and len(line) > 1:
        accent = SENT_COLOR["neutral"]
    if len(line) <= 2 and line_sent != "neutral":
        colors = [SENT_COLOR[line_sent]] * len(line)
    elif len(line) == 1:
        colors = [accent]
    else:
        # keyword: salitang nasa listahan, kung wala ang pinakamahabang hindi stopword
        cand = [i for i, c in enumerate(cleaned) if c in POSITIVE | NEGATIVE | EMOTIONAL]
        if not cand:
            cand = sorted(
                (i for i, c in enumerate(cleaned) if c not in STOP and len(c) >= 4),
                key=lambda i: -len(cleaned[i]),
            )[:1]
        for i in cand[:2]:
            colors[i] = accent
            # isama ang "THE"/"MY" bago ang keyword (hal. "THE REVERSE", "MY MISSION")
            if i > 0 and cleaned[i - 1] in {"the", "my", "your", "his", "her", "so", "too", "very"}:
                colors[i - 1] = accent
    return [
        {"text": w["text"].upper().strip(), "start": w["start"], "end": w["end"], "color": c}
        for w, c in zip(line, colors)
    ]


def build_captions(words: list[dict], total: float) -> list[dict]:
    caps = []
    phrases = _phrases(words)
    for i, ph in enumerate(phrases):
        start = ph[0]["start"]
        nxt = phrases[i + 1][0]["start"] if i + 1 < len(phrases) else total
        end = min(ph[-1]["end"] + 0.35, nxt)
        sent = _sentiment([w["text"] for w in ph])
        lines = [_color_line(l, sent) for l in _split_lines(ph)]
        caps.append({
            "start": round(start, 3), "end": round(end, 3), "y": 0.5,
            "style": "normal", "sentiment": sent, "lines": lines,
        })
    return caps


# ---------------------------------------------------------------- face-aware placement
def place_captions(caps: list[dict], video: Path) -> None:
    """Ilayo ang caption sa mukha: default Y=50%, ibaba sa 62% o itaas sa 38% kapag may mukha."""
    try:
        import cv2
    except ImportError:
        return
    cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    cap = cv2.VideoCapture(str(video))
    for c in caps:
        t = (c["start"] + c["end"]) / 2
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, frame = cap.read()
        if not ok:
            continue
        h, w = frame.shape[:2]
        small = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (w // 3, h // 3))
        faces = cascade.detectMultiScale(small, 1.15, 5, minSize=(30, 30))
        nlines = len(c["lines"])
        band = (0.5 - 0.03, 0.5 + 0.03 + 0.045 * (nlines - 1))
        hit = [
            (y / small.shape[0], (y + fh) / small.shape[0])
            for (x, y, fw, fh) in faces
            if not ((y + fh) / small.shape[0] < band[0] or y / small.shape[0] > band[1])
        ]
        if hit:
            face_center = sum((a + b) / 2 for a, b in hit) / len(hit)
            c["y"] = 0.64 if face_center < 0.55 else 0.36
    cap.release()


# ---------------------------------------------------------------- scenes & flashes
def scene_cuts(video: Path, threshold: float = 0.3) -> list[float]:
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(video), "-vf",
         f"select='gt(scene,{threshold})',showinfo", "-an", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    cuts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", out)]
    merged = []
    for c in cuts:
        if not merged or c - merged[-1] > 0.5:
            merged.append(round(c, 3))
    return merged


def _caption_at(caps: list[dict], t: float) -> dict | None:
    return next((c for c in caps if c["start"] - 0.5 <= t <= c["end"] + 0.5), None)


def build_flashes(cuts: list[float], caps: list[dict], total: float, min_gap: float = 2.5) -> list[dict]:
    flashes, last = [], -10.0
    for t in cuts:
        if t - last < min_gap or t > total - 3:
            continue
        c = _caption_at(caps, t)
        sent = c["sentiment"] if c else "neutral"
        kind = {"negative": "red", "positive": "green", "emotional": "bw"}.get(sent, "white")
        flashes.append({"time": t, "type": kind, "duration": 0.4 if kind == "bw" else 0.18, "zoom": True})
        last = t
    return flashes


# ---------------------------------------------------------------- emoji
def build_emojis(caps: list[dict], min_gap: float = 5.0) -> list[dict]:
    out, last = [], -10.0
    for c in caps:
        text = " ".join(w["text"].lower() for l in c["lines"] for w in l)
        for pat, emo in EMOJI_RULES:
            if re.search(pat, text) and c["start"] - last >= min_gap:
                y = c["y"] - 0.085 if c["y"] >= 0.45 else c["y"] + 0.085 + 0.055 * len(c["lines"])
                out.append({
                    "emoji": emo, "start": c["start"], "end": min(c["end"] + 0.3, c["start"] + 1.6),
                    "x": 0.5, "y": round(y, 3), "size": 0.18,
                })
                last = c["start"]
                break
    return out


# ---------------------------------------------------------------- sounds
def list_sfx() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {k: [] for k in SFX_KEYS}
    if SFX_DIR.exists():
        for f in sorted(SFX_DIR.iterdir()):
            if f.suffix.lower() not in AUDIO_EXT:
                continue
            name = f.stem.lower()
            for kind, keys in SFX_KEYS.items():
                if any(k in name for k in keys):
                    found[kind].append(str(f.relative_to(SFX_DIR.parents[1])))
                    break
    return found


MUSIC_LIBRARY = ROOT / "background-music" / "library.json"
BED_LUFS = -24.0  # target na lakas ng music bago i-mix (mas mahina sa boses)


def _library() -> list[dict]:
    if MUSIC_LIBRARY.exists():
        return read_json(MUSIC_LIBRARY).get("songs", [])
    return []


def hype_moment(flashes: list[dict], ending: dict | None, total: float) -> float:
    """Ang climax ng video: simula ng ending, o ang flash na pinakamalapit sa 70% ng video."""
    if ending:
        return ending["start"]
    if flashes:
        return min(flashes, key=lambda f: abs(f["time"] - 0.7 * total))["time"]
    return 0.7 * total


def _placement(song: dict, hype: float) -> dict:
    """Saan magsisimula ang kanta para tumama ang drop sa climax (hype)."""
    drop, dur = song.get("drop"), song.get("duration") or 0
    if drop is None:
        return {}
    if hype >= drop:
        if song.get("loop", True) and dur:
            return {"start": round((drop - hype) % dur, 3)}  # naka-loop: walang katahimikan sa umpisa
        return {"delay": round(hype - drop, 3)}            # magsisimula ang kanta mamaya
    return {"start": round(drop - hype, 3)}                # laktawan ang simula ng kanta


def choose_music(music: str | None, mood: str | None, hype: float, total: float) -> dict | None:
    """--music <path>  -> eksaktong file.
    --music auto / --mood X[,Y] -> pipili sa background-music/library.json ayon sa mood,
    at itatapat ang 'drop' ng kanta sa climax ng video."""
    lib = _library()
    if music and music != "auto":
        song = next((x for x in lib if x["file"] == music), None)
        if not song:
            return {"file": music, "volume": 0.18}
    else:
        if not lib or (not mood and music != "auto"):
            return None
        moods = [m.strip() for m in (mood or "").split(",") if m.strip()]

        def score(x):
            tags = x.get("mood", [])
            hits = sum((len(moods) - i) * 2 for i, m in enumerate(moods) if m in tags)
            has_drop = x.get("drop") is not None
            silence = _placement(x, hype).get("delay", 0.0)
            return (-hits, not has_drop, silence)
        song = sorted(lib, key=score)[0]
    out = {"file": song["file"], "loop": song.get("loop", True),
           "volume": round(min(10 ** ((BED_LUFS - song.get("lufs", -16)) / 20), 1.0), 3), "duck": 0.35}
    out.update(_placement(song, hype))
    out["name"] = song.get("name", "")
    return out


FLASH_SFX = {"white": ["whoosh", "flash"], "red": ["impact", "whoosh"], "green": ["whoosh", "pop"],
             "bw": ["whoosh"], "yellow": ["whoosh"], "magenta": ["impact"], "blur": ["whoosh"],
             "glitch": ["glitch", "whoosh"]}


def build_sfx(flashes, emojis, ending, sfx_lib) -> list[dict]:
    out, counters = [], {k: 0 for k in sfx_lib}

    def take(kinds):
        for k in kinds:
            if sfx_lib.get(k):
                f = sfx_lib[k][counters[k] % len(sfx_lib[k])]
                counters[k] += 1
                return f
        return None

    for f in flashes:
        s = take(FLASH_SFX.get(f["type"], ["whoosh"]))
        if s:
            out.append({"time": max(f["time"] - 0.05, 0), "file": s, "volume": 0.8})
    for e in emojis:
        s = take(["pop"])
        if s:
            out.append({"time": e["start"], "file": s, "volume": 0.6})
    if ending:
        s = take(["whoosh", "impact"])
        if s:
            out.append({"time": max(ending["start"] - 0.1, 0), "file": s, "volume": 0.9})
    return sorted(out, key=lambda x: x["time"])


# ---------------------------------------------------------------- main
def build_plan(name: str, video: Path, words: list[dict], cfg: dict, ending_text: str | None,
               ending_emoji: str | None, ending_color: str, music: str | None,
               mood: str | None = None) -> dict:
    total = duration(video)
    fps = cfg.get("output_fps", 30)
    caps = build_captions(words, total)
    place_captions(caps, video)
    cuts = scene_cuts(video)
    flashes = build_flashes(cuts, caps, total)
    emojis = build_emojis(caps)

    ending = None
    if ending_text or ending_emoji:
        ending = {
            "start": round(max(total - 2.5, 0), 3),
            "text": f"*{ending_text.upper()}*" if ending_text else "",
            "emoji": ending_emoji or "",
            "color": ending_color,
        }
        caps = [c for c in caps if c["start"] < ending["start"]]
        for c in caps:
            c["end"] = min(c["end"], ending["start"])
        emojis = [e for e in emojis if e["start"] < ending["start"] - 0.3]

    sfx_lib = list_sfx()
    return {
        "name": name,
        "video": f"work/{name}/prepped.mp4",
        "width": cfg["output_resolution"][0],
        "height": cfg["output_resolution"][1],
        "fps": fps,
        "duration": round(total, 3),
        "watermark": cfg.get("watermark", ""),
        "colors": cfg["caption_colors"],
        "captions": caps,
        "emojis": emojis,
        "flashes": flashes,
        "arrows": [],
        "circles": [],
        "ellipses": [],
        "nameTags": [],
        "titleCards": [],
        "zooms": [],
        "ending": ending,
        "sfx": build_sfx(flashes, emojis, ending, sfx_lib),
        "music": choose_music(music, mood, hype_moment(flashes, ending, total), total),
        "sceneCuts": cuts,
    }
