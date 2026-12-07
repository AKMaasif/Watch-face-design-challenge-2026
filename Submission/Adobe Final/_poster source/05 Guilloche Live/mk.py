# soft rainy garden seen through the atelier window
import sys, numpy as np
from PIL import Image, ImageFilter
D = sys.argv[1]; rng = np.random.default_rng(11); W, H = 2400, 2000
v = np.linspace(1, 0, H)[:, None]
st = [(0, (.16, .22, .22)), (.25, (.34, .42, .42)), (.5, (.60, .67, .68)), (.75, (.80, .85, .87)), (1, (.88, .91, .94))]
a = np.stack([np.interp(v, [s[0] for s in st], [s[1][c] for s in st]) for c in range(3)], -1).repeat(W, 1)
def nz(k0): return sum(np.asarray(Image.fromarray(rng.random((k0 * 2 ** o + 2, k0 * 2 ** o + 2)).astype('f4')).resize((W, H), Image.BICUBIC)) / 2 ** o for o in range(6)) / 2
x = np.linspace(0, 1, W)[None, :]
for k, (top, fade) in enumerate(((.62, .30), (.50, .55), (.36, .85))):        # receding misty tree lines
    n = nz(6 + 3 * k); t = np.clip((top + .5 * (n - .5) + .12 * np.abs(x - .5) * 2 - v) * 9, 0, 1) * fade; n2 = nz(14)
    col = np.array([.13, .25, .21]) * (.55 + .9 * n2[..., None]); a = a * (1 - t[..., None]) + col * t[..., None]
im = np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(16))).astype(float) / 255
yy, xx = np.mgrid[0:H, 0:W]
for _ in range(26):
    cx, cy, r = rng.uniform(0, W), rng.uniform(.40, .86) * H, rng.uniform(16, 38); d = np.hypot(xx - cx, yy - cy); im += (np.clip((r - d) / 3, 0, 1) * (.10 + .12 * rng.random()))[..., None] * np.array([1, .80, .52])
Image.fromarray((np.clip(im, 0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)).save(D + '/garden.png')
# title outlines, overlaps merged
import json
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon
from shapely.ops import unary_union
F = sys.argv[2]
def outline(txt, font, width, track=0):
    f = TTFont(F + '/' + font); gs = f.getGlyphSet(); cm = f.getBestCmap(); X = 0; out = []
    for ch in txt:
        g = cm[ord(ch)]; pen = DecomposingRecordingPen(gs); gs[g].draw(pen); cs = []; cur = []
        for op, p in pen.value:
            if op == 'moveTo': cur = [p[0]]
            elif op == 'lineTo': cur.append(p[0])
            elif op == 'qCurveTo':
                q = list(p); P0 = cur[-1]
                for i in range(len(q) - 1):
                    c = q[i]; e = q[i + 1] if i == len(q) - 2 else ((q[i][0] + q[i + 1][0]) / 2, (q[i][1] + q[i + 1][1]) / 2)
                    cur += [tuple((1 - t) ** 2 * P0[k] + 2 * t * (1 - t) * c[k] + t * t * e[k] for k in (0, 1)) for t in np.linspace(0, 1, 13)[1:]]; P0 = e
            elif op == 'curveTo': P0 = cur[-1]; cur += [tuple((1 - t) ** 3 * P0[k] + 3 * t * (1 - t) ** 2 * p[0][k] + 3 * t * t * (1 - t) * p[1][k] + t ** 3 * p[2][k] for k in (0, 1)) for t in np.linspace(0, 1, 17)[1:]]
            elif op in ('closePath', 'endPath'): cs.append(cur)
        area = lambda c: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(c, c[1:] + c[:1]))
        cs = [c for c in cs if len(c) > 2]; sg = np.sign(max((area(c) for c in cs), key=abs)) if cs else 1
        s = unary_union([Polygon(c).buffer(0) for c in cs if area(c) * sg > 0]); h = [Polygon(c).buffer(0) for c in cs if area(c) * sg < 0]
        if h: s = s.difference(unary_union(h))
        for p in (getattr(s, 'geoms', [s]) if cs else []):
            for r in [p.exterior, *p.interiors]: out.append([(x + X, y) for x, y in list(r.simplify(.25).coords)[:-1]])
        X += f['hmtx'][g][0] + track * f['head'].unitsPerEm
    xs = [x for p in out for x, _ in p]; k = width / (max(xs) - min(xs)); m = (max(xs) + min(xs)) / 2
    return [[((x - m) * k, y * k) for x, y in p] for p in out]
json.dump(dict(title=outline('Guilloch\u00e9 Live', 'CormorantGaramond-SemiBoldItalic.ttf', 10.2), tag=outline('Engraved by your heartbeat.', 'Jost-Medium.ttf', 6.6, .04)), open(D + '/text.json', 'w'))
