"""Tanggalin ang background ng character art (rembg isnet-anime) at linisin ang puting gilid. Gamit: char_cutout.py SRC.png OUT.png"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
raw = np.array(remove(im, session=new_session("isnet-anime"))).astype(np.float32)
rgb, al = raw[..., :3], raw[..., 3].copy()
mx, mn = rgb.max(2), rgb.min(2)
for _ in range(6):  # puti/abong pixels na dikit sa transparent lang (hindi balat: may kulay ang balat)
    near = np.array(Image.fromarray(((al < 40) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))) > 0
    al[near & (mn > 175) & ((mx - mn) < 12)] = 0
al[al < 110] = 0
a = np.array(Image.fromarray(al.astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)
edge = (a > 0) & (a < 250) & (mn > 170) & ((mx - mn) < 12)
rgb[edge] *= 0.3
Image.fromarray(np.dstack([rgb, a]).clip(0, 255).astype(np.uint8)).save(dst)
print("ok", dst)
