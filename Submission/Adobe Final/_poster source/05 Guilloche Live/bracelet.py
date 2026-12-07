# Steel chronograph case with broad shoulders, coin-edge crown, two round pushers, beads-of-rice steel bracelet.
from mathutils import Matrix
import bisect
STEEL = brushed('SteelBrushed', '#DADDE0', .30, 2, 60, 60, .05)
STPOL = mat('SteelPolished', '#E6E8EA', .13, 1); GOLDP = mat('GoldPolished', '#F0C46A', .17, 1); PIN = mat('LinkGap', '#15171B', .4, .8)
def radial(n, prof, flute, m, ang, name, x0=2.30):
    V = []; F = []; k = len(prof); N = n * 8
    for i in range(N):
        th = 2 * math.pi * i / N; c = math.cos(th * n) if flute else 0
        for r, l, f in prof: V.append((x0 + l, .40 + (r + f * c * .02) * math.cos(th), (r + f * c * .02) * math.sin(th)))
    for i in range(N):
        j = (i + 1) % N
        for q in range(k - 1): F.append((i * k + q, i * k + q + 1, j * k + q + 1, j * k + q))
    o = mesh(name, V, F, m, W); b = o.modifiers.new('b', 'BEVEL'); b.width = .02; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35); o.modifiers.new('wn', 'WEIGHTED_NORMAL'); o.rotation_euler = (0, -math.radians(ang), 0)
radial(28, [(.15, 0, 0), (.15, .10, 0), (.27, .10, 0), (.31, .14, 1), (.31, .40, 1), (.27, .45, 0), (.2, .48, 0), (0, .50, 0)], 1, STPOL, 0, 'Crown')
for a in (31, -31):
    radial(24, [(.25, -.05, 0), (.25, .10, 0), (.21, .13, 0), (.17, .14, 0), (.17, .30, 0)], 0, STPOL, a, 'Collar')
    radial(24, [(.17, .12, 0), (.17, .20, 0), (.25, .21, 0), (.27, .24, 0), (.27, .37, 0), (.24, .41, 0), (0, .43, 0)], 0, STPOL, a, 'Pusher')
def hullR(th):                       # case outline: circle blended into broad shoulders
    n = 720; best = 1e9; HWX, HZZ = 1.46, 2.76
    for i in range(n):
        a = 2 * math.pi * i / n; c = math.cos(th - a)
        if c > .05: best = min(best, max(2.36, abs(math.cos(a)) * HWX + abs(math.sin(a)) * HZZ + .06) / c)
    return best
N = 576; R_ = [hullR(2 * math.pi * i / N) for i in range(N)]; R_ = [2.36 if abs(r * math.cos(2 * math.pi * i / N)) < 1.27 and abs(r * math.sin(2 * math.pi * i / N)) > 1.9 else r for i, r in enumerate(R_)]; V = []; F = []
for i in range(N):
    a = 2 * math.pi * i / N; r = R_[i]; d = max(0, r - 2.36); yf = .06 + d * .62 + .10 * d * d; yb = .92 + .08 * min(1, d * 2)
    for q, y in ((2.20, .12), (2.33, .06), (2.36 + (r - 2.40) * .5, .06 + d * .24), (r - .04, yf), (r, yf + .05), (r, yb - .06), (r - .06, yb), (0, yb)): V.append((q * math.cos(a), y, q * math.sin(a)))
for i in range(N):
    j = (i + 1) % N
    for q in range(7): F.append((i * 8 + q, i * 8 + q + 1, j * 8 + q + 1, j * 8 + q))
o = mesh('Body', V, F, STEEL, W); b = o.modifiers.new('b', 'BEVEL'); b.width = .025; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(38); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
path = bez((.36, 2.22), (.58, 3.0), (1.0, 4.12), (2.2, 4.12), 80)[:-1] + bez((2.2, 4.12), (4.1, 4.1), (4.65, 1.8), (4.65, 0), 80)[:-1]
path = path + [(4.65, 0)] + [(y, -z) for y, z in path[::-1]]
D = [0]
for a, b in zip(path, path[1:]): D.append(D[-1] + math.dist(a, b))
LN = D[-1]
def fr(s):
    i = min(max(bisect.bisect_right(D, s) - 1, 0), len(path) - 2); f = (s - D[i]) / max(1e-6, D[i + 1] - D[i]); a, b = path[i], path[i + 1]
    p = Vector((0, a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); q = Vector((0, b[0] - a[0], b[1] - a[1])).normalized(); nr = Vector((0, -q.z, q.y))
    if nr.y * (p.y - 2.4) + nr.z * p.z < 0: nr = -nr
    return p, q, nr
def link(x0, x1, s0, s1, th, m, crown, bev):     # rounded link that follows the band
    nx, ns = 10, 6; V = []; F = []
    for side in (1, -1):
        for j in range(ns + 1):
            p, t, n = fr(s0 + (s1 - s0) * j / ns)
            for i in range(nx + 1):
                u = i / nx * 2 - 1; x = (x0 + x1) / 2 + u * (x1 - x0) / 2; h = th / 2 - (crown * u * u if side > 0 else 0)
                v = p + n * (side * h); V.append((x, v.y, v.z))
    k = (nx + 1) * (ns + 1); g = lambda sd, j, i: sd * k + j * (nx + 1) + i
    for j in range(ns):
        for i in range(nx): F.append((g(0, j, i), g(0, j, i + 1), g(0, j + 1, i + 1), g(0, j + 1, i))); F.append((g(1, j, i), g(1, j + 1, i), g(1, j + 1, i + 1), g(1, j, i + 1)))
    for j in range(ns): F.append((g(0, j, 0), g(0, j + 1, 0), g(1, j + 1, 0), g(1, j, 0))); F.append((g(0, j, nx), g(1, j, nx), g(1, j + 1, nx), g(0, j + 1, nx)))
    for i in range(nx): F.append((g(0, 0, i), g(1, 0, i), g(1, 0, i + 1), g(0, 0, i + 1))); F.append((g(0, ns, i), g(0, ns, i + 1), g(1, ns, i + 1), g(1, ns, i)))
    o = mesh('Link', V, F, m, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
    b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
hw = lambda s: 1.22 - .20 * (1 - abs(2 * s / LN - 1))
def bead(x0, x1, s0, s1, m, th=.31): # rounded rice bead
    nx, ns = 14, 10; V = []; F = []
    for j in range(ns + 1):
        u = j / ns * 2 - 1; e = math.sqrt(max(0, 1 - max(0, (abs(u) - .72) / .28) ** 2 * .75)); p, t, n = fr(s0 + (s1 - s0) * j / ns)
        for i in range(nx + 1):
            a = math.pi * i / nx; x = (x0 + x1) / 2 - (x1 - x0) / 2 * math.cos(a) * (.82 + .18 * e); h = -.02 + (th / 2 + .03) * max(0, math.sin(a)) ** .8 * e
            v = p + n * h; V.append((x, v.y, v.z))
    for j in range(ns):
        for i in range(nx): q = j * (nx + 1) + i; F.append((q, q + 1, q + nx + 2, q + nx + 1))
    for j in (0, ns): F.append(tuple(j * (nx + 1) + i for i in range(nx + 1)))
    o = mesh('Bead', V, F, m, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
    b = o.modifiers.new('b', 'BEVEL'); b.width = .025; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(50); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
N_ = round((LN - .04) / .44); PT_ = (LN - .04) / N_; s = .02; G_ = .026
for k in range(N_):
    w = hw(s + PT_ / 2); o_ = w * .27; c5 = (w - o_) * 2 / 5
    for sg in (-1, 1):
        a, b = sorted((sg * (w - o_ + .012), sg * w)); link(a, b, s, s + PT_ - G_, .27, STEEL, .02, .035)
    for q in range(5):
        x = -(w - o_) + c5 * q; off = PT_ / 2 if q % 2 else 0
        if off:
            if k == 0: bead(x + .01, x + c5 - .01, s, s + PT_ / 2 - .02, STPOL)
            if k == N_ - 1: bead(x + .01, x + c5 - .01, s + PT_ / 2, s + PT_ - .02, STPOL); continue
        bead(x + .010, x + c5 - .010, s + off, s + off + PT_ - .02, STPOL)
    s += PT_
q0 = .0
while q0 < LN - .1: link(-hw(q0) + .06, hw(q0) - .06, q0, min(q0 + .25, LN), .15, PIN, 0, .005); q0 += .25
W.rotation_euler = (math.radians(-7), 0, math.radians(-17)); W.location = (.0, -1.0, 5.55); W.scale = (1.0,) * 3
