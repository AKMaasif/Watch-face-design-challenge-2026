# Smooth one-piece silicone strap that flows out of a lug-free round case; pin buckle, pill holes, two keepers. Exec'd from set.py.
from mathutils import Matrix
YAW = -29
SIL = bump(mat('Silicone', '#3A0A32', .5, Sheen_Weight=.25, Sheen_Roughness=.5, Specular_IOR_Level=.42), 160, .06, .004)
SIL.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value = lin('#E09AC8')
BUCK = brushed('Buckle', '#E8BE70', .22, 4, 4, 60, .06)
def cat(keys, n):
    out = []; q = [keys[0]] + keys + [keys[-1]]
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; out.append([.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w_) * t * t + (3 * y - x - 3 * z + w_) * t ** 3) for x, y, z, w_ in zip(a, b, c, e)])
    return out + [list(keys[-1])]
# key = x, y, z, twist deg (0 = width along x; 90 = outer face toward +x), width, thickness
def band(name, keys, n=18, tip=False):
    K = cat(keys, n); fr = []
    top_ = len(K) if keys[0][2] > 0 else len(K) - 3 * n
    for _ in range(200):
        Q = [list(k) for k in K]
        for i in range(n + 4, top_ - 2):
            for c in range(6): K[i][c] = (Q[i - 1][c] + 2 * Q[i][c] + Q[i + 1][c]) / 4
    for i, k in enumerate(K):
        a = K[max(i - 1, 0)]; b = K[min(i + 1, len(K) - 1)]; t = Vector([b[j] - a[j] for j in range(3)]).normalized(); r = math.radians(k[3])
        w = Vector((math.cos(r), -math.sin(r), 0)); w = (w - t * w.dot(t)).normalized(); nr = w.cross(t) if keys[0][2] > 0 else t.cross(w)
        fr.append((Vector(k[:3]), w, nr.normalized(), k[4], k[5], t))
    V = []; F = []; m = 48; N = len(fr)
    for i, (p, w, nr, wd, th, t) in enumerate(fr):
        for q in range(m):
            a = 2 * math.pi * q / m; e = .34; cx = math.copysign(abs(math.cos(a)) ** e, math.cos(a)); sy = math.copysign(abs(math.sin(a)) ** .5, math.sin(a))
            x = cx * wd / 2; h = sy * th / 2 * (1 - .45 * abs(cx) ** 4)
            V.append(p + w * x + nr * h)
    for i in range(N - 1):
        for q in range(m): s = (q + 1) % m; F.append((i * m + q, i * m + s, (i + 1) * m + s, (i + 1) * m + q))
    F.append(tuple(range(m))); F.append(tuple((N - 1) * m + q for q in range(m)))
    o = mesh(name, V, F, SIL, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth(); return o, fr
def at(fr, z, pick=lambda f: True):
    return min((f for f in fr if pick(f)), key=lambda f: abs(f[0].z - z))
def place_(o, f, off=0):
    p, w, nr, _, _, t = f; M_ = Matrix((w, t, nr)).transposed().to_4x4(); M_.translation = p + nr * off; o.parent = W; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_local = M_
def stadium(hw, hh, n=16):
    P = []
    for s, a0 in ((1, -math.pi / 2), (-1, math.pi / 2)):
        for k in range(n + 1): a = a0 + math.pi * k / n; P.append((s * (hw - hh) + hh * math.cos(a), hh * math.sin(a)))
    return P
def prism(name, P, z0, z1, m):
    n = len(P); o = mesh(name, [(x, y, z0) for x, y in P] + [(x, y, z1) for x, y in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, W, False); return o
TOP, ft = band('StrapTop', [(0, 0.38, 1.35, 0, 4.2, 0.62), (0, 0.42, 1.95, 0, 3.15, 0.6), (0, 0.55, 2.45, 0, 2.62, 0.46), (0.03, 0.92, 2.92, 5, 2.34, 0.34), (0.27, 1.48, 3.2, 20, 2.1, 0.27), (0.88, 2.1, 3.32, 42, 1.9, 0.24), (1.6, 2.54, 3.12, 64, 1.84, 0.22), (2.24, 2.77, 2.58, 84, 1.82, 0.21), (2.58, 2.8, 1.8, 98, 1.82, 0.21), (2.68, 2.74, 1.0, 106, 1.84, 0.21), (2.7, 2.7, 0.2, 110, 1.84, 0.21), (2.68, 2.7, -0.5, 111, 1.8, 0.2)])
BOT, fb = band('StrapBot', [(0, 0.38, -1.35, 0, 4.2, 0.62), (0, 0.42, -1.95, 0, 3.15, 0.6), (0, 0.55, -2.45, 0, 2.62, 0.46), (0.04, 0.93, -2.94, 3, 2.26, 0.34), (0.3, 1.52, -3.24, 20, 2.02, 0.27), (0.88, 2.1, -3.32, 42, 1.7799999999999998, 0.24), (1.6, 2.54, -3.12, 64, 1.7200000000000002, 0.22), (2.3, 2.75, -2.58, 84, 1.7, 0.2), (2.7, 2.77, -1.8, 98, 1.68, 0.19), (2.86, 2.68, -1.0, 106, 1.68, 0.19), (2.91, 2.63, -0.3, 110, 1.68, 0.19), (2.91, 2.62, 0.5, 110, 1.68, 0.19), (2.88, 2.66, 1.1, 107, 1.68, 0.19), (2.8, 2.72, 1.65, 101, 1.66, 0.18), (2.74, 2.75, 1.88, 98, 1.42, 0.15), (2.7, 2.76, 2.02, 96, 0.85, 0.1)], 18)
# holes: pill shaped, softly rimmed
back = lambda f: f[0].x > 1.9
for k, z in enumerate((1.02, .56, .10, -.90, -1.36, -1.82, -2.26)):
    f = at(fb, z, back); c = prism('Cut', stadium(.30, .115), -.4, .4, SIL); place_(c, f); c.hide_render = True
    md = BOT.modifiers.new('h%d' % k, 'BOOLEAN'); md.object = c; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
    r = tube('HoleRim', [(x, y, 0) for x, y in stadium(.315, .13)] + [(x, y, 0) for x, y in stadium(.315, .13)][:1], .022, SIL); place_(r, f, f[4] / 2 - .012)
bv = BOT.modifiers.new('bv', 'BEVEL'); bv.width = .014; bv.segments = 3; bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(50)
BOT.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
# keepers
for z in (1.28, .72 + 1.06):
    f = at(ft, z, back); R_ = 1.0; P = []
    for k in range(64):
        a = 2 * math.pi * k / 64; P.append((math.copysign(abs(math.cos(a)) ** .3, math.cos(a)) * R_, math.copysign(abs(math.sin(a)) ** .45, math.sin(a)) * .27 + .10))
    V = []; F = []
    for px, py in P:
        l = math.hypot(px, py - .10);
        for ix, iy in ((0, -.19), (0, .19), (.09, .16), (.09, -.16), ): V.append((px * (1 - ix / R_ * 0) + (px / R_) * ix, iy, py + ((py - .10) / .27) * ix * .9))
    n = len(P)
    for i in range(n):
        j = (i + 1) % n
        for q in range(4): s = (q + 1) % 4; F.append((i * 4 + q, j * 4 + q, j * 4 + s, i * 4 + s))
    o = mesh('Keeper', V, F, SIL, W); b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .035; b_.segments = 4; b_.limit_method = 'ANGLE'; place_(o, f)
# pin buckle
f = at(ft, -.42, back); e = put('BuckleE', None, W); place_(e, f, .16); e.scale = (-.93, -1, 1)
ring_ = [(x, y, 0) for x, y in ((-1.06, .34), (-1.08, -.20), (-1.0, -.42), (-.8, -.5), (.8, -.5), (1.0, -.42), (1.08, -.20), (1.06, .34))]
o = tube('Frame', smooth([(-1.0, .40, -.06), (-1.0, .1, .05), (-1.0, -.22, .12), (-.94, -.46, .16), (-.78, -.56, .17), (0, -.57, .18), (.78, -.56, .17), (.94, -.46, .16), (1.0, -.22, .12), (1.0, .1, .05), (1.0, .40, -.06)], 12), .085, BUCK, e)
tube('Bar', [(-1.03, .36, -.06), (1.03, .36, -.06)], .075, BUCK, e)
o = mesh('Tongue', [(x * w_, y, z + h_) for y, z, w_ in ((.42, .10, .17), (.30, .21, .17), (.0, .25, .16), (-.40, .27, .13), (-.62, .25, .10)) for x, h_ in ((-1, 0), (1, 0), (1, .085), (-1, .085))],
         [(i * 4 + q, i * 4 + (q + 1) % 4, i * 4 + 4 + (q + 1) % 4, i * 4 + 4 + q) for i in range(4) for q in range(4)] + [(3, 2, 1, 0), (16, 17, 18, 19)], BUCK, e)
b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .03; b_.segments = 4
for sx in (-1, 1): up(lathe('Cap', [(0, .03), (.07, .03), (.085, 0)], COPPER, e, 32, .004), (sx * 1.03, .36, -.06))
# pill side keys following the case edge
for a0 in (27, -27):
    tube('KeyBase', [(2.335 * math.cos(math.radians(a0 + q)), .36, 2.335 * math.sin(math.radians(a0 + q))) for q in [k * .25 - 9.3 for k in range(75)]], .155, DARK, W, lambda u: max(.02, min(1, (1 - max(0, 1 - min(u, 1 - u) / .14) ** 2) ** .5)))
    tube('Key', [(2.395 * math.cos(math.radians(a0 + q)), .36, 2.395 * math.sin(math.radians(a0 + q))) for q in [k * .25 - 8.2 for k in range(67)]], .125, COPPER, W, lambda u: max(.02, min(1, (1 - max(0, 1 - min(u, 1 - u) / .14) ** 2) ** .5)))
W.rotation_euler = (math.radians(-6), 0, math.radians(YAW)); W.location = (-.85, -.7, 5.15); W.scale = (1.09,) * 3
