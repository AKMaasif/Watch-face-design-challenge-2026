"""Blackboard texture: 18 x 18 units, x -9..9, z -1..17, rows of chalk tallies."""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
N = 4608; K = N / 18; rng = np.random.default_rng(4)
def noise(n):
    a = Image.fromarray((rng.random((n, n)) * 255).astype('uint8')).resize((N, N), Image.BICUBIC)
    a = np.asarray(a).astype('f4') / 255; return (a - a.mean()) / a.std()
fine = noise(N // 2); mid = noise(N // 6); big = noise(14); mott = noise(60)
def chalk(strokes, w):
    m = Image.new('L', (N, N)); d = ImageDraw.Draw(m)
    for p, f in strokes:
        (x0, z0), (x1, z1) = p; n = 160; jx = rng.normal(0, .010, 4)
        for i in range(n + 1):
            t = i / n
            if t > f: break
            x = x0 + (x1 - x0) * t + jx[0] * np.sin(3 * t) + jx[1] * np.sin(7 * t) + .01 * rng.normal(); z = z0 + (z1 - z0) * t + .01 * rng.normal()
            r = w / 2 * (1 + .1 * np.sin(9 * t + jx[2] * 99)) * K; X = (x + 9) * K; Y = (17 - z) * K
            d.ellipse((X - r, Y - r, X + r, Y + r), fill=255)
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(5))).astype('f4') / 255
    g = 1 / (1 + np.exp(-(fine * .55 + mid * .55 + 1.15) * 3))
    soft = np.asarray(m.filter(ImageFilter.GaussianBlur(34))).astype('f4') / 255
    return np.clip(np.clip((a - .5 + .16 * mid) * 6 + .5, 0, 1) * (.18 + .82 * g) + soft * .09, 0, 1)
white, pink, faint = [], [], []; tip = None
rows = [9.55, 7.35, 5.15, 2.95]; H = 1.5
for ri, z in enumerate(rows):
    for c in range(9):
        cx = -8.6 + c * 2.15 + .06 * rng.normal(); k = ri * 9 + c
        for m in range(5):
            if m < 4: x = cx - .6 + m * .4 + .025 * rng.normal(); p = ((x, z + H / 2 + .05 * rng.normal()), (x + .04 * rng.normal(), z - H / 2 + .05 * rng.normal()))
            else: p = ((cx - .88, z - .42), (cx + .88, z + .42))
            T = 2 * 9 + 6
            if k < T: white.append((p, 1))
            elif k == T and m < 4:
                pink.append((p, 1 if m < 3 else .62))
                if m == 3: tip = (p[0][0], p[0][1] + (p[1][1] - p[0][1]) * .62)
            elif k > T: faint.append((p, 1))
print('TIP %.3f %.3f' % tip)
b = np.array([24, 43, 35], 'f4') / 255
img = b * (1 + .16 * big[..., None] + .07 * mott[..., None] + .05 * fine[..., None])
sm = Image.new('L', (N, N)); d = ImageDraw.Draw(sm)
for _ in range(46):
    x, y = rng.uniform(0, N, 2); L = rng.uniform(500, 1500); a = rng.normal(0, .35); w = int(rng.uniform(130, 260))
    d.line([(x + L * t * np.cos(a), y + L * t * np.sin(a) + 60 * np.sin(4 * t)) for t in np.linspace(0, 1, 20)], fill=int(rng.uniform(40, 130)), width=w, joint='curve')
sm = np.asarray(sm.filter(ImageFilter.GaussianBlur(26))).astype('f4') / 255
img += (sm * .13 * (1 + .25 * mid + .2 * mott))[..., None]
for st, col, w, k in ((faint, (246, 243, 232), .05, .16), (white, (246, 243, 232), .155, .86), (pink, (255, 112, 176), .175, 1)):
    a = (chalk(st, w) * k)[..., None]; img = img * (1 - a) + np.array(col, 'f4') / 255 * a
Image.fromarray((np.clip(img, 0, 1) * 255).astype('uint8')).save(sys.argv[1])
