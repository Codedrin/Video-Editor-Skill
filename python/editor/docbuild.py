"""Builder ng documentary/commentary cut mula sa HD na source (hal. 2560x1440): 9:16 crop na sumusunod sa tao,
split screen (itaas/ibaba), at narration na nakapatong sa hininaang audio ng clip. Walang upscale: direktang 1080x1920.

SEG = [(a, b, nar|None, layout, params), ...]
  single: (x0, x1, zoom, yc)          x0->x1 = pan ng gitna ng crop (0-1) sa buong segment
  split:  ((x, yc, zoom) itaas, (x, yc, zoom) ibaba)
"""
import json
import subprocess

A = "aresample=48000,aformat=channel_layouts=stereo"


def _probe(src):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", src], capture_output=True, text=True, check=True).stdout.strip().split(",")
    return int(out[0]), int(out[1])


def build(src, seg, out, segs_json, nar_dir=None, cw=1080, ch=1920, fps=30, clip_vol=0.13, crf=17):
    W0, H0 = _probe(src)

    def crop(x0, x1, z, yc, d, w, h, ow, oh):
        cw_, ch_ = round(w / z / 2) * 2, round(h / z / 2) * 2
        lo, hi = cw_ / 2 / W0, 1 - cw_ / 2 / W0
        x0, x1 = min(max(x0, lo), hi), min(max(x1, lo), hi)
        cx = f"(({x0}+({x1}-{x0})*min(t/{d:.3f},1))*{W0}-{cw_}/2)"
        cy = min(max(yc * H0 - ch_ / 2, 0), H0 - ch_)
        return f"crop={cw_}:{ch_}:'{cx}':{cy:.0f},scale={ow}:{oh}:flags=lanczos,setsar=1"

    import os
    import tempfile
    sw = round(H0 * cw / ch / 2) * 2              # single: 9:16 na lapad sa buong taas
    pw = min(W0, round(H0 * cw / (ch / 2) / 2) * 2)  # split panel: 1080x960
    tmp = tempfile.mkdtemp(prefix="docbuild_")
    parts, t, offs = [], 0.0, []
    # isa-isang segment (mabilis na -ss seek, maliit na memory), tapos pagdugtungin
    for i, (a, b, nar, lay, prm) in enumerate(seg):
        d = b - a
        inputs, fc = ["-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src], []
        base = f"[0:v]setpts=PTS-STARTPTS,fps={fps}"
        if lay == "single":
            x0, x1, z, yc = prm
            fc.append(f"{base},{crop(x0, x1, z, yc, d, sw, H0, cw, ch)},format=yuv420p[v]")
        else:
            (xt, yt, zt), (xb, yb, zb) = prm
            ph = round(pw * (ch / 2) / cw / 2) * 2
            fc.append(f"{base},split[p][q]")
            fc.append(f"[p]{crop(xt, xt, zt, yt, d, pw, ph, cw, ch // 2)}[t]")
            fc.append(f"[q]{crop(xb, xb, zb, yb, d, pw, ph, cw, ch // 2)}[u]")
            fc.append(f"[t][u]vstack,drawbox=x=0:y={ch // 2 - 3}:w={cw}:h=6:color=white@0.9:t=fill,format=yuv420p[v]")
        if nar:
            inputs += ["-i", f"{nar_dir}/{nar}.wav"]
            fc.append(f"[0:a]asetpts=PTS-STARTPTS,{A},volume={clip_vol}[c]")
            fc.append(f"[1:a]{A},adelay=120|120,apad,atrim=0:{d:.3f}[n]")
            fc.append("[c][n]amix=inputs=2:duration=first:normalize=0,apad,atrim=0:%.3f[a]" % d)
        else:
            fc.append(f"[0:a]asetpts=PTS-STARTPTS,{A},apad,atrim=0:{d:.3f}[a]")
        part = os.path.join(tmp, f"p{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-threads", "4", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                        "-t", f"{d:.3f}", "-c:v", "libx264", "-crf", str(crf), "-preset", "fast", "-r", str(fps),
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", part], check=True)
        parts.append(part)
        offs.append({"a": a, "b": b, "mode": "nar" if nar else "n", "nar": nar, "layout": lay, "out": round(t, 3), "dur": round(d, 3)})
        t += d
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    for x in parts + [lst]:
        os.remove(x)
    os.rmdir(tmp)
    json.dump(offs, open(segs_json, "w"), indent=1)
    return round(t, 3)


def narrate(lines, nar_dir, voice="am_puck", speed=1.1):
    """Gumawa ng narration wav para sa bawat linya (kung wala pa o nagbago). Ibinabalik ang haba ng bawat isa."""
    import os
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import tts
    os.makedirs(nar_dir, exist_ok=True)
    meta_p = os.path.join(nar_dir, "lines.json")
    old = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    durs = {}
    for k, text in lines.items():
        wav = os.path.join(nar_dir, f"{k}.wav")
        if old.get(k, {}).get("text") == text and old[k].get("voice") == voice and os.path.exists(wav):
            durs[k] = old[k]["dur"]
        else:
            durs[k] = round(tts.say(text, wav, voice, speed), 3)
        old[k] = {"text": text, "voice": voice, "dur": durs[k]}
    json.dump(old, open(meta_p, "w"), indent=1)
    return durs
