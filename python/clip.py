#!/usr/bin/env python3
"""Auto-clipper (gaya ng Opus Clip): mahabang video -> mga clip na may potensyal mag-viral.

Mga halimbawa:
  # hanapin ang top 5 clips (raw cut lang) -> results/clips/<name>/
  python python/clip.py raw-videos/stream.mp4 --name stream

  # hanapin at awtomatikong i-edit sa Deagzz style ang bawat clip
  python python/clip.py raw-videos/stream.mp4 --name stream --top 3 --edit

  # 30-60 segundo lang na clips, Tagalog
  python python/clip.py raw-videos/vlog.mp4 --name vlog --min 30 --max 60 --language tl
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from editor import common, transcribe, viral  # noqa: E402


def fmt(t: float) -> str:
    return f"{int(t // 60)}:{t % 60:04.1f}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Auto-clipper para sa viral clips")
    ap.add_argument("input", help="mahabang video (stream, vlog, podcast)")
    ap.add_argument("--name", required=True)
    ap.add_argument("--top", type=int, default=5, help="ilang clip ang kukunin")
    ap.add_argument("--min", type=float, default=15, help="pinakamaikling haba (segundo)")
    ap.add_argument("--max", type=float, default=60, help="pinakamahabang haba (segundo)")
    ap.add_argument("--model", default="small")
    ap.add_argument("--language", default=None)
    ap.add_argument("--edit", action="store_true", help="i-edit din sa Deagzz style ang bawat clip")
    ap.add_argument("--fit", choices=["crop", "blur", "face"], default="face", help="para sa --edit (face = sundan ang mukha)")
    a = ap.parse_args()

    src = Path(a.input)
    out_dir = common.RESULTS / "clips" / a.name
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("clip_*"):  # alisin ang mga clip mula sa naunang takbo
        old.unlink()
    wd = common.work_dir(f"_clip_{a.name}")

    print("\n==> 1/3 Transcription ng buong video")
    words_path = wd / "words.json"
    if words_path.exists():
        words = common.read_json(words_path)
        print("  ginamit ang naunang transcript")
    else:
        words = transcribe.transcribe(src, words_path, model=a.model, language=a.language)
    print(f"  {len(words)} na salita, {common.duration(src):.0f}s na video")

    print("\n==> 2/3 Hinahanap ang mga viral na bahagi")
    clips = viral.find_viral(src, words, a.top, a.min, a.max)
    if not clips:
        print("  Walang nakitang clip. Subukang babaan ang --min.")
        return

    print("\n==> 3/3 Pinuputol ang mga clip")
    report = [f"# Viral clips: {src.name}\n", "| # | Score | Oras | Haba | Bakit |", "|---|---|---|---|---|"]
    meta = []
    for i, c in enumerate(clips, 1):
        base = f"clip_{i:02d}_score{int(c.score)}"
        dst = out_dir / f"{base}.mp4"
        common.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{c.start}", "-to", f"{c.end}",
                    "-i", src, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", dst])
        # transcript ng clip (naka-shift sa 0) para hindi na ulitin ang whisper sa --edit
        clip_words = [
            {**w, "start": round(w["start"] - c.start, 3), "end": round(w["end"] - c.start, 3)}
            for w in words if c.start <= w["start"] and w["end"] <= c.end
        ]
        wpath = out_dir / f"{base}.words.json"
        common.write_json(wpath, clip_words)
        report.append(f"| {i} | **{c.score}** | {fmt(c.start)} – {fmt(c.end)} | {c.end - c.start:.0f}s | {'; '.join(c.reasons)} |")
        meta.append({"file": dst.name, "start": c.start, "end": c.end, "score": c.score,
                     "parts": c.parts, "reasons": c.reasons, "text": c.text})
        print(f"  #{i} score {c.score:5.1f}  {fmt(c.start)}-{fmt(c.end)}  {c.text[:70]}...")

        if a.edit:
            name = f"{a.name}_clip{i:02d}"
            subprocess.run([sys.executable, str(Path(__file__).parent / "edit.py"), "all", str(dst),
                            "--name", name, "--words", str(wpath), "--fit", a.fit], check=True)

    report.append("\n## Transcript ng bawat clip\n")
    for i, m in enumerate(meta, 1):
        report.append(f"**#{i}** ({m['score']}): {m['text']}\n")
    report.append("\n## Detalye ng score\n")
    report.append("| # | hook | energy | emotion | payoff | pace | motion | length |")
    report.append("|---|---|---|---|---|---|---|---|")
    for i, m in enumerate(meta, 1):
        p = m["parts"]
        report.append(f"| {i} | " + " | ".join(f"{p[k]:.2f}" for k in viral.WEIGHTS) + " |")
    (out_dir / "REPORT.md").write_text("\n".join(report), encoding="utf-8")
    common.write_json(out_dir / "clips.json", meta)
    print(f"\nTAPOS! -> {out_dir}  (tingnan ang REPORT.md)")
    if a.edit:
        print(f"Mga na-edit na clip: {common.RESULTS}/{a.name}_clipNN.mp4")


if __name__ == "__main__":
    main()
