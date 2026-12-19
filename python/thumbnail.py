# Thumbnail template (ginamit para sa I_Met_BTS). Usage: python3 python/thumbnail.py <frame.png> <out.jpg>
# Palitan ang text, emoji at posisyon ng bilog para sa ibang video.
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

import pathlib
R = str(pathlib.Path(__file__).resolve().parents[1])
src, out = sys.argv[1], sys.argv[2]
W, H = 1080, 1920

img = Image.open(src).convert("RGB").resize((W, H), Image.LANCZOS)
img = ImageEnhance.Contrast(img).enhance(1.12)
img = ImageEnhance.Color(img).enhance(1.3)
img = ImageEnhance.Sharpness(img).enhance(1.3)

# darken top for text legibility
grad = Image.new("L", (1, H))
for y in range(H):
    grad.putpixel((0, y), int(170 * max(0, 1 - y / 760)))
shade = Image.new("RGB", (W, H), (0, 0, 0))
img = Image.composite(shade, img, grad.resize((W, H)))


def font(size, weight="Black", italic=True):
    f = ImageFont.truetype(f"{R}/renderer/public/fonts/Montserrat{'-Italic' if italic else ''}.ttf", size)
    try:
        f.set_variation_by_name(weight if not italic else f"{weight} Italic")
    except Exception:
        f.set_variation_by_name(weight)
    return f


def text_c(d, cx, y, s, f, fill, stroke=14, glow=None):
    w = d.textlength(s, font=f)
    x = cx - w / 2
    if glow:
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(g).text((x, y), s, font=f, fill=glow, stroke_width=stroke + 10, stroke_fill=glow)
        g = g.filter(ImageFilter.GaussianBlur(18))
        base.alpha_composite(g)
    d.text((x + 8, y + 10), s, font=f, fill=(0, 0, 0, 200), stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
    d.text((x, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill="black")
    return w


base = img.convert("RGBA")
d = ImageDraw.Draw(base)

f1 = font(150)
f2 = font(132)
text_c(d, W / 2, 150, "SPEED MET", f1, "#FFFFFF", glow=(255, 255, 255, 110))
d = ImageDraw.Draw(base)
text_c(d, W / 2, 320, "BTS?!", f2, "#FFE600", glow=(255, 230, 0, 160))
d = ImageDraw.Draw(base)

# emoji
def emoji(name, x, y, size, rot=0):
    e = Image.open(f"{R}/renderer/public/emoji/{name}.png").convert("RGBA").resize((size, size), Image.LANCZOS)
    if rot:
        e = e.rotate(rot, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(e, (int(x), int(y)))

emoji("1f631", 800, 300, 230, -12)   # 😱
emoji("1f525", 60, 330, 190, 12)     # 🔥

# red circle around the faces (sunglasses guy + Speed) and BTS tag
cx, cy, rx, ry = 215, 760, 190, 200
ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
rd = ImageDraw.Draw(ring)
rd.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(255, 32, 32, 255), width=16)
glow = ring.filter(ImageFilter.GaussianBlur(10))
base.alpha_composite(glow)
base.alpha_composite(ring)

# watermark
d = ImageDraw.Draw(base)
fw = font(40, "Bold", italic=False)
text_c(d, W / 2, int(H * 0.93), "@DAILYIDOLS", fw, (255, 255, 255, 230), stroke=5)

base.convert("RGB").save(out, quality=95)
print("ok", out)
