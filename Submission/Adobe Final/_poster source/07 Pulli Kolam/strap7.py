# Cream silicone strap with wave ribs out of a lug-free cream case, closed round in a wrist loop as when worn:
# the buckle strap runs up over the top and down the back to the pin buckle, the holed strap runs under the bottom,
# up through the buckle and lies over the outside under the wide keeper. The watch stands on the step on its loop.
# Blue and orange quick-release tabs, two pushers (upper one with an orange stripe). Exec'd from set.py.
from mathutils import Matrix
YAW = -34; TH = 0; SC = 1.1; WL = (-.75, .2, PT + 3.915 * 1.1)
SIL = bump(mat('Silicone', '#E9E0CC', .48, Sheen_Weight=.2, Sheen_Roughness=.5, Specular_IOR_Level=.4), 160, .05, .004)
BUCK = brushed('Buckle', '#D7CAB0', .22, 4, 4, 60, .06)
BLUE = mat('TabBlue', '#2C66D2', .42, Sheen_Weight=.2); ORNG = mat('TabOrange', '#F2661A', .42, Sheen_Weight=.2)
def cat(keys, n):
    out = []; q = [keys[0]] + keys + [keys[-1]]
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; out.append([.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w_) * t * t + (3 * y - x - 3 * z + w_) * t ** 3) for x, y, z, w_ in zip(a, b, c, e)])
    return out + [list(keys[-1])]
# key = y, z, width, thickness (strap runs in the local y-z plane, width along x). sgn picks the outer face.
def band(name, keys, sgn, n=24, rib_end=.4):
    K = cat(keys, n); fr = []
    for i, k in enumerate(K):
        a = K[max(i - 1, 0)]; b = K[min(i + 1, len(K) - 1)]; t = Vector((0, b[0] - a[0], b[1] - a[1])).normalized()
        w = Vector((1, 0, 0)); nr = (w.cross(t) if sgn > 0 else t.cross(w)).normalized()
        fr.append((Vector((0, k[0], k[1])), w, nr, k[2], k[3], t))
    V = []; F = []; m = 72; N = len(fr); S_ = [0]
    for a_, b_ in zip(fr, fr[1:]): S_.append(S_[-1] + (b_[0] - a_[0]).length)
    for i, (p, w, nr, wd, th, t) in enumerate(fr):
        fade = min(1, max(0, (S_[i] - .9) / .3)) * min(1, max(0, (S_[-1] - S_[i] - rib_end) / .3))
        for q in range(m):
            a = 2 * math.pi * q / m; e = .34; cx = math.copysign(abs(math.cos(a)) ** e, math.cos(a)); sy = math.copysign(abs(math.sin(a)) ** .5, math.sin(a))
            x = cx * wd / 2; h = sy * th / 2 * (1 - .45 * abs(cx) ** 4)
            rib = 0
            if sy > .2: ph = S_[i] / .2 + .22 * math.sin(math.pi * cx); rib = .038 * fade * (.5 + .5 * math.cos(2 * math.pi * ph)) ** 4 * (1 - abs(cx) ** 8) * min(1, (sy - .2) / .5)
            V.append(p + w * x + nr * (h + rib))
    for i in range(N - 1):
        for q in range(m): s = (q + 1) % m; F.append((i * m + q, i * m + s, (i + 1) * m + s, (i + 1) * m + q))
    F.append(tuple(range(m))); F.append(tuple((N - 1) * m + q for q in range(m)))
    o = mesh(name, V, F, SIL, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth(); return o, fr, S_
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
# ---- buckle strap: up from the top lug, over the top of the wrist, down the back to the buckle
LUG = [(.38, 1.35, 4.2, .62), (.45, 1.95, 3.15, .58), (.62, 2.4, 2.5, .42), (.85, 2.85, 2.1, .26)]
TK = LUG + [(1.2, 3.3, 1.88, .21), (1.9, 3.66, 1.84, .21), (2.8, 3.8, 1.84, .21), (3.7, 3.66, 1.84, .21), (4.55, 3.25, 1.84, .21),
            (5.3, 2.55, 1.84, .21), (5.8, 1.7, 1.84, .21), (6.0, .95, 1.82, .2), (6.03, .62, 1.8, .2)]
TOP, ft, st = band('StrapTop', TK, 1, rib_end=.15)
# ---- holed strap: under the bottom, up the back, through the buckle frame, then over the buckle strap to the keeper
def over(s_back, off, wd, th):          # a point on the outside of the buckle strap, s_back along it from its end
    i = min(range(len(st)), key=lambda i: abs(st[-1] - st[i] - s_back)); p, _, nr = ft[i][:3]; q = p + nr * off; return (q.y, q.z, wd, th)
BK = [(y, -z, w, t) for y, z, w, t in LUG] + [(1.2, -3.3, 1.86, .21), (1.9, -3.66, 1.84, .21), (2.8, -3.8, 1.84, .21), (3.7, -3.66, 1.84, .21),
      (4.55, -3.25, 1.84, .21), (5.3, -2.55, 1.84, .21), (5.8, -1.7, 1.84, .21), (6.02, -.9, 1.82, .2), (6.1, -.25, 1.8, .2), (6.24, .45, 1.8, .2)]
BK += [over(s, .225, 1.8, .2) for s in (.65, 1.35, 2.1, 2.85)] + [over(3.3, .22, 1.7, .19), over(3.6, .21, 1.35, .15), over(3.78, .2, .8, .1)]
BOT, fb, sb = band('StrapBot', BK, -1)
# holes: pill shaped, softly rimmed, up the back below the buckle
for k, z in enumerate((-2.2, -1.6, -1.05, -.55)):
    f = min((f for f in fb if f[0].y > 5.0), key=lambda f: abs(f[0].z - z)); c = prism('Cut', stadium(.30, .115), -.4, .4, SIL); place_(c, f); c.hide_render = True
    md = BOT.modifiers.new('h%d' % k, 'BOOLEAN'); md.object = c; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
    r = tube('HoleRim', [(x, y, 0) for x, y in stadium(.315, .13)] + [(x, y, 0) for x, y in stadium(.315, .13)][:1], .022, SIL); place_(r, f, f[4] / 2 - .012)
bv = BOT.modifiers.new('bv', 'BEVEL'); bv.width = .014; bv.segments = 3; bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(50)
BOT.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
# wide keeper round both straps above the buckle
i = min(range(len(st)), key=lambda i: abs(st[-1] - st[i] - 1.75)); f = ft[i]; R_ = 1.0; P = []
for k in range(64):
    a = 2 * math.pi * k / 64; P.append((math.copysign(abs(math.cos(a)) ** .3, math.cos(a)) * R_, math.copysign(abs(math.sin(a)) ** .45, math.sin(a)) * .3 + .12))
V = []; F = []
for px, py in P:
    for ix, iy in ((0, -.36), (0, .36), (.09, .33), (.09, -.33)): V.append((px + (px / R_) * ix, iy, py + ((py - .12) / .3) * ix * .9))
n = len(P)
for i in range(n):
    j = (i + 1) % n
    for q in range(4): s = (q + 1) % 4; F.append((i * 4 + q, j * 4 + q, j * 4 + s, i * 4 + s))
o = mesh('Keeper', V, F, SIL, W); b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .035; b_.segments = 4; b_.limit_method = 'ANGLE'; place_(o, f)
# pin buckle on the end of the buckle strap, the frame reaching on past it
i = min(range(len(st)), key=lambda i: abs(st[-1] - st[i] - .08)); f = ft[i]; e = put('BuckleE', None, W); place_(e, f, .14); e.scale = (-1.08, -1, 1)
o = tube('Frame', smooth([(-1.0, .40, -.06), (-1.0, .1, .05), (-1.0, -.22, .12), (-.94, -.46, .16), (-.78, -.56, .17), (0, -.57, .18), (.78, -.56, .17), (.94, -.46, .16), (1.0, -.22, .12), (1.0, .1, .05), (1.0, .40, -.06)], 12), .085, BUCK, e)
tube('Bar', [(-1.03, .36, -.06), (1.03, .36, -.06)], .075, BUCK, e)
o = mesh('Tongue', [(x * w_, y, z + h_) for y, z, w_ in ((.42, .10, .17), (.30, .21, .17), (.0, .25, .16), (-.40, .27, .13), (-.62, .25, .10)) for x, h_ in ((-1, 0), (1, 0), (1, .085), (-1, .085))],
         [(i * 4 + q, i * 4 + (q + 1) % 4, i * 4 + 4 + (q + 1) % 4, i * 4 + 4 + q) for i in range(4) for q in range(4)] + [(3, 2, 1, 0), (16, 17, 18, 19)], BUCK, e)
b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .03; b_.segments = 4
for sx in (-1, 1): up(lathe('Cap', [(0, .03), (.07, .03), (.085, 0)], BUCK, e, 32, .004), (sx * 1.03, .36, -.06))
# quick-release tabs where the strap leaves the case: blue on one side, orange on the other
for fr_, z, sd, m_ in ((ft, 2.62, -1, BLUE), (fb, -2.62, 1, ORNG)):
    f = at(fr_, z, lambda f: f[0].y < 1.5); e = put('TabE', None, W); place_(e, f)
    box('Tab', (.2, .34, f[4] * .72), m_, (sd * (f[3] / 2 + .05), 0, 0), e, .05)
# two pushers on the right flank; the upper one carries an orange stripe
for a0, stripe in ((30, True), (-30, False)):
    d_ = Vector((math.cos(math.radians(a0)), 0, math.sin(math.radians(a0)))); R4 = d_.to_track_quat('Y', 'Z').to_matrix().to_4x4()
    for nm_, pr_, m_ in (('Pusher', [(0, 0), (.165, 0), (.165, .30), (.15, .345), (0, .355)], CREAM),) + ((('Stripe', [(.171, .17), (.171, .25)], ORNG),) if stripe else ()):
        o = lathe(nm_, pr_, m_, W, 96, .012 if nm_ == 'Pusher' else 0); o.matrix_local = Matrix.Translation(d_ * 2.27 + Vector((0, .36, 0))) @ R4
W.rotation_euler = (math.radians(TH), 0, math.radians(YAW)); W.location = WL; W.scale = (SC,) * 3
