"""Street Neon Sign poster: late-night chai stall, neon on brick. Watch head from the first poster, bespoke sailcloth strap."""
import sys
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#8E96A6', .16, 1"), ("'#C98668', .27, 1", "'#6A7280', .3, 1"), ("'#1A0A05'", "'#030304'")):
    assert a in watch, a
    watch = watch.replace(a, b)
i0, i1 = watch.index("path = bez((.62"), watch.index("W.rotation_euler")
exec(watch[:i0]); STRAP_OLD = watch[i0:i1]
OLD = open(r'D:\Watch Face Design\Posters\04. Chalk & Slate\set.py', encoding='utf8').read()
exec(OLD[OLD.index('def box'):OLD.index('def chm')])
import bmesh, colorsys
TD = sys.argv[4]
def emit(name, col, k): return mat(name, col, .4, Emission_Color=lin(col), Emission_Strength=k)
def tube(name, pts, r, m, par=None, cyc=False):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 5; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1); s.use_cyclic_u = cyc
    for i, p in enumerate(pts): s.points[i].co = (*p, 1)
    c.materials.append(m); return put(name, c, par)
def up(o, loc, sc=1):
    o.rotation_euler = (math.pi / 2, 0, 0); o.location = loc; o.scale = (sc,) * 3; return o

# ------------------------------------------------ bespoke strap: padded sailcloth centre, leather border, two-tone saddle stitch
SAIL = mat('Sailcloth', '#15161B', .55, Coat_Weight=.35, Coat_Roughness=.35)
t = SAIL.node_tree; b = t.nodes['Principled BSDF']; im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(TD + '/twill.png'); im.image.colorspace_settings.name = 'Non-Color'
u_ = t.nodes.new('ShaderNodeBump'); u_.inputs['Strength'].default_value = .9; u_.inputs['Distance'].default_value = .018; t.links.new(im.outputs[0], u_.inputs['Height']); t.links.new(u_.outputs[0], b.inputs['Normal'])
rp = t.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = lin('#020203'); rp.color_ramp.elements[1].color = lin('#3A3E4A'); t.links.new(im.outputs[0], rp.inputs[0]); t.links.new(rp.outputs[0], b.inputs['Base Color'])
LEA = bump(bump(mat('BlackLeather', '#1B1A1F', .36, Coat_Weight=.4, Coat_Roughness=.22), 46, .3, .02, 2, 'VORO'), 12, .15, .03)
EDGE = mat('EdgePaint', '#0A0A0C', .18, Coat_Weight=1, Coat_Roughness=.06)
THP = mat('ThreadPink', '#FF2E9A', .55, Emission_Color=lin('#FF1F8F'), Emission_Strength=.35)
THC = mat('ThreadCyan', '#19D8FF', .55, Emission_Color=lin('#00C4F5'), Emission_Strength=.3)
path = bez((.62, 2.16), (.55, 3.0), (1.0, 3.75), (2.2, 3.72), 60)[:-1] + bez((2.2, 3.72), (4.3, 3.68), (4.9, 1.6), (4.85, 0), 60)[:-1]
path = path + [(y, -z) for y, z in path[::-1]]
wd = lambda u: 2.22 - .46 * (1 - abs(2 * u - 1))
tk = lambda u: .30 - .06 * (1 - abs(2 * u - 1))
pad = lambda u: .19 * (.35 + .65 * abs(2 * u - 1))
BOR = .30
def section(u):
    w = wd(u) / 2; h = tk(u) / 2; p = pad(u); c = w - BOR; out = []
    for x, z, k in [(-w + .02, -h, 0), (-w, -h + .05, 2), (-w, h - .05, 2), (-w + .04, h, 2), (-c - .13, h + .004, 0), (-c - .06, h - .012, 0), (-c, h - .02, 0)]: out.append((x, z, k))
    for q in range(1, 24):
        s = q / 24 * 2 - 1; out.append((c * s, h - .02 + p * (1 - abs(s) ** 5), 1))
    for x, z, k in [(c, h - .02, 1), (c + .06, h - .012, 0), (c + .13, h + .004, 0), (w - .04, h, 0), (w, h - .05, 2), (w, -h + .05, 2), (w - .02, -h, 2)]: out.append((x, z, k))
    return out
d = [0]
for a, b in zip(path, path[1:]): d.append(d[-1] + math.dist(a, b))
LN = d[-1]; N = len(path); V = []; F = []; K_ = []; UVS = []
def frame(i):
    a = path[max(i - 1, 0)]; b = path[min(i + 1, N - 1)]; tv = Vector((b[0] - a[0], b[1] - a[1])).normalized(); nr = Vector((-tv.y, tv.x))
    y, z = path[i]; sg = 1 if nr.x * (y - 2.4) + nr.y * z > 0 else -1
    return tv, nr * sg
for i in range(N):
    tv, nr = frame(i)
    for x, h, k in section(d[i] / LN):
        V.append((x, path[i][0] + nr.x * h, path[i][1] + nr.y * h)); UVS.append((x * 2.0, d[i] * 2.0))
        if i == 0: K_.append(k)
R_ = len(K_)
for i in range(N - 1):
    for q in range(R_):
        p = (q + 1) % R_; F.append((i * R_ + q, i * R_ + p, (i + 1) * R_ + p, (i + 1) * R_ + q))
o = mesh('Strap', V, F, LEA, W); o.data.materials.append(SAIL); o.data.materials.append(EDGE)
uv = o.data.uv_layers.new()
for lp in o.data.loops: uv.data[lp.index].uv = UVS[lp.vertex_index]
for f_, pl in enumerate(o.data.polygons):
    q = f_ % R_; pl.material_index = 1 if K_[q] == 1 or (K_[q] == 0 and K_[(q + 1) % R_] == 1) else K_[q]
bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
me = {-1: ball(THP), 1: ball(THC)}; s = .16
while s < LN - .16:
    i = min(max(j for j in range(N) if d[j] <= s), N - 2); f = (s - d[i]) / (d[i + 1] - d[i])
    y = path[i][0] + (path[i + 1][0] - path[i][0]) * f; z = path[i][1] + (path[i + 1][1] - path[i][1]) * f; tv, nr = frame(i); h = tk(s / LN) / 2
    for sx in (-1, 1):
        o = put('Stitch', me[sx], W); o.location = (sx * (wd(s / LN) / 2 - .15), y + nr.x * h, z + nr.y * h); o.scale = (.03, .026, .064)
        o.rotation_euler = (math.atan2(tv.y, tv.x) - math.pi / 2, 0, sx * .0); o.rotation_euler.rotate_axis('Y', sx * .22)
    s += .152
# black spring-bar end caps on the lugs
for sz in (-1, 1):
    for sx in (-1, 1):
        m_ = lathe('LugScrew', [(0, .05), (.07, .05), (.085, .035), (.085, 0)], COPPER, W, 48, .006); m_.location = (sx * 1.49, .5, 2.3 * sz); m_.rotation_euler = (0, 0, -sx * math.pi / 2)
W.rotation_euler = (math.radians(-7), 0, math.radians(-13)); W.location = (0, -.9, 5.4); W.scale = (1.06,) * 3

# ------------------------------------------------ brick wall
WALL = 5.6; MORT = bump(mat('Mortar', '#2A2326', .95), 14, .5, .05)
mesh('Mortar', [(-30, WALL + .1, -5), (30, WALL + .1, -5), (30, WALL + .1, 30), (-30, WALL + .1, 30)], [(0, 1, 2, 3)], MORT)
BRK = bump(bump(mat('Brick', '#5A2A26', .78), 9, .55, .05, 8), 40, .35, .02)
t = BRK.node_tree; b = t.nodes['Principled BSDF']; inf = t.nodes.new('ShaderNodeObjectInfo'); rp = t.nodes.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements
e[0].color = lin('#2A1A1E'); e[1].color = lin('#6A3F38'); x_ = e.new(.5); x_.color = lin('#492A2A'); t.links.new(inf.outputs['Random'], rp.inputs[0]); t.links.new(rp.outputs[0], b.inputs['Base Color'])
BM = []
for k in range(5):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(1.02, .36, .335), verts=bm.verts)
    for v in bm.verts: v.co += Vector([random.uniform(-.012, .012) for _ in range(3)])
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=.035, segments=3, affect='EDGES'); me_ = bpy.data.meshes.new('Brk'); bm.to_mesh(me_); bm.free(); me_.materials.append(BRK); me_.shade_smooth(); BM.append(me_)
for r in range(54):
    for c in range(18):
        o = put('Brick', random.choice(BM)); o.location = (-9 + c * 1.06 + (.53 if r % 2 else 0), WALL + random.uniform(-.03, .03), -.6 + r * .375); o.rotation_euler = (0, 0, random.choice((0, math.pi)))

# ------------------------------------------------ neon signs on the wall
PINK, CYAN, AMB = emit('NPink', '#FF0060', 2.1), emit('NCyan', '#00B8FF', 2.0), emit('NAmber', '#FF7400', 2.0)
BLK = mat('Blk', '#0B0C0E', .35); CHR = mat('Clip', '#8A919C', .2, 1)
YN = WALL - .55
def neon(pts, m, cyc=False, r=.072, clips=2):
    P = [(x, YN, z) for x, z in pts]; tube('Neon', P, r, m, None, cyc)
    if not cyc:
        for p, q in ((P[0], P[1]), (P[-1], P[-2])):
            v = (Vector(p) - Vector(q)).normalized(); tube('Cap', [Vector(p) - v * .06, Vector(p) + v * .14], r * 1.25, BLK); tube('Lead', [Vector(p) + v * .12, Vector(p) + v * .16 + Vector((0, .4, 0)), Vector(p) + v * .1 + Vector((0, .6, -.2))], .022, BLK)
    for k in range(clips):
        p = P[int(len(P) * (k + .5) / clips)]; tube('Post', [(p[0], YN + r * .6, p[2]), (p[0], WALL, p[2])], .035, CHR); tube('Saddle', [(p[0] - .06, YN + r * .9, p[2]), (p[0] + .06, YN + r * .9, p[2])], .045, CHR)
def smooth(cp, n=14):
    out = []; m_ = len(cp)
    for i in range(m_ - 1):
        p0, p1, p2, p3 = cp[max(i - 1, 0)], cp[i], cp[i + 1], cp[min(i + 2, m_ - 1)]
        for q in range(n):
            t_ = q / n; out.append(tuple(.5 * (2 * b_ + (c_ - a_) * t_ + (2 * a_ - 5 * b_ + 4 * c_ - d_) * t_ * t_ + (3 * b_ - a_ - 3 * c_ + d_) * t_ ** 3) for a_, b_, c_, d_ in zip(p0, p1, p2, p3)))
    return out + [cp[-1]]
def rnd(cp, r=.16):  # rounded polyline
    out = [cp[0]]
    for a, b_, c in zip(cp, cp[1:], cp[2:]):
        a, b_, c = map(Vector, (a, b_, c)); p = b_ + (a - b_).normalized() * r; q = b_ + (c - b_).normalized() * r
        out += [tuple(p * (1 - t_) ** 2 + b_ * 2 * t_ * (1 - t_) + q * t_ * t_) for t_ in [k / 8 for k in range(9)]]
    return out + [cp[-1]]
def seg(cp, n=16):
    out = []
    for a, b_ in zip(cp, cp[1:]): out += [tuple(x + (y - x) * k / n for x, y in zip(a, b_)) for k in range(n)]
    return out + [cp[-1]]
# cutting chai, left
CX, CZ = -4.75, 7.75
neon(rnd([(CX - .12, CZ + 1.0), (CX - 1.0, CZ + 1.0), (CX - .72, CZ - 1.0), (CX + .72, CZ - 1.0), (CX + 1.0, CZ + 1.0), (CX + .2, CZ + 1.0)]), AMB, clips=3)
neon(seg([(CX - .68, CZ + .42), (CX + .68, CZ + .42)]), AMB, clips=1, r=.055)
for dx in (-.28, .28): neon(smooth([(CX + dx - .05, CZ + 1.36), (CX + dx - .2, CZ + 1.66), (CX + dx + .12, CZ + 1.95), (CX + dx - .04, CZ + 2.28)]), PINK, clips=1, r=.06)
neon(seg([(CX - 1.25, CZ - 1.42), (CX + 1.25, CZ - 1.42)]), PINK, clips=2)
# climbing footprints, right
def foot(cx, cz, sc, a, m, mir):
    ca, sa = math.cos(a), math.sin(a)
    def T(L_): return [(cx + (x * mir * ca + z * sa) * sc, cz + (-x * mir * sa + z * ca) * sc) for x, z in L_]
    neon(smooth(T([(-.18, -.28), (-.30, .15), (-.26, .62), (.0, .86), (.27, .62), (.30, .15), (.16, -.28)])), m, clips=1, r=.066)
    neon(smooth(T([(-.15, -.50), (-.14, -.82), (.0, -.94), (.15, -.82), (.15, -.50)])), m, clips=1, r=.066)
foot(4.15, 6.55, .98, .16, CYAN, -1); foot(5.2, 7.75, .98, .16, CYAN, 1); foot(4.45, 9.05, .98, .16, CYAN, -1)
# conduit and cables
box('Transformer', (.95, .5, .62), BLK, (-5.9, WALL - .35, 4.9), None, .06)
tube('Cable', smooth([(-5.7, WALL - .3, 5.2), (-5.9, WALL - .25, 5.9), (CX - 1.1, WALL - .25, 6.5), (CX - .9, WALL - .22, 7.2)]), .04, BLK)
tube('Conduit', [(6.35, WALL - .3, -1), (6.35, WALL - .3, 20)], .11, mat('Cond', '#3A3F48', .35, .8))
for z in (3.2, 6.6, 10): box('Strap', (.5, .12, .14), BLK, (6.35, WALL - .28, z), None, .02)

# ------------------------------------------------ steel counter with rain drops
STL = bump(mat('Steel', '#9AA0AA', .24, 1), 3, .04, .05, 5, rough=(.10, .34))
mesh('Counter', [(-30, -16, 0), (30, -16, 0), (30, 4.3, 0), (-30, 4.3, 0)], [(0, 1, 2, 3)], STL)
box('CounterBack', (40, .3, .5), STL, (0, 4.45, .1), None, .1)
WTR = ball(mat('Water', '#FFFFFF', 0, 0, Transmission_Weight=1, IOR=1.33))
for _ in range(420):
    o = put('Drop', WTR); s = random.uniform(.025, .10) * (1 if random.random() < .85 else 1.5); o.location = (random.uniform(-6, 6), random.uniform(-6.5, 3.5), 0); o.scale = (s * random.uniform(.85, 1.3), s, s * .42)

# ------------------------------------------------ pedestal with neon bands
STONE2 = bump(mat('BlackStone', '#0D0D11', .16, Coat_Weight=.8, Coat_Roughness=.05), 8, .05, .02, colvar=('#08080B', '#1D1C24', 2.5))
def ring(r, z, m, w_=.07): tube('RingN', [(r * math.cos(a), 1.1 + r * math.sin(a), z) for a in [2 * math.pi * k / 160 for k in range(160)]], w_, m, None, True)
up(lathe('P0', [(0, .5), (3.5, .5), (3.5, 0)], STONE2, bw=.06), (0, 1.1, 0)); up(lathe('P1', [(0, 1.4), (2.95, 1.4), (2.95, .5)], STONE2, bw=.06), (0, 1.1, 0))
ring(3.0, .56, CYAN, .05); ring(3.56, .07, AMB, .045)

# ------------------------------------------------ chai stall props
GLS = mat('Glass', '#FFFFFF', 0, 0, Transmission_Weight=1, IOR=1.06, Specular_IOR_Level=1); TEA = mat('Tea', '#8F4E22', .2, 0, Coat_Weight=.6, Subsurface_Weight=.6, Subsurface_Scale=.3, Emission_Color=lin('#A85A22'), Emission_Strength=.12); FOAM = bump(mat('Foam', '#E2B27A', .6), 30, .4, .02)
t = GLS.node_tree; n_ = t.nodes; out_ = [k for k in n_ if k.type == 'OUTPUT_MATERIAL'][0]; tr = n_.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.93, .95, .95, 1); gl = n_.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .03; lw = n_.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .28; mx = n_.new('ShaderNodeMixShader')
t.links.new(lw.outputs['Facing'], mx.inputs[0]); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(gl.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], out_.inputs[0])
def chai(x, y, sc=1, zz=0):
    e = put('Chai', None); e.location = (x, y, zz); e.scale = (sc,) * 3
    n = 96; pr = [(0, .0), (.44, .0), (.47, .04), (.50, .35), (.53, .62), (.58, .72), (.60, 1.1), (.66, 1.45), (.63, 1.45), (.57, 1.1), (.545, .74), (.50, .64), (.46, .36), (.43, .12), (0, .10)]
    V = []; F = []; k = len(pr)
    for i in range(n):
        a = 2 * math.pi * i / n
        for j, (r, z) in enumerate(pr):
            rr = r * (1 + (.035 * abs(math.cos(6 * a)) if 2 <= j <= 4 else 0)); V.append((rr * math.cos(a), rr * math.sin(a), z))
    for i in range(n):
        j = (i + 1) % n
        for q in range(k - 1): F.append((i * k + q, j * k + q, j * k + q + 1, i * k + q + 1))
    mesh('CGlass', V, F, GLS, e)
    up(lathe('CTea', [(0, 1.27), (.60, 1.27), (.565, 1.08), (.54, .74), (.495, .64), (.455, .36), (.425, .13), (0, .13)], TEA, e, 96, 0), (0, 0, 0)); up(lathe('CFoam', [(0, 1.275), (.53, 1.275), (.605, 1.29)], FOAM, e, 96, 0), (0, 0, 0))
chai(-4.1, -.9, 1.02); chai(-3.05, -2.3, 1.02)
ALU = bump(bump(mat('Alu', '#C9CDD4', .2, 1), 7, .12, .06, 2), 60, .05, .01, rough=(.16, .34))
KX, KY = 4.3, -.2; e = put('Kettle', None); e.location = (KX, KY, 0); e.scale = (1.12,) * 3; e.rotation_euler = (0, 0, math.radians(28))
up(lathe('KBody', [(0, 0), (1.0, 0), (1.1, .06), (1.2, .4), (1.18, .8), (1.02, 1.25), (.78, 1.6), (.62, 1.78), (.62, 1.9), (.56, 1.9), (.56, 1.8), (0, 1.8)], ALU, e, 160, .02), (0, 0, 0))
up(lathe('KLid', [(.64, 1.9), (.64, 1.96), (.5, 2.08), (.2, 2.18), (.1, 2.2), (.09, 2.28), (.17, 2.34), (.19, 2.42), (.12, 2.5), (0, 2.52)], ALU, e, 96, .01), (0, 0, 0))
sp = bez((-1.05, 0, .75), (-1.75, 0, .8), (-1.5, 0, 1.55), (-2.1, 0, 1.85), 24); V = []; F = []
for i, p in enumerate(sp):
    q = Vector(sp[min(i + 1, 24)]) - Vector(sp[max(i - 1, 0)]); q.normalize(); nn = Vector((-q.z, 0, q.x)); r = .30 - .17 * (i / 24) ** .8
    for k in range(32): a = 2 * math.pi * k / 32; V.append(Vector(p) + nn * r * math.cos(a) + Vector((0, 1, 0)) * r * math.sin(a))
for i in range(24):
    for k in range(32): j = (k + 1) % 32; F.append((i * 32 + k, i * 32 + j, i * 32 + 32 + j, i * 32 + 32 + k))
mesh('Spout', V, F, ALU, e)
hp = smooth([(-.72, 0, 1.7), (-.95, 0, 2.5), (-.6, 0, 3.1), (0, 0, 3.28), (.6, 0, 3.1), (.95, 0, 2.5), (.72, 0, 1.7)]); tube('Handle', hp, .055, ALU, e); tube('Grip', hp[26:-26], .13, mat('Bake', '#15100E', .3, Coat_Weight=.6), e)
for sx in (-.72, .72): box('Lug', (.16, .22, .26), ALU, (sx, 0, 1.66), e, .03)

# ------------------------------------------------ steam
def steam(x, y, z, h, w, dn):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + h / 2)); o = bpy.context.object; o.scale = (w, w, h)
    m = bpy.data.materials.new('Steam'); m.use_nodes = True; t = m.node_tree; n = t.nodes; L = t.links; n.clear(); out = n.new('ShaderNodeOutputMaterial'); v = n.new('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value = (.9, .9, .95, 1); v.inputs['Anisotropy'].default_value = .2
    c = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.6, 2.6, 1.6); mp.inputs['Location'].default_value = (x, y, 0); L.new(c.outputs['Object'], mp.inputs[0])
    q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 1.5; q.inputs['Detail'].default_value = 4; q.inputs['Distortion'].default_value = 1.6; L.new(mp.outputs[0], q.inputs['Vector'])
    r = n.new('ShaderNodeMapRange'); r.inputs[1].default_value = .5; r.inputs[2].default_value = .72; L.new(q.outputs[0], r.inputs[0])
    s = n.new('ShaderNodeSeparateXYZ'); L.new(c.outputs['Object'], s.inputs[0])
    def mth(op, a, b=None):
        k = n.new('ShaderNodeMath'); k.operation = op
        for i, w_ in enumerate((a, b)):
            if w_ is None: continue
            if isinstance(w_, (int, float)): k.inputs[i].default_value = w_
            else: L.new(w_, k.inputs[i])
        return k.outputs[0]
    rad = mth('SQRT', mth('ADD', mth('POWER', s.outputs[0], 2), mth('POWER', s.outputs[1], 2))); f = mth('MAXIMUM', mth('SUBTRACT', 1, mth('MULTIPLY', rad, 2.1)), 0)
    zf = mth('MAXIMUM', mth('SUBTRACT', .5, s.outputs[2]), 0); L.new(mth('MULTIPLY', mth('MULTIPLY', mth('MULTIPLY', r.outputs[0], f), zf), dn), v.inputs['Density']); L.new(v.outputs[0], out.inputs[1]); o.data.materials.append(m); o.visible_shadow = False
steam(-4.1, -.9, 1.5, 2.6, 1.2, 2.2); steam(-3.05, -2.3, 1.5, 2.2, 1.1, 2.0); steam(2.35, -1.2, 2.1, 2.0, .9, 1.6)

# ------------------------------------------------ light
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
area((0, 3.6, 13.6), (0, 5.6, 11.9), 7, 150, (1, .12, .5), 1.0); area((0, 3.6, 8.6), (0, 5.6, 11.0), 6, 60, (1, .5, .12), .6)
area((-7, 1.5, 7), (0, -.5, 5.2), 2.2, 900, (1, .12, .52), 8); area((7.2, 1.0, 7), (0, -.5, 5.2), 2.2, 900, (.05, .66, 1), 8)
area((-6, -8, 10), (0, 0, 5), 3, 420, (1, .82, .9)); area((8, -6, 8), (0, 0, 5), 1.2, 260, (.7, .88, 1), 8); area((0, -12, 12), (0, 0, 3), 6, 330, (.95, .92, 1))
area((1.5, -8, 2.2), (0, -1.5, 2.4), 2.2, 130, (.9, .9, 1)); area((-5, -7, 5), (-3.6, -1.6, .8), 2, 80, (1, .75, .5))
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.10, .07, .16, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .4
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .7').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))'))
