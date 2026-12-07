# Polished steel case with swept, solid steel lugs and a smooth bezel, two round crowns, a ribbed navy rubber strap closed in a wrist loop and fastened with a folding steel clasp.
from mathutils import Matrix
YAW = -40; SC = 1.1
STEEL = mat('SteelPolished', '#B4BABF', .2, 1)
STEEL2 = brushed('SteelSatin', '#C7CCD0', .26, 90, 3, 3)
RUB = bump(bump(mat('NavyRubber', '#17284F', .5, Sheen_Weight=.12, Sheen_Roughness=.5, Specular_IOR_Level=.4), 170, .04, .003), 4, .05, .02, 3)
bpy.data.objects['Case'].data.materials[0] = STEEL
BEZ = mat('SteelBezel', '#A9AFB5', .16, 1); bpy.data.objects['CasePolish'].data.materials[0] = BEZ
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
            if sy > .2:
                # fine ribs: a centre groove and two edge ridges (rib crests are raised, centre is a shallow channel)
                g = fade * min(1, (sy - .2) / .4) * (.085 * math.exp(-(cx / .09) ** 2) + .07 * math.exp(-((abs(cx) - .55) / .06) ** 2) + .06 * math.exp(-((abs(cx) - .8) / .05) ** 2) + .02 * math.cos(cx * 40) * math.exp(-(cx / .55) ** 6) * 0)
            V.append(p + w * x + nr * (h - g))
    for i in range(N - 1):
        for q in range(m): s = (q + 1) % m; F.append((i * m + q, i * m + s, (i + 1) * m + s, (i + 1) * m + q))
    F.append(tuple(range(m))); F.append(tuple((N - 1) * m + q for q in range(m)))
    o = mesh(name, V, F, RUB, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth(); return o, fr, S_
def place_(o, f, off=0):
    p, w, nr, _, _, t = f; M_ = Matrix((w, t, nr)).transposed().to_4x4(); M_.translation = p + nr * off; o.parent = W; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_local = M_
WD = 2.0
LUG = [(.35, 1.5, 2.0, .5), (.38, 2.4, 1.98, .46), (.5, 2.95, 1.96, .4), (.85, 3.45, 1.95, .34)]
TK = LUG + [(1.5, 3.85, 1.94, .3), (2.5, 4.12, 1.9, .28), (3.6, 4.1, 1.86, .28), (4.6, 3.7, 1.82, .28), (5.4, 2.9, 1.78, .28), (5.95, 1.9, 1.76, .28), (6.15, .9, 1.74, .28), (6.12, -.2, 1.72, .28), (5.85, -1.3, 1.7, .28), (5.35, -2.2, 1.68, .28), (4.9, -2.75, 1.66, .28)]
TOP, ft, st = band('StrapTop', TK, 1, rib_end=.15)
BK = [(y, -z, w, t) for y, z, w, t in LUG] + [(1.5, -3.85, 1.94, .3), (2.5, -4.12, 1.9, .28), (3.6, -4.1, 1.86, .28), (4.3, -3.8, 1.8, .28), (4.75, -3.3, 1.72, .28), (4.95, -3.0, 1.68, .28)]
BOT, fb, sb = band('StrapBot', BK, -1)
for o in (TOP, BOT):
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = .014; bv.segments = 3; bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(50)
# folding clasp where the two straps meet at the lower back of the loop
f = ft[-1]; e = put('ClaspE', None, W); place_(e, f, 0)
cA = box('ClaspPlate', (1.95, 1.9, .2), STEEL2, (0, .95, .26), e, .06, 0)
cB = box('ClaspFold', (1.75, 1.0, .14), STEEL, (0, -.15, .42), e, .05, 0)
for sx in (-1, 1):
    box('ClaspHinge', (.12, 1.7, .16), STEEL, (sx * .93, .3, .42), e, .04, 0)
    up(lathe('ClaspRivet', [(0, 0), (.1, 0), (.1, .03), (.07, .06), (0, .07)], STEEL, e, 24, .004), (sx * .55, .1, .52))
box('ClaspPush', (.7, .35, .1), STEEL, (0, -.85, .5), e, .04, 0)
# two large round crowns on the right flank with a ring seat, domed tops
def crown(R, L):
    return [(0, 0), (R + .06, 0), (R + .06, .08), (R, .1), (R, L - .08), (R - .03, L - .02), (R - .1, L + .02), (0, L + .05)]
for a0, R, L in ((26, .24, .34), (-12, .24, .34)):
    d_ = Vector((math.cos(math.radians(a0)), 0, math.sin(math.radians(a0)))); R4 = d_.to_track_quat('Y', 'Z').to_matrix().to_4x4()
    o = lathe('Pusher', crown(R, L), STEEL, W, 64, .008); o.matrix_local = Matrix.Translation(d_ * 2.4 + Vector((0, .3, 0))) @ R4
W.scale = (SC,) * 3
