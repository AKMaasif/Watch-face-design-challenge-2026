"""Rice-flour pulli kolam mask for the red-oxide floor: a 45-degree lattice woven between dots,
each line bouncing off the border in a loop round an outer dot. World x in [-8, 8], y in [-6, 4]."""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
out = sys.argv[1]
PX = 300; X0, X1, Y0, Y1 = -8, 8, -6, 4
W, H = (X1 - X0) * PX, (Y1 - Y0) * PX
P = lambda x, y: ((x - X0) * PX, (Y1 - y) * PX)
s = .6; BX, BB, BT = 6.6, -4.2, 1.8          # lattice step and border (multiples of s/2, parity matched)
lw = .055; r = .21; dr = .055
im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
def seg(a, b): d.line([P(*a), P(*b)], 255, int(lw * PX))
def dot(x, y, rr=dr): cx, cy = P(x, y); q = rr * PX; d.ellipse([cx - q, cy - q, cx + q, cy + q], 255)
def arc(cx, cy, rr, a0, a1):
    pts = [P(cx + rr * math.cos(math.radians(a)), cy + rr * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 90)]
    d.line(pts, 255, int(lw * PX), joint='curve')
inside = lambda x, y: -BX - 1e-6 <= x <= BX + 1e-6 and BB - 1e-6 <= y <= BT + 1e-6
hits = []
for fam in (1, -1):                           # x + y = c  /  x - y = c
    for k in range(-40, 41):
        c = s * k; pts = []
        for t in np.linspace(-20, 20, 8001):
            x = t; y = (c - x) if fam == 1 else (x - c)
            if inside(x, y): pts.append((x, y))
        if len(pts) < 2: continue
        a, b = pts[0], pts[-1]
        seg(a, b)
        for e in (a, b): hits.append((round(e[0], 3), round(e[1], 3), fam))
# loops: where two lines meet on the border, carry them past the edge into a 270-degree loop round a dot
from collections import defaultdict
gp = defaultdict(list)
for x, y, f in hits: gp[(round(x / .3), round(y / .3))].append((x, y, f))
for (gx, gy), L in gp.items():
    x, y = L[0][:2]
    n = (0, 1) if abs(y - BT) < 1e-3 else (0, -1) if abs(y - BB) < 1e-3 else (1, 0) if abs(x - BX) < 1e-3 else (-1, 0)
    corner = (abs(abs(x) - BX) < 1e-3) and (abs(y - BT) < 1e-3 or abs(y - BB) < 1e-3)
    if corner:
        n = (math.copysign(1, x) / math.sqrt(2), (1 if y > 0 else -1) / math.sqrt(2))
        cx, cy = x + n[0] * r * 1.5, y + n[1] * r * 1.5; d_ = math.degrees(math.atan2(n[1], n[0]))
        arc(cx, cy, r * 1.5, d_ - 150, d_ + 150); dot(cx, cy); continue
    cx, cy = x + n[0] * r * math.sqrt(2), y + n[1] * r * math.sqrt(2)
    for sx in (1, -1):                         # two 45-degree stubs to the tangent points
        tx, ty = (n[0] - sx * n[1]) / math.sqrt(2), (n[1] + sx * n[0]) / math.sqrt(2)
        seg((x, y), (x + tx * r, y + ty * r))
    d_ = math.degrees(math.atan2(n[1], n[0])); arc(cx, cy, r, d_ - 135, d_ + 135); dot(cx, cy)
# pulli: dots at every lattice cell centre
for i in range(-40, 41):
    for j in range(-40, 41):
        x = s * (i + j + 1) / 2; y = s * (i - j) / 2
        if -BX < x < BX and BB < y < BT: dot(x, y)
# hand-drawn flour: soft ragged edges and a little dust
a = np.asarray(im.filter(ImageFilter.GaussianBlur(2))).astype(float) / 255
rng = np.random.default_rng(3); g = rng.random((H, W))
a = np.clip(a * (.75 + .5 * g) - .08, 0, 1)
dust = (np.asarray(im.filter(ImageFilter.GaussianBlur(18))).astype(float) / 255) * (g > .985) * .6
a = np.clip(a + dust, 0, 1)
Image.fromarray((a * 255).astype('uint8')).save(out + '/kolam.png'); print('kolam', W, H)
