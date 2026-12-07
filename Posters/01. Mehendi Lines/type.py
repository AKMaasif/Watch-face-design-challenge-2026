"""Grade + title + tagline."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
src, outfit, jost, out = sys.argv[1:5]
im = Image.open(src).convert('RGB'); W, H = im.size
a = np.asarray(im).astype(float) / 255
y, x = np.mgrid[0:H, 0:W]
r = np.hypot((x / W - .48) / .72, (y / H - .5) / .78)
v = 1 - .34 * np.clip(r - .5, 0, 1) ** 1.4 / .5 ** 1.4
tint = np.array([1, .93, .86])
m = (1 - v)[..., None]
a = a * (1 - m * (1.25 - .35 * tint))
a += np.random.default_rng(1).normal(0, .007, (H, W, 1))
im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8'))
S = W / 2400; d = ImageDraw.Draw(im)
def font(p, sz, w):
    f = ImageFont.truetype(p, int(sz * S)); f.set_variation_by_axes([w]); return f
def line(t, f, cy, col, track):
    ws = [f.getlength(c) for c in t]; X = (W - sum(ws) - track * S * (len(t) - 1)) / 2
    for c, w in zip(t, ws):
        d.text((X, cy * S), c, font=f, fill=col, anchor='ls'); X += w + track * S
line('Mehendi Lines', font(outfit, 212, 600), 258, '#4A1C0D', -3)
line('Your day, drawn line by line.', font(jost, 72, 400), 368, '#4A1C0D', 1)
im.save(out, dpi=(300, 300))
