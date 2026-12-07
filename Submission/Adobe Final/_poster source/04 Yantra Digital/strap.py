# Smooth taupe silicone strap: shallow flutes at the case, two keepers, oval holes, steel pin buckle.
import bisect
SIL = bump(mat('Silicone', '#574039', .52, 0, Specular_IOR_Level=.42, Sheen_Weight=.12, Sheen_Roughness=.5), 90, .05, .003, 3)
HOLE = mat('Hole', '#150b07', .8)
path = bez((.45, 2.12), (.42, 3.15), (.95, 4.15), (2.2, 4.15), 90)[:-1] + bez((2.2, 4.15), (4.1, 4.12), (4.75, 1.9), (4.75, 0), 90)[:-1]
path = path + [(4.75, 0)] + [(y, -z) for y, z in path[::-1]]
D = [0]
for a, b in zip(path, path[1:]): D.append(D[-1] + math.dist(a, b))
LN = D[-1]; MID = LN / 2
def fr(s):
    i = min(max(bisect.bisect_right(D, s) - 1, 0), len(path) - 2); f = (s - D[i]) / max(1e-6, D[i + 1] - D[i]); a, b = path[i], path[i + 1]
    p = Vector((0, a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); q = Vector((0, b[0] - a[0], b[1] - a[1])).normalized(); nr = Vector((0, -q.z, q.y))
    if nr.y * (p.y - 2.4) + nr.z * p.z < 0: nr = -nr
    return p, q, nr
st = lambda x: 0 if x < 0 else 1 if x > 1 else x * x * (3 - 2 * x)
HW = lambda s: 1.36 - .34 * st((1 - abs(2 * s / LN - 1)) / .75)
BK = MID + .35                                     # buckle position on the back run; overlap runs up from it
OV = lambda s: st((s - (BK - 2.9)) / .12) * st((BK - s) / .12)
TH = lambda s: .30 + .10 * math.exp(-(min(s, LN - s) / .9) ** 2) + .15 * OV(s)
def top(x, s):
    w = HW(s); u = min(1, abs(x) / w); h = TH(s) * .5 * (max(0, 1 - u ** 10)) ** .5
    k = min(s, LN - s); fl = st(k / .25) * (1 - st((k - 1.2) / 1.5)); v = (abs(x) - .0) / w
    return h - .05 * fl * (math.exp(-((v - .30) / .055) ** 2) + math.exp(-((v - .66) / .055) ** 2))
V = []; F = []; NS = 800; m = 120
for j in range(NS + 1):
    s = LN * j / NS; p, t, n = fr(s); w = HW(s)
    for q in range(m):
        a = 2 * math.pi * q / m; x = w * math.copysign(abs(math.cos(a)) ** .5, math.cos(a)); h = top(x, s) if math.sin(a) >= 0 else -TH(s) * .5 * (max(0, 1 - (abs(x) / w) ** 10)) ** .5
        v = p + n * h; V.append((x, v.y, v.z))
for j in range(NS):
    for q in range(m): r_ = (q + 1) % m; F.append((j * m + q, j * m + r_, (j + 1) * m + r_, (j + 1) * m + q))
F += [tuple(range(m)), tuple(NS * m + q for q in range(m))]
o = mesh('Strap', V, F, SIL, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
def wrap(name, s, half, ex, m, bw):               # rounded loop around the band
    V = []; F = []; N = 64; R = [(-half, 0), (-half, ex), (half, ex), (half, 0)]
    for k in range(N):
        a = 2 * math.pi * k / N; cx = math.copysign(abs(math.cos(a)) ** .28, math.cos(a)); cy = math.copysign(abs(math.sin(a)) ** .28, math.sin(a))
        for l, g in R:
            p, t, n = fr(s + l); v = p + n * (cy * (TH(s) / 2 + .005 + g)); V.append((cx * (HW(s) + .01 + g), v.y, v.z))
    for k in range(N):
        for q in range(4): p_ = (k + 1) % N; F.append((k * 4 + q, k * 4 + (q + 1) % 4, p_ * 4 + (q + 1) % 4, p_ * 4 + q))
    o = mesh(name, V, F, m, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
    b = o.modifiers.new('b', 'BEVEL'); b.width = bw; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
wrap('Keeper', BK - 1.02, .22, .10, SIL, .05); wrap('Keeper', BK - 1.92, .22, .10, SIL, .05)
# buckle: rounded steel frame standing off the strap edge, with a pin
w = HW(BK) + .13; P = []
def P3(x, s, h): p, t, n = fr(s); v = p + n * h; return (x, v.y, v.z)
hb = .12; c = .16
pts = [(-w, -.30), (-w, .42 - c)] + [(-w + c - c * math.cos(math.pi / 2 * k / 8), .42 - c + c * math.sin(math.pi / 2 * k / 8)) for k in range(9)] + [(w - c + c * math.sin(math.pi / 2 * k / 8), .42 - c + c * math.cos(math.pi / 2 * k / 8)) for k in range(9)] + [(w, -.30)]
tube('Buckle', [P3(x, BK + l, hb) for x, l in pts], .085, STPOL, W); tube('BuckleBar', [P3(-w, BK - .30, hb * .6), P3(w, BK - .30, hb * .6)], .085, STPOL, W)
tube('BuckleSide', [P3(w, BK - .36, hb + .02), P3(w, BK - .28, hb - .05), P3(w, BK - .1, hb), P3(w, BK + .3, hb + .03)], .10, STPOL, W)
def capsule(name, x, s, L_, R, side, off, m, across=False):
    V = []; n = 40
    for k in range(n):
        a = 2 * math.pi * k / n; u, v = R * math.cos(a), R * math.sin(a)
        if across: u += math.copysign(L_, math.cos(a))
        else: v += math.copysign(L_, math.sin(a))
        V.append(P3(x + u, s + v, side * (TH(s + v) / 2 + off)))
    mesh(name, V, [tuple(range(n))], m, W, False)
for k in range(6):
    s = BK + .75 + k * .52
    for sd in (1, -1): capsule('Hole', 0, s, .12, .085, sd, .003, HOLE, True); 
    V = [P3(.0 + math.copysign(.12, math.cos(a)) + .10 * math.cos(a), s + .10 * math.sin(a), -(TH(s) / 2 + .002)) for a in [2 * math.pi * q / 48 for q in range(49)]]; tube('HoleRim', V, .016, SIL, W)
tube('Pin', [P3(0, BK - .34, -TH(BK) / 2 - .03), P3(0, BK + .34, -TH(BK) / 2 - .07)], .07, STPOL, W)
W.rotation_euler = (math.radians(-6), 0, math.radians(-29)); W.location = (-.66, -.7, 6.82); W.scale = (1.07,) * 3
