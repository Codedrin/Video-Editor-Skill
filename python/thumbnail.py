"""Thumbnail (1080x1920) mula sa isang frame, sa style ng Deagzz/dailyidols.

Halimbawa:
  python3 python/thumbnail.py frame.png out.jpg --line1 "SPEED MET" --line2 "BTS?!" \
      --text-y 150 --emoji 1f525:60:330:190:12 --emoji 1f631:800:300:230:-12 --circle 215,760,190,200

  --line1/--line2   dalawang linya ng text (puti / dilaw)
  --text-y          Y (px) ng unang linya; --shade top|bottom = saan didilim para mabasa ang text
  --emoji code:x:y:size:rot   Fluent emoji PNG mula sa renderer/public/emoji (code = hex ng emoji)
  --circle cx,cy,rx,ry        pulang bilog (px)
"""
import argparse
import pathlib

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

R = pathlib.Path(__file__).resolve().parents[1]
W, H = 1080, 1920


def font(size, weight="Black", italic=True):
    f = ImageFont.truetype(str(R / f"renderer/public/fonts/Montserrat{'-Italic' if italic else ''}.ttf"), size)
    try:
        f.set_variation_by_name(f"{weight} Italic" if italic else weight)
    except Exception:
        f.set_variation_by_name(weight)
    return f


def text_c(base, cx, y, s, f, fill, stroke=14, glow=None):
    d = ImageDraw.Draw(base)
    w = d.textlength(s, font=f)
    x = cx - w / 2
    if glow:
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((x, y), s, font=f, fill=glow, stroke_width=stroke + 10, stroke_fill=glow)
        base.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
        d = ImageDraw.Draw(base)
    d.text((x + 8, y + 10), s, font=f, fill=(0, 0, 0, 200), stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
    d.text((x, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill="black")


def fit_font(text, size, max_w=1000):
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    while size > 40 and d.textlength(text, font=font(size)) + 28 > max_w:
        size -= 4
    return font(size)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frame")
    ap.add_argument("out")
    ap.add_argument("--line1", required=True)
    ap.add_argument("--line2", default="")
    ap.add_argument("--text-y", type=int, default=150)
    ap.add_argument("--shade", choices=["top", "bottom"], default="top")
    ap.add_argument("--emoji", action="append", default=[])
    ap.add_argument("--circle", default=None)
    ap.add_argument("--watermark", default="@DAILYIDOLS")
    a = ap.parse_args()

    img = Image.open(a.frame).convert("RGB").resize((W, H), Image.LANCZOS)
    img = ImageEnhance.Contrast(img).enhance(1.12)
    img = ImageEnhance.Color(img).enhance(1.3)
    img = ImageEnhance.Sharpness(img).enhance(1.3)
    grad = Image.new("L", (1, H))
    for y in range(H):
        k = max(0, 1 - y / 760) if a.shade == "top" else max(0, (y - (H - 900)) / 900)
        grad.putpixel((0, y), int(170 * min(k, 1)))
    img = Image.composite(Image.new("RGB", (W, H)), img, grad.resize((W, H)))
    base = img.convert("RGBA")

    if a.circle:
        cx, cy, rx, ry = map(int, a.circle.split(","))
        ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ring).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(255, 32, 32, 255), width=16)
        base.alpha_composite(ring.filter(ImageFilter.GaussianBlur(10)))
        base.alpha_composite(ring)

    f1 = fit_font(a.line1, 150)
    text_c(base, W / 2, a.text_y, a.line1, f1, "#FFFFFF", glow=(255, 255, 255, 110))
    if a.line2:
        f2 = fit_font(a.line2, 140)
        text_c(base, W / 2, a.text_y + int(f1.size * 1.13), a.line2, f2, "#FFE600", glow=(255, 230, 0, 160))

    for spec in a.emoji:
        code, x, y, size, rot = spec.split(":")
        e = Image.open(R / f"renderer/public/emoji/{code}.png").convert("RGBA").resize((int(size), int(size)), Image.LANCZOS)
        if float(rot):
            e = e.rotate(float(rot), resample=Image.BICUBIC, expand=True)
        base.alpha_composite(e, (int(x), int(y)))

    if a.watermark:
        text_c(base, W / 2, int(H * 0.93), a.watermark, font(40, "Bold", italic=False), (255, 255, 255, 230), stroke=5)
    base.convert("RGB").save(a.out, quality=95)
    print("ok", a.out)


if __name__ == "__main__":
    main()
