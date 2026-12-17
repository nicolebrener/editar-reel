"""Remove white / fake-checkerboard backgrounds. usage: clean.py in out flood | clean.py in out dark lo hi"""
import sys
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
src, dst, mode = sys.argv[1], sys.argv[2], sys.argv[3]
im = Image.open(src).convert('RGBA')
a = np.asarray(im).astype(int)
rgb = a[..., :3]
sat = rgb.max(-1) - rgb.min(-1)
v = rgb.mean(-1)
if mode == 'flood':
    c = (sat < 12) & (v > 226)
    m = np.zeros_like(c)
    m[0, :] = c[0, :]; m[-1, :] = c[-1, :]; m[:, 0] = c[:, 0]; m[:, -1] = c[:, -1]
    while True:
        d = m.copy()
        d[1:] |= m[:-1]; d[:-1] |= m[1:]; d[:, 1:] |= m[:, :-1]; d[:, :-1] |= m[:, 1:]
        d &= c
        if (d == m).all():
            break
        m = d
else:
    lo, hi = float(sys.argv[4]), float(sys.argv[5])
    m = (sat < 12) & (v >= lo) & (v <= hi)
alpha = Image.fromarray(np.where(m, 0, 255).astype(np.uint8), 'L')
alpha = alpha.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.8))
out = Image.fromarray(a.astype(np.uint8), 'RGBA')
out.putalpha(alpha)
bb = alpha.point(lambda p: 255 if p > 40 else 0).getbbox()
out = out.crop(bb)
out.save(dst)
print(dst, out.size)
