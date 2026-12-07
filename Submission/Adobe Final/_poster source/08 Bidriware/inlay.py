"""Bidri inlay masks (white = silver wire / sheet, black = gunmetal): a vessel band sheet that wraps round a lathe,
and a square tray design. All original: vine scrolls, lozenges, dots and an eight-petal rosette."""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
out = sys.argv[1]; SS = 2
def canvas(w, h): return Image.new('L', (w * SS, h * SS), 0)
def fin(im, name, blur=.6):
    w, h = im.size; im = im.filter(ImageFilter.GaussianBlur(blur * SS)).resize((w // SS, h // SS), Image.LANCZOS); im.save(f'{out}/{name}.png')
def leaf(d, cx, cy, ang, L, Wd):
    pts = []
    for t in np.linspace(0, math.pi, 24):
        pts.append((t / math.pi * L, math.sin(t) * Wd / 2))
    pts += [(L - p[0], -p[1]) for p in pts[::-1]][1:-1]
    c, s = math.cos(ang), math.sin(ang)
    d.polygon([((cx + x * c - y * s) * SS, (cy + x * s + y * c) * SS) for x, y in pts], fill=255)
def vine(d, y0, amp, per, W, lw, leafL, tiles=1):
    pts = [(x * SS, (y0 + amp * math.sin(2 * math.pi * x / per)) * SS) for x in range(0, W + 1, 3)]
    d.line(pts, fill=255, width=int(lw * SS), joint='curve')
    k = 0
    for x in np.arange(per / 8, W, per / 4):
        y = y0 + amp * math.sin(2 * math.pi * x / per); sl = amp * 2 * math.pi / per * math.cos(2 * math.pi * x / per); a = math.atan(sl)
        side = 1 if k % 2 == 0 else -1; k += 1
        leaf(d, x, y, a + side * .95, leafL, leafL * .42)
    for x in np.arange(per / 2, W, per):
        y = y0 + amp * math.sin(2 * math.pi * x / per)
        for r in (7, 11):
            d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], outline=255, width=int(2 * SS))
def lozenges(d, y0, h, W, n, lw):
    w = W / n
    for i in range(n):
        cx = (i + .5) * w
        d.polygon([(cx * SS, (y0 - h / 2) * SS), ((cx + w * .42) * SS, y0 * SS), (cx * SS, (y0 + h / 2) * SS), ((cx - w * .42) * SS, y0 * SS)], outline=255, width=int(lw * SS))
        r = 5; d.ellipse([(cx - r) * SS, (y0 - r) * SS, (cx + r) * SS, (y0 + r) * SS], fill=255)
        d.ellipse([(cx + w / 2 - 3) * SS, (y0 - 3) * SS, (cx + w / 2 + 3) * SS, (y0 + 3) * SS], fill=255)
def dots(d, y0, W, n, r):
    for i in range(n):
        x = (i + .5) * W / n; d.ellipse([(x - r) * SS, (y0 - r) * SS, (x + r) * SS, (y0 + r) * SS], fill=255)
# ---- vessel sheet 2048 x 2048, v = height / H (image bottom = foot)
W = H = 2048; im = canvas(W, H); d = ImageDraw.Draw(im)
def band(yc, hh): d.line([(0, (H - yc) * SS), (W * SS, (H - yc) * SS)], fill=255, width=5 * SS); d.line([(0, (H - yc - hh) * SS), (W * SS, (H - yc - hh) * SS)], fill=255, width=5 * SS)
band(150, 130); lozenges(d, H - 215, 100, W, 8, 5)
band(520, 700); vine(d, H - 870, 150, 1024, W, 7, 150)
dots(d, H - 1290, W, 64, 6); d.line([(0, (H - 1325) * SS), (W * SS, (H - 1325) * SS)], fill=255, width=4 * SS)
d.line([(0, (H - 1420) * SS), (W * SS, (H - 1420) * SS)], fill=255, width=4 * SS); lozenges(d, H - 1520, 70, W, 16, 4)
d.line([(0, (H - 1620) * SS), (W * SS, (H - 1620) * SS)], fill=255, width=4 * SS); d.line([(0, (H - 1700) * SS), (W * SS, (H - 1700) * SS)], fill=255, width=4 * SS)
vine(d, H - 1830, 55, 512, W, 5, 70); dots(d, H - 1950, W, 32, 5)
fin(im, 'vessel')
# ---- tray 2048 x 2048: border bands, corner fans, eight-petal rosette inside a vine ring
W = H = 2048; im = canvas(W, H); d = ImageDraw.Draw(im); c = W / 2
for inset, w_ in ((70, 8), (150, 5), (330, 5), (410, 8)): d.rounded_rectangle([inset * SS, inset * SS, (W - inset) * SS, (H - inset) * SS], radius=60 * SS, outline=255, width=w_ * SS)
n = 18
for i in range(n):
    for side in range(4):
        t = (i + .5) / n * (W - 520) + 260; x, y = [(t, 240), (W - 240, t), (W - t, H - 240), (240, W - t)][side]
        pts = [(x, y - 46), (x + 30, y), (x, y + 46), (x - 30, y)] if side % 2 == 0 else [(x - 46, y), (x, y + 30), (x + 46, y), (x, y - 30)]
        d.polygon([(px * SS, py * SS) for px, py in pts], outline=255, width=5 * SS)
rr = 560
d.ellipse([(c - rr) * SS, (c - rr) * SS, (c + rr) * SS, (c + rr) * SS], outline=255, width=6 * SS); d.ellipse([(c - rr + 90) * SS, (c - rr + 90) * SS, (c + rr - 90) * SS, (c + rr - 90) * SS], outline=255, width=6 * SS)
for k in range(24):
    a = 2 * math.pi * k / 24; cx = c + (rr - 45) * math.cos(a); cy = c + (rr - 45) * math.sin(a); leaf(d, cx, cy, a + math.pi / 2 + .5 * (1 if k % 2 else -1), 110, 46)
for k in range(8):
    a = 2 * math.pi * k / 8; leaf(d, c + 40 * math.cos(a), c + 40 * math.sin(a), a, 330, 150); leaf(d, c + 40 * math.cos(a + math.pi / 8), c + 40 * math.sin(a + math.pi / 8), a + math.pi / 8, 190, 70)
d.ellipse([(c - 55) * SS, (c - 55) * SS, (c + 55) * SS, (c + 55) * SS], fill=0); d.ellipse([(c - 40) * SS, (c - 40) * SS, (c + 40) * SS, (c + 40) * SS], outline=255, width=6 * SS)
for k in range(4):
    a = math.pi / 4 + k * math.pi / 2; x = c + 840 * math.cos(a); y = c + 840 * math.sin(a)
    for q in range(8): leaf(d, x, y, q * math.pi / 4, 120, 50)
fin(im, 'tray')
print('inlay done')
