# Burnished brown leather strap with tonal stitching, steel case with faceted converging lugs, wide gold bezel, crown + two pushers.
from mathutils import Matrix
import bisect
STEEL = brushed('CaseSteel', '#A3A29E', .24, 2, 60, 60, .05); STPOL = mat('SteelPolished', '#C9C9C6', .1, 1); GOLDP = mat('GoldPolished', '#EFC27A', .13, 1)
THR = bump(mat('Thread', '#96603A', .6), 60, .3, .01)
def radial(n, prof, flute, m, ang, name, x0=2.30):
    V = []; F = []; k = len(prof); N = n * 8
    for i in range(N):
        th = 2 * math.pi * i / N; c = math.cos(th * n) if flute else 0
        for r, l, f in prof: V.append((x0 + l, .40 + (r + f * c * .016) * math.cos(th), (r + f * c * .016) * math.sin(th)))
    for i in range(N):
        j = (i + 1) % N
        for q in range(k - 1): F.append((i * k + q, i * k + q + 1, j * k + q + 1, j * k + q))
    o = mesh(name, V, F, m, W); b = o.modifiers.new('b', 'BEVEL'); b.width = .018; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35); o.modifiers.new('wn', 'WEIGHTED_NORMAL'); o.rotation_euler = (0, -math.radians(ang), 0)
radial(26, [(.14, 0, 0), (.14, .10, 0), (.24, .10, 0), (.27, .13, 1), (.27, .34, 1), (.23, .39, 0), (.16, .42, 0), (0, .43, 0)], 1, STPOL, 0, 'Crown')
for a in (30, -30):
    radial(24, [(.27, -.06, 0), (.27, .05, 0), (.24, .08, 0), (.14, .09, 0), (.14, .27, 0)], 0, STPOL, a, 'Collar')
    radial(24, [(.14, .10, 0), (.14, .19, 0), (.23, .20, 0), (.25, .23, 0), (.25, .30, 0)], 0, STPOL, a, 'PushBody')
    radial(24, [(.25, .29, 0), (.262, .31, 0), (.262, .38, 0), (.23, .42, 0), (0, .435, 0)], 0, GOLDP, a, 'PushCap')
# faceted lugs: broad at the case, converging to a blunt point beside the strap
def lug(sx, sz):
    K = [(1.40, 2.18, .02, .86, 1.10), (1.22, 1.86, .03, .86, 1.55), (1.16, 1.63, .07, .84, 2.00), (1.15, 1.48, .16, .84, 2.40), (1.15, 1.38, .30, .86, 2.75), (1.15, 1.30, .50, .90, 3.02), (1.16, 1.25, .68, .92, 3.12)]   # x in/out, y front/back, z
    V = []; F = []
    for a, b_, y0, y1, z in K:
        c = (b_ - a) * .38; V += [(sx * a, y0, sz * z), (sx * (b_ - c), y0, sz * z), (sx * b_, y0 + .17, sz * z), (sx * b_, y1 - .05, sz * z), (sx * (b_ - .06), y1, sz * z), (sx * a, y1, sz * z)]
    for i in range(len(K) - 1):
        for q in range(6): p = (q + 1) % 6; F.append((i * 6 + q, i * 6 + p, i * 6 + 6 + p, i * 6 + 6 + q))
    F += [tuple(range(6)), tuple((len(K) - 1) * 6 + q for q in range(6))]
    o = mesh('Lug', V, F, STEEL, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
    b = o.modifiers.new('b', 'BEVEL'); b.width = .035; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(18); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
for sx in (-1, 1):
    for sz in (-1, 1): lug(sx, sz)
path = bez((.42, 2.30), (.36, 3.25), (.95, 4.15), (2.2, 4.15), 90)[:-1] + bez((2.2, 4.15), (4.1, 4.12), (4.6, 1.8), (4.6, 0), 90)[:-1]
path = path + [(4.6, 0)] + [(y, -z) for y, z in path[::-1]]
D = [0]
for a, b in zip(path, path[1:]): D.append(D[-1] + math.dist(a, b))
LN = D[-1]
def fr(s):
    i = min(max(bisect.bisect_right(D, s) - 1, 0), len(path) - 2); f = (s - D[i]) / max(1e-6, D[i + 1] - D[i]); a, b = path[i], path[i + 1]
    p = Vector((0, a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); q = Vector((0, b[0] - a[0], b[1] - a[1])).normalized(); nr = Vector((0, -q.z, q.y))
    if nr.y * (p.y - 2.4) + nr.z * p.z < 0: nr = -nr
    return p, q, nr
def leather():
    m = mat('Leather', '#6B2C16', .4, 0, Coat_Weight=.22, Coat_Roughness=.3, Specular_IOR_Level=.45); t = m.node_tree; N = t.nodes; L = t.links; B = N['Principled BSDF']
    u = N.new('ShaderNodeUVMap'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(u.outputs[0], sp.inputs[0])
    cr = N.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'EASE'; e = cr.color_ramp.elements; e[0].position = 0; e[0].color = lin('#7A3A20'); e[1].position = 1; e[1].color = lin('#230C07')
    k = e.new(.62); k.color = lin('#662C18'); k = e.new(.86); k.color = lin('#441A0F'); L.new(sp.outputs[0], cr.inputs[0])
    g = N.new('ShaderNodeNewGeometry'); tc = N.new('ShaderNodeTexCoord')
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.3; nz.inputs['Detail'].default_value = 7; L.new(tc.outputs['Object'], nz.inputs['Vector'])
    mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .3; mr.inputs[2].default_value = .7; mr.inputs[3].default_value = .62; mr.inputs[4].default_value = 1.15; L.new(nz.outputs[0], mr.inputs[0])
    x = N.new('ShaderNodeVectorMath'); x.operation = 'SCALE'; L.new(cr.outputs[0], x.inputs[0]); L.new(mr.outputs[0], x.inputs['Scale']); L.new(x.outputs[0], B.inputs['Base Color'])
    vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'SMOOTH_F1'; vo.inputs['Scale'].default_value = 34; n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 60; n2.inputs['Detail'].default_value = 5
    for q in (vo, n2): L.new(tc.outputs['Object'], q.inputs['Vector'])
    b1 = N.new('ShaderNodeBump'); b1.inputs['Strength'].default_value = .22; b1.inputs['Distance'].default_value = .012; L.new(vo.outputs['Distance'], b1.inputs['Height'])
    b2 = N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = .3; b2.inputs['Distance'].default_value = .006; L.new(n2.outputs[0], b2.inputs['Height']); L.new(b1.outputs[0], b2.inputs['Normal']); L.new(b2.outputs[0], B.inputs['Normal'])
    r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value = .30; r.inputs[4].default_value = .52; L.new(n2.outputs[0], r.inputs[0]); L.new(r.outputs[0], B.inputs['Roughness']); return m
LEA = leather()
HW = lambda s: 1.10 - .10 * (1 - abs(2 * s / LN - 1)) ** .7
TH = lambda s: .28 + .24 * math.exp(-(min(s, LN - s) / 1.1) ** 2)
SG = lambda s: HW(s) - .17                     # stitch line
def top(x, s):                                 # height of the outer face above the mid line
    w = HW(s); u = min(1, abs(x) / w); h = TH(s) * .5 * (1 - .10 * u * u) * (max(0, 1 - u ** 9)) ** .5
    return h - .022 * math.exp(-((abs(x) - SG(s)) / .035) ** 2)
V = []; F = []; UV = []; NS = 700; m = 88
for j in range(NS + 1):
    s = LN * j / NS; p, t, n = fr(s); w = HW(s); e_ = min(1, (min(s, LN - s) + .02) / .16); e_ = (1 - (1 - e_) ** 2) ** .5
    for q in range(m):
        a = 2 * math.pi * q / m; x = w * math.copysign(abs(math.cos(a)) ** .45, math.cos(a)); h = top(x, s) if math.sin(a) >= 0 else -TH(s) * .42 * (max(0, 1 - (abs(x) / w) ** 9)) ** .5
        v = p + n * (h * e_); V.append((x, v.y, v.z)); UV.append((min(1, max(abs(x) / w, .95 if math.sin(a) < 0 else 0, 1 - min(s, LN - s) / .30)), s))
for j in range(NS):
    for q in range(m): r_ = (q + 1) % m; F.append((j * m + q, j * m + r_, (j + 1) * m + r_, (j + 1) * m + q))
F += [tuple(range(m)), tuple(NS * m + q for q in range(m))]
o = mesh('Strap', V, F, LEA, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
ul = o.data.uv_layers.new()
for lp in o.data.loops: ul.data[lp.index].uv = UV[lp.vertex_index]
# stitches: one mesh of small thread capsules on both edges, plus the turn across each end
def cap_pts(): return [(-1, .25), (-.92, .62), (-.7, .9), (0, 1), (.7, .9), (.92, .62), (1, .25)]
V = []; F = []
def stitch(c, d, n, L_, R):
    sd = d.cross(n).normalized(); b = len(V); P = cap_pts(); m = 10
    for k, (l, r) in enumerate(P):
        for q in range(m): a = 2 * math.pi * q / m; V.append(c + d * (l * L_) + n * (math.sin(a) * r * R - abs(l) ** 3 * R * .9) + sd * (math.cos(a) * r * R))
    for k in range(len(P) - 1):
        for q in range(m): F.append((b + k * m + q, b + k * m + (q + 1) % m, b + k * m + m + (q + 1) % m, b + k * m + m + q))
def onpt(x, s): p, t, n = fr(s); return Vector((x, 0, 0)) + p + n * (top(x, s) + .012), t, n
s = .34
while s < LN - .34:
    for sx in (-1, 1): c, t, n = onpt(sx * SG(s), s); stitch(c, (t + Vector((sx * .10, 0, 0))).normalized(), n, .072, .030)
    s += .20
for s in (.30, LN - .30):
    x = -SG(s) + .06
    while x < SG(s): c, t, n = onpt(x, s); stitch(c, Vector((1, 0, 0)), n, .06, .026) if False else None; x += .17
mesh('Stitch', V, F, THR, W).data.shade_smooth()
for sz in (-1, 1): tube('Bar', [(-1.2, .55, sz * 2.55), (1.2, .55, sz * 2.55)], .07, STPOL, W)
W.rotation_euler = (math.radians(-6), 0, math.radians(-17)); W.location = (0, -.9, 6.42); W.scale = (.99,) * 3
