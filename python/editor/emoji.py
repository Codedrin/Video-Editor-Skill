"""Kinukuha ang 3D emoji PNG (Microsoft Fluent Emoji, MIT license) para sa renderer."""
from __future__ import annotations

import urllib.parse
import urllib.request
from pathlib import Path

from .common import RENDERER

EMOJI_DIR = RENDERER / "public" / "emoji"

# emoji -> pangalan ng folder sa github.com/microsoft/fluentui-emoji/assets
FLUENT = {
    "⚔️": "Crossed swords", "🍜": "Steaming bowl", "💜": "Purple heart", "🎁": "Wrapped gift", "🍗": "Poultry leg", "🔍": "Magnifying glass tilted left", "🚨": "Police car light", "🤥": "Lying face", "🎤": "Microphone", "🏆": "Trophy", "💙": "Blue heart", "🐐": "Goat", "🤓": "Nerd face", "🧵": "Thread", "🥟": "Dumpling", "🎆": "Fireworks", "👴": "Old man", "🎇": "Sparkler", "🫣": "Face with peeking eye", "🙏": "Folded hands", "💔": "Broken heart", "🚿": "Shower", "🧼": "Soap", "👉": "Backhand index pointing right", "🤷": "Person shrugging", "👋": "Waving hand", "🤦": "Person facepalming", "🐴": "Horse face", "🕺": "Man dancing", "🤠": "Cowboy hat face", "🧐": "Face with monocle", "🗡️": "Dagger", "😬": "Grimacing face",
    "🏯": "Japanese castle", "🙇": "Person bowing",
    "🚲": "Bicycle", "😠": "Angry face", "🫶": "Heart hands", "🩷": "Pink heart",
    "😂": "Face with tears of joy", "🤣": "Rolling on the floor laughing", "❤️": "Red heart",
    "😭": "Loudly crying face", "🔥": "Fire", "💀": "Skull", "😱": "Face screaming in fear",
    "💰": "Money bag", "🤯": "Exploding head", "🤔": "Thinking face", "👀": "Eyes",
    "🥶": "Cold face", "🐐": "Goat", "❌": "Cross mark", "✅": "Check mark button",
    "😳": "Flushed face", "😮": "Face with open mouth", "😍": "Smiling face with heart-eyes",
    "🥹": "Face holding back tears", "😤": "Face with steam from nose", "💯": "Hundred points",
    "🎉": "Party popper", "⚡": "High voltage", "🏆": "Trophy", "🙏": "Folded hands",
    "😎": "Smiling face with sunglasses", "🤡": "Clown face", "😡": "Enraged face",
    "🥺": "Pleading face", "😅": "Grinning face with sweat", "💔": "Broken heart",
    "🤝": "Handshake", "👑": "Crown", "🚀": "Rocket", "⚠️": "Warning", "❓": "Red question mark",
    "‼️": "Double exclamation mark", "💪": "Flexed biceps", "👏": "Clapping hands",
    "🫡": "Saluting face", "🤩": "Star-struck", "😈": "Smiling face with horns", "🤑": "Money-mouth face",
}

BASE = "https://raw.githubusercontent.com/microsoft/fluentui-emoji/main/assets/"


def emoji_key(e: str) -> str:
    return "-".join(f"{ord(c):x}" for c in e if ord(c) != 0xFE0F)


def ensure_emoji(e: str) -> str | None:
    """I-download kung wala pa. Ibinabalik ang path sa loob ng renderer/public."""
    EMOJI_DIR.mkdir(parents=True, exist_ok=True)
    dst = EMOJI_DIR / f"{emoji_key(e)}.png"
    if dst.exists():
        return f"emoji/{dst.name}"
    name = FLUENT.get(e)
    if not name:
        print(f"  ! walang 3D na bersyon ang emoji {e}; idagdag sa FLUENT sa emoji.py")
        return None
    folder = urllib.parse.quote(name)
    files = {name.lower().replace(" ", "_").replace("-", "_"), name.lower().replace(" ", "_")}
    paths = [p for f in files for p in (f"{folder}/3D/{f}_3d.png", f"{folder}/Default/3D/{f}_3d_default.png")]
    for path in paths:
        try:
            with urllib.request.urlopen(BASE + path, timeout=30) as r:
                dst.write_bytes(r.read())
            return f"emoji/{dst.name}"
        except Exception:
            continue
    print(f"  ! hindi ma-download ang emoji {e} ({name})")
    return None


def resolve_emojis(plan: dict) -> None:
    """Idagdag ang 'src' (PNG path) sa bawat emoji sa plan, kasama ang ❌/✅ sa captions."""
    items = list(plan.get("emojis", []))
    if plan.get("ending") and plan["ending"].get("emoji"):
        items.append(plan["ending"])
    for it in items:
        it["src"] = ensure_emoji(it["emoji"])
    for c in plan.get("captions", []):
        if c.get("emoji"):
            c["emojiSrc"] = ensure_emoji(c["emoji"])
        for line in c["lines"]:
            for w in line:
                if w.get("emoji"):
                    w["src"] = ensure_emoji(w["emoji"])
