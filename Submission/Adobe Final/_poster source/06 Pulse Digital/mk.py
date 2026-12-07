# city skyline at blue hour seen through the penthouse window, plus title outlines
import sys, numpy as np
from PIL import Image, ImageFilter
D = sys.argv[1]; rng = np.random.default_rng(23); W, H = 2600, 2200
v = np.linspace(1, 0, H)[:, None]                          # 0 bottom .. 1 top
st = [(0, (.10, .13, .22)), (.42, (.42, .36, .42)), (.50, (.70, .50, .45)), (.56, (.34, .42, .62)), (.72, (.13, .22, .44)), (1, (.03, .06, .16))]
im = np.stack([np.interp(v, [q[0] for q in st], [q[1][c] for q in st]) for c in range(3)], -1).repeat(W, 1)
yy, xx = np.mgrid[0:H, 0:W]
for layer, (top, tone, wl) in enumerate(((.53, .16, .35), (.50, .10, .6), (.46, .055, 1.0))):
    x = 0
    while x < W:
        w = int(rng.uniform(40, 150) * (1 + layer * .5)); h = rng.uniform(.06, .17) * (1 + .4 * (rng.random() < .12)) + (.04 if layer == 0 else 0)
        t = int((1 - (top - .22 + h)) * H)
        col = np.array([.05, .08, .16]) * (1 + tone * 4) + np.array([.04, .05, .09]) * (2 - layer)
        im[t:, x:x + w] = col
        if rng.random() < .25 and layer: im[t - 30:t, x + w // 2 - 2:x + w // 2 + 2] = col
        ws = 9 + 3 * layer
        for y0 in range(t + 12, H, ws + 6):
            for x0 in range(x + 6, x + w - ws, ws + 5):
                if rng.random() < .30 * wl: im[y0:y0 + ws, x0:x0 + ws - 3] = np.array([1, .78, .48]) * rng.uniform(.5, 1.05) if rng.random() < .85 else np.array([.75, .88, 1]) * .8
        x += w + int(rng.uniform(0, 25))
for _ in range(18):                                       # tower beacons
    cx, cy = rng.uniform(0, W), rng.uniform(.33, .52) * H; d = np.hypot(xx - cx, yy - cy); im += (np.clip((6 - d) / 3, 0, 1) * .6)[..., None] * np.array([1, .3, .25])
Image.fromarray((np.clip(im, 0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(5)).save(D + '/city.png')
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
json.dump(dict(title=outline('Pulse Digital', 'CormorantGaramond-SemiBoldItalic.ttf', 3.4), tag=outline('GUILLOCH\u00c9 LIVE COLLECTION', 'Jost-Medium.ttf', 3.0, .16)), open(D + '/text.json', 'w'))
