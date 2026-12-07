# Bronze chronograph on a cognac stitched leather strap, closed in a wrist loop; three knurled pushers, steel lugs and pin buckle.
from mathutils import Matrix
YAW = 27; SC = 1.1
STEEL = brushed('BronzeBrushed', '#C98E5C', .26, 90, 3, 3)
POL = mat('BronzePolished', '#E0A06C', .1, 1)
RUB = bump(bump(mat('CognacLeather', '#8E3F18', .42, Coat_Weight=.25, Coat_Roughness=.35), 90, .6, .02, 2, 'VORO'), 5, .15, .02, colvar=('#7C3412', '#A04E22', 2.2))
STH = mat('CreamThread', '#EADBBC', .6)
BUCK = POL
bpy.data.objects['Case'].data.materials[0] = STEEL
BEZ = mat('BlackBezel', '#07070A', .22, 0, Coat_Weight=.6, Coat_Roughness=.08); bpy.data.objects['CasePolish'].data.materials[0] = BEZ
def cat(keys, n):
    out = []; q = [keys[0]] + keys + [keys[-1]]
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; out.append([.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w_) * t * t + (3 * y - x - 3 * z + w_) * t ** 3) for x, y, z, w_ in zip(a, b, c, e)])
    return out + [list(keys[-1])]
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
            g = 0
            if sy > .2: g = 0
            V.append(p + w * x + nr * (h - g))
    for i in range(N - 1):
        for q in range(m): s = (q + 1) % m; F.append((i * m + q, i * m + s, (i + 1) * m + s, (i + 1) * m + q))
    F.append(tuple(range(m))); F.append(tuple((N - 1) * m + q for q in range(m)))
    o = mesh(name, V, F, RUB, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth(); return o, fr, S_
def at(fr, z, pick=lambda f: True): return min((f for f in fr if pick(f)), key=lambda f: abs(f[0].z - z))
def place_(o, f, off=0):
    p, w, nr, _, _, t = f; M_ = Matrix((w, t, nr)).transposed().to_4x4(); M_.translation = p + nr * off; o.parent = W; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_local = M_
def stadium(hw, hh, n=16):
    P = []
    for s, a0 in ((1, -math.pi / 2), (-1, math.pi / 2)):
        for k in range(n + 1): a = a0 + math.pi * k / n; P.append((s * (hw - hh) + hh * math.cos(a), hh * math.sin(a)))
    return P
def prism(name, P, z0, z1, m):
    n = len(P); return mesh(name, [(x, y, z0) for x, y in P] + [(x, y, z1) for x, y in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, W, False)
WD = 2.2
LUG = [(.35, 1.5, 2.4, .5), (.38, 2.4, 2.35, .46), (.5, 2.95, 2.3, .4), (.85, 3.45, 2.28, .32)]
TK = LUG + [(1.5, 3.85, 2.26, .26), (2.5, 4.12, WD, .26), (3.6, 4.1, WD, .26), (4.6, 3.7, WD, .26), (5.4, 2.9, WD, .26), (5.95, 1.9, WD, .26), (6.15, .9, WD, .26), (6.2, .5, WD, .26)]
TOP, ft, st = band('StrapTop', TK, 1, rib_end=.15)
def over(s_back, off, wd, th):
    i = min(range(len(st)), key=lambda i: abs(st[-1] - st[i] - s_back)); p, _, nr = ft[i][:3]; q = p + nr * off; return (q.y, q.z, wd, th)
BK = [(y, -z, w, t) for y, z, w, t in LUG] + [(1.5, -3.85, 2.34, .33), (2.5, -4.12, WD, .26), (3.6, -4.1, WD, .26), (4.6, -3.7, WD, .26), (5.4, -2.9, WD, .26), (5.95, -1.9, WD, .26), (6.2, -.9, WD, .26), (6.3, -.25, WD, .26), (6.45, .45, WD, .26)]
BK += [over(s, .3, WD, .26) for s in (.7, 1.4, 2.15, 2.9)] + [over(3.35, .29, 2.1, .27), over(3.65, .27, 1.7, .2), over(3.85, .25, 1.0, .12)]
BOT, fb, sb = band('StrapBot', BK, -1)
for k, z in enumerate((-2.5, -1.9, -1.3, -.7)):
    f = min((f for f in fb if f[0].y > 5.0), key=lambda f: abs(f[0].z - z)); c = prism('Cut', stadium(.30, .115), -.4, .4, RUB); place_(c, f); c.hide_render = True
    md = BOT.modifiers.new('h%d' % k, 'BOOLEAN'); md.object = c; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
    r = tube('HoleRim', [(x, y, 0) for x, y in stadium(.315, .13)] + [(x, y, 0) for x, y in stadium(.315, .13)][:1], .022, RUB); place_(r, f, f[4] / 2 - .012)
bv = BOT.modifiers.new('bv', 'BEVEL'); bv.width = .014; bv.segments = 3; bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(50)
BOT.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
i = min(range(len(st)), key=lambda i: abs(st[-1] - st[i] - 1.85)); f = ft[i]; R_ = 1.3; P = []
for k in range(64):
    a = 2 * math.pi * k / 64; P.append((math.copysign(abs(math.cos(a)) ** .3, math.cos(a)) * R_, math.copysign(abs(math.sin(a)) ** .45, math.sin(a)) * .34 + .14))
V = []; F = []
for px, py in P:
    for ix, iy in ((0, -.34), (0, .34), (.09, .31), (.09, -.31)): V.append((px + (px / R_) * ix, iy, py + ((py - .14) / .34) * ix * .9))
n = len(P)
for i in range(n):
    j = (i + 1) % n
    for q in range(4): s = (q + 1) % 4; F.append((i * 4 + q, j * 4 + q, j * 4 + s, i * 4 + s))
o = mesh('Keeper', V, F, RUB, W); b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .035; b_.segments = 4; b_.limit_method = 'ANGLE'; place_(o, f)
i = min(range(len(st)), key=lambda i: abs(st[-1] - st[i] - .08)); f = ft[i]; e = put('BuckleE', None, W); place_(e, f, .16); e.scale = (-1.3, -1, 1)
o = tube('Frame', smooth([(-1.0, .40, -.06), (-1.0, .1, .05), (-1.0, -.22, .12), (-.94, -.46, .16), (-.78, -.56, .17), (0, -.57, .18), (.78, -.56, .17), (.94, -.46, .16), (1.0, -.22, .12), (1.0, .1, .05), (1.0, .40, -.06)], 12), .085, BUCK, e)
tube('Bar', [(-1.03, .36, -.06), (1.03, .36, -.06)], .075, BUCK, e)
o = mesh('Tongue', [(x * w_, y, z + h_) for y, z, w_ in ((.42, .10, .17), (.30, .21, .17), (.0, .25, .16), (-.40, .27, .13), (-.62, .25, .10)) for x, h_ in ((-1, 0), (1, 0), (1, .085), (-1, .085))],
         [(i * 4 + q, i * 4 + (q + 1) % 4, i * 4 + 4 + (q + 1) % 4, i * 4 + 4 + q) for i in range(4) for q in range(4)] + [(3, 2, 1, 0), (16, 17, 18, 19)], BUCK, e)
b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .03; b_.segments = 4
# cream contrast stitching along both edges of each strap
def stitch(name, fr, S_, s0, s1):
    V = []; F = []; x_ = s0
    while x_ < s1:
        i = min(range(len(S_)), key=lambda j: abs(S_[j] - x_)); p, w, nr, wd, th, t = fr[i]
        for sx in (-1, 1):
            c = p + w * sx * (wd / 2 - .2) + nr * (th / 2 * (1 - .45 * ((wd / 2 - .2) / (wd / 2)) ** 4) + .006)
            a_ = c - t * .085; b_ = c + t * .085; n0 = len(V); V += [tuple(a_ + w * .02), tuple(a_ - w * .02), tuple(b_ - w * .02), tuple(b_ + w * .02)]; F.append((n0, n0 + 1, n0 + 2, n0 + 3))
        x_ += .23
    return mesh(name, V, F, STH, W, False)
stitch('StitchTop', ft, st, 1.6, st[-1] - .5)
stitch('StitchBot', fb, sb, 1.6, sb[-1] - 4.2)
# slender curved horn lugs (bronze), thin pump pushers and a small ridged crown, fine bezel ticks
def ridged(R, L):
    pr = [(0, 0), (R, 0)]
    for k in range(9): z = .04 + L / 10 * k; pr += [(R, z), (R + .018, z + L / 40), (R, z + L / 10 - .008)]
    return pr + [(R, L), (R - .02, L + .03), (0, L + .035)]
for a0, R, L, off in ((26, .095, .26, 2.36), (0, .2, .24, 2.36), (-26, .095, .26, 2.36)):
    d_ = Vector((math.cos(math.radians(a0)), 0, math.sin(math.radians(a0)))); R4 = d_.to_track_quat('Y', 'Z').to_matrix().to_4x4()
    if R < .15:
        o = lathe('Pusher', [(0, 0), (.06, 0), (.06, .16), (R, .17), (R, L), (R - .015, L + .02), (0, L + .03)], POL, W, 64, .004)
    else: o = lathe('Pusher', ridged(R, L), STEEL, W, 96, .004)
    o.matrix_local = Matrix.Translation(d_ * off + Vector((0, .3, 0))) @ R4
TICK = mat('TickCream', '#EFE6D2', .45)
for k in range(120):
    a = 2 * math.pi * k / 120; big = k % 10 == 0; mid = k % 5 == 0
    L_ = .2 if big else (.13 if mid else .075)
    t_ = box('Tick', (.05 if big else .02, .014, L_), TICK, ((2.34 - L_ / 2) * math.cos(a), -.262, (2.34 - L_ / 2) * math.sin(a)), W, 0, 0); t_.rotation_euler = (0, math.pi / 2 - a, 0)
W.scale = (SC,) * 3
