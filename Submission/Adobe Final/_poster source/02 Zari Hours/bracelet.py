# Two-tone steel and gold link bracelet, lugged steel case, gold bezel, fluted gold crown and two pump pushers.
from mathutils import Matrix
import bisect
STEEL = brushed('SteelBrushed', '#C4C8CE', .24, 2, 60, 60, .05)
STPOL = mat('SteelPolished', '#D8DBE0', .07, 1); GOLDP = mat('GoldPolished', '#F0C46A', .17, 1); PIN = mat('LinkGap', '#15171B', .4, .8)
def radial(n, prof, flute, m, ang, name, x0=2.30):
    V = []; F = []; k = len(prof); N = n * 8
    for i in range(N):
        th = 2 * math.pi * i / N; c = math.cos(th * n) if flute else 0
        for r, l, f in prof: V.append((x0 + l, .40 + (r + f * c * .02) * math.cos(th), (r + f * c * .02) * math.sin(th)))
    for i in range(N):
        j = (i + 1) % N
        for q in range(k - 1): F.append((i * k + q, i * k + q + 1, j * k + q + 1, j * k + q))
    o = mesh(name, V, F, m, W); b = o.modifiers.new('b', 'BEVEL'); b.width = .02; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35); o.modifiers.new('wn', 'WEIGHTED_NORMAL'); o.rotation_euler = (0, -math.radians(ang), 0)
radial(28, [(.15, 0, 0), (.15, .10, 0), (.27, .10, 0), (.31, .14, 1), (.31, .40, 1), (.27, .45, 0), (.2, .48, 0), (0, .50, 0)], 1, GOLDP, 0, 'Crown')
for a in (31, -31):
    radial(24, [(.25, -.05, 0), (.25, .10, 0), (.21, .13, 0), (.17, .14, 0), (.17, .30, 0)], 0, GOLDP, a, 'Collar')
    radial(24, [(.17, .12, 0), (.17, .20, 0), (.25, .21, 0), (.27, .24, 0), (.27, .37, 0), (.24, .41, 0), (0, .43, 0)], 0, STPOL, a, 'Pusher')
def lug(sx, sz):     # flows out of the case side and wraps the bracelet
    K = [(1.66, .34, 1.15, .80, .78), (1.60, .32, 1.6, .74, .72), (1.47, .36, 2.0, .60, .60), (1.36, .46, 2.35, .50, .46), (1.30, .68, 2.66, .44, .34), (1.28, .80, 2.76, .36, .22)]
    K = smooth(K, 8); V = []; F = []; m = 40
    for i, (x, y, z, w, th) in enumerate(K):
        a = K[max(i - 1, 0)]; b_ = K[min(i + 1, len(K) - 1)]; t = Vector((0, b_[1] - a[1], b_[2] - a[2])).normalized(); n = Vector((0, t.z, -t.y))
        for q in range(m):
            g = 2 * math.pi * q / m; cx = math.copysign(abs(math.cos(g)) ** .5, math.cos(g)) * w / 2; cy = math.copysign(abs(math.sin(g)) ** .5, math.sin(g)) * th / 2
            p = Vector((x + cx, y, z)) + n * cy; V.append((sx * p.x, p.y, sz * p.z))
    for i in range(len(K) - 1):
        for q in range(m): p = (q + 1) % m; F.append((i * m + q, i * m + p, (i + 1) * m + p, (i + 1) * m + q))
    F.append(tuple(range(m))); F.append(tuple((len(K) - 1) * m + q for q in range(m)))
    o = mesh('Lug', V, F, STEEL, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
for sx in (-1, 1):
    for sz in (-1, 1): lug(sx, sz)
path = bez((.55, 2.12), (.52, 3.2), (1.0, 4.12), (2.2, 4.12), 80)[:-1] + bez((2.2, 4.12), (4.1, 4.1), (4.65, 1.8), (4.65, 0), 80)[:-1]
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
hw = lambda s: 1.06 - .22 * (1 - abs(2 * s / LN - 1))
N_ = round((LN - .68) / .5); PT_ = (LN - .68) / N_; s = .34; G_ = .022
# curved solid end links close the gap to the case
for a, b in ((.0, .33), (LN - .33, LN)):
    link(-1.06, 1.06, a, b, .42, STEEL, .02, .03)
for k in range(N_):
    e = s + PT_ - G_; w = hw(s + PT_ / 2); c = w * .36; g = w * .19; mid = s + PT_ / 2
    for sg in (-1, 1):
        a, b = sorted((sg * (c + g + .012), sg * w)); link(a, b, s, e, .30, STEEL, .012, .03)
        a, b = sorted((sg * (c + .012), sg * (c + g - .012)))
        for q in (0, 1): link(a, b, s + q * PT_ / 2 + .004, s + (q + 1) * PT_ / 2 - .022, .335, GOLDP, .03, .035)
    if k == N_ - 1: link(-c + .012, c - .012, mid, e, .335, STPOL, .03, .03)
    else: link(-c + .012, c - .012, mid, mid + PT_ - G_, .335, STPOL, .03, .035)
    if k == 0: link(-c + .012, c - .012, s, mid - G_, .335, STPOL, .03, .03)
    s += PT_
# dark core so gaps read as depth
q0 = .3
while q0 < LN - .4: link(-hw(q0) + .06, hw(q0) - .06, q0, min(q0 + .25, LN - .3), .17, PIN, 0, .005); q0 += .25
W.rotation_euler = (math.radians(-7), 0, math.radians(-20)); W.location = (.0, -1.0, 5.87); W.scale = (1.04,) * 3
