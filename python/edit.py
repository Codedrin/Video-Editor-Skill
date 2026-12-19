#!/usr/bin/env python3
"""dailyidols video editor (Deagzz-style).

Mga halimbawa:
  # buong proseso: raw video -> results/<name>.mp4
  python python/edit.py all raw-videos/clip.mp4 --name clip \
      --ending "KINDEST STREAMER EVER" --ending-emoji "❤️"

  # ilang clip na pagdudugtungin
  python python/edit.py all raw-videos/a.mp4 raw-videos/b.mp4 --name story

  # pagkatapos baguhin nang mano-mano ang renderer/public/work/<name>/edit.json:
  python python/edit.py render --name clip
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from editor import audio, common, emoji, plan, prep, transcribe  # noqa: E402


def step(msg: str) -> None:
    print(f"\n==> {msg}")


def cmd_all(a) -> None:
    cfg = common.load_config()
    wd = common.work_dir(a.name)
    prepped = wd / "prepped.mp4"
    trim = (a.start, a.end) if a.start is not None and a.end is not None else None

    step("1/5 Inihahanda ang video (9:16, color grade)")
    prep.prep([Path(s) for s in a.inputs], prepped, cfg, fit=a.fit, trim=trim, hold_end=a.hold_end)

    step("2/5 Transcription (word timing)")
    words_path = wd / "words.json"
    if a.srt:
        words = transcribe.words_from_srt(Path(a.srt), words_path)
    elif a.words:
        words = common.read_json(Path(a.words))
        common.write_json(words_path, words)
    elif a.no_captions:
        words = []
        common.write_json(words_path, words)
    else:
        words = transcribe.transcribe(prepped, words_path, model=a.model, language=a.language)
    print(f"  {len(words)} na salita")

    step("3/5 Pinaplano ang edit (captions, emoji, flashes, SFX)")
    p = plan.build_plan(a.name, prepped, words, cfg, a.ending, a.ending_emoji, a.ending_color, a.music, a.mood,
                        a.ending_style, a.attempts, a.freeze_end)
    emoji.resolve_emojis(p)
    common.write_json(wd / "edit.json", p)
    print(f"  edit.json: {len(p['captions'])} captions, {len(p['emojis'])} emoji, "
          f"{len(p['flashes'])} flashes, {len(p['sfx'])} SFX")

    if a.plan_only:
        print(f"\nTapos ang plano. I-edit ang {wd / 'edit.json'} tapos patakbuhin ang 'render'.")
        return
    render(a.name)


def render(name: str) -> Path:
    wd = common.work_dir(name)
    p = common.read_json(wd / "edit.json")
    emoji.resolve_emojis(p)
    common.write_json(wd / "edit.json", p)

    step("4/5 Nire-render ang visuals (Node.js / Remotion)")
    silent = wd / "visual.mp4"
    subprocess.run(["node", "render.mjs", str(wd / "edit.json"), str(silent)],
                   cwd=common.RENDERER, check=True)

    step("5/5 Audio mix (boses + music + SFX) at final export")
    mixed = audio.mix_audio(p, wd / "prepped.mp4", wd / "audio.m4a")
    out = audio.mux(silent, mixed, common.RESULTS / f"{name}.mp4")
    print(f"\nTAPOS! -> {out}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="dailyidols video editor")
    sub = ap.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("all", help="raw video -> final video")
    a.add_argument("inputs", nargs="+", help="raw video(s), pagdudugtungin ayon sa pagkakasunod")
    a.add_argument("--name", required=True, help="pangalan ng project/output")
    a.add_argument("--fit", choices=["crop", "blur", "face"], default="crop", help="paano gagawing 9:16 (face = sundan ang mukha)")
    a.add_argument("--start", type=float, help="simula ng trim (segundo)")
    a.add_argument("--end", type=float, help="dulo ng trim (segundo)")
    a.add_argument("--model", default="small", help="whisper model: tiny/base/small/medium/large-v3")
    a.add_argument("--language", default=None, help="hal. en, tl (auto kung wala)")
    a.add_argument("--srt", help="gamitin ang .srt imbes na whisper")
    a.add_argument("--words", help="gamitin ang words.json imbes na whisper")
    a.add_argument("--no-captions", action="store_true")
    a.add_argument("--music", help="path ng music, o 'auto' para pumili sa background-music/library.json")
    a.add_argument("--mood", help="aura | emotional | hype | chaos | funny ... (pipili ng kanta sa library ayon dito)")
    a.add_argument("--ending", help="punchline sa dulo, hal. 'KINDEST STREAMER EVER'")
    a.add_argument("--ending-emoji", help="emoji sa dulo, hal. ❤️ 😂 😭")
    a.add_argument("--ending-color", default=None,
                   help="green/red/yellow/magenta/white/cyan/orange o #hex (default: orange-red sa skull, green sa emoji)")
    a.add_argument("--ending-style", choices=["skull", "emoji"],
                   help="skull = ☠️ + madilim/B&W (default kapag walang --ending-emoji)")
    a.add_argument("--freeze-end", action="store_true", help="i-freeze ang video habang ending")
    a.add_argument("--attempts", help="attempt counter, hal. '8.8,10.1=failed,13.9,15.2=almost,18.9,21.5=perfect'")
    a.add_argument("--hold-end", type=float, default=0.0,
                   help="i-freeze ang huling frame nang N segundo para sa ending (hal. 2)")
    a.add_argument("--plan-only", action="store_true", help="gumawa lang ng edit.json, huwag i-render")

    r = sub.add_parser("render", help="i-render ulit mula sa (na-edit na) edit.json")
    r.add_argument("--name", required=True)

    args = ap.parse_args()
    if args.cmd == "all":
        cmd_all(args)
    else:
        render(args.name)


if __name__ == "__main__":
    main()
