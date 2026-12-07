"""Ink Time poster scene. Reuses the watch model + render settings from the first poster's scene.py."""
import sys, re
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#DCE3F2', .09, 1"), ("'#C98668', .27, 1", "'#AEB9D0', .26, 1"), ("'#1A0A05'", "'#070B1E'"),
             ("'#4A1C0D', .5", "'#1733C9', .5"), ("('#3E1508', '#5E2612', 1.4)", "('#1229A6', '#1E40DC', 1.4)"), ("'#F08A45', .7", "'#FF6A52', .6"),
             ("30, .5, .03, 2, 'VORO'", "46, .28, .02, 2, 'VORO'")):
    assert a in watch, a
    watch = watch.replace(a, b)
exec(watch)

# ------------------------------------------------ materials
BG = bump(mat('Studio', '#FF6B52', .8), 60, .05, .01)
INK = mat('Ink', '#0B1FB4', .06, 0, Coat_Weight=1, Coat_Roughness=.02)
NAVY = mat('Navy', '#101A4C', .18, 0, Coat_Weight=.8, Coat_Roughness=.06)
STEEL = bump(mat('Steel', '#E3E8F2', .16, 1), 50, .03, .004)
CREAM = mat('Cream', '#FFF4DF', .25, 0, Coat_Weight=.6, Coat_Roughness=.1)
CORAL = mat('Coral', '#E8412F', .4)
COVER = bump(mat('Cover', '#1733C9', .55), 45, .25, .02)
COVER2 = bump(mat('Cover2', '#FFF1DA', .6), 45, .25, .02)
PAGE = mat('Pages', '#FBF0DA', .85)
def pages():
    t = PAGE.node_tree; n = t.nodes; co = n.new('ShaderNodeTexCoord'); w = n.new('ShaderNodeTexWave')
    w.bands_direction = 'Z'; w.inputs['Scale'].default_value = 14; w.inputs['Distortion'].default_value = .6
    t.links.new(co.outputs['Object'], w.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    e[0].color = lin('#D9C9AC'); e[1].color = lin('#FFF7E6'); e[1].position = .5
    t.links.new(w.outputs['Fac'], r.inputs[0]); t.links.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color'])
pages()
def gridmat(name, paper, line, k, lw, margin=None):
    m = mat(name, paper, .8); t = m.node_tree; n = t.nodes; L = t.links
    uv = n.new('ShaderNodeUVMap'); s = n.new('ShaderNodeSeparateXYZ'); L.new(uv.outputs[0], s.inputs[0])
    def op(o, a, b):
        q = n.new('ShaderNodeMath'); q.operation = o
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: L.new(v, q.inputs[i])
        return q.outputs[0]
    f = [op('LESS_THAN', op('FRACT', op('MULTIPLY', s.outputs[i], k), 0), lw) for i in (0, 1)]
    g = op('MAXIMUM', *f)
    def mixc(fac, a, b):
        q = n.new('ShaderNodeMix'); q.data_type = 'RGBA'; L.new(fac, q.inputs[0])
        if isinstance(a, str): q.inputs[6].default_value = lin(a)
        else: L.new(a, q.inputs[6])
        q.inputs[7].default_value = lin(b); return q.outputs[2]
    c = mixc(g, paper, line)
    if margin is not None:
        c = mixc(op('LESS_THAN', op('ABSOLUTE', op('SUBTRACT', s.outputs[0], margin), 0), .035), c, '#E8412F')
    L.new(c, n['Principled BSDF'].inputs['Base Color']); return m
GRID = gridmat('Grid', '#FFF8E8', '#A9C0EE', 2.6, .07, .55)

def rot_lathe(name, prof, m, parent=None, bw=.02):
    """lathe round z"""
    o = lathe(name, prof, m, parent, 160, bw); o.rotation_euler = (math.pi / 2, 0, 0); return o

# ------------------------------------------------ studio sweep
V = []; F = []; pr = [(-40, 0), (2.5, 0)] + [(2.5 + 5 * math.sin(a), 5 - 5 * math.cos(a)) for a in [math.pi / 2 * i / 24 for i in range(1, 25)]] + [(7.5, 40)]
for y, z in pr: V += [(-40, y, z), (40, y, z)]
F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pr) - 1)]
mesh('Studio', V, F, BG)

# ------------------------------------------------ notebooks
def box(name, sx, sy, z0, z1, m, par, bev=.04, off=(0, 0)):
    x, y = off
    v = [(x + a * sx / 2, y + b * sy / 2, z) for z in (z0, z1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    o = mesh(name, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, par, False)
    b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 4
    return o
def book(x, y, z, ang, sx, sy, h, cov, band):
    e = put('Notebook', None); e.location = (x, y, z); e.rotation_euler = (0, 0, math.radians(ang))
    box('CoverB', sx, sy, 0, .09, cov, e); box('CoverT', sx, sy, h - .09, h, cov, e)
    box('PageBlock', sx - .22, sy - .22, .08, h - .08, PAGE, e, .03)
    box('Elastic', .2, sy + .05, -.012, h + .012, band, e, .02, (sx * .38, 0))
    return e
book(.1, 1.2, 0, 4, 8.3, 6.0, .70, COVER, CORAL)
book(0, 1.25, .70, -6, 7.2, 5.3, .64, COVER2, mat('ElasticBlue', '#1733C9', .6))

# ------------------------------------------------ ink bottle
bx, by = 3.75, -2.0
B = put('Bottle', None); B.location = (bx, by, 0)
gm = mat('BottleGlass', '#FFFFFF', .0, 0, Transmission_Weight=1, IOR=1.45)
rot_lathe('Glass', [(0, .0), (.92, 0), (1.0, .08), (1.0, 1.12), (.9, 1.36), (.5, 1.5), (.46, 1.56), (.46, 1.86), (.54, 1.88), (.54, 1.98), (.42, 1.98), (.38, 1.86), (.38, 1.52), (.84, 1.3), (.9, 1.1), (.9, .16), (0, .14)], gm, B, .03)
rot_lathe('InkBody', [(0, .15), (.895, .165), (.895, .95), (.0, .95)], mat('InkIn', '#0B1FB4', .1), B, 0)

# bottle cap lying on floor
cp = rot_lathe('Cap', [(0, .62), (.5, .62), (.58, .54), (.58, 0), (.48, 0), (.48, .5), (0, .5)], NAVY, None, .03)
cp.location = (1.9, -3.3, .58); cp.rotation_euler = (0, 0, math.radians(35))

# ------------------------------------------------ flying ink ribbon
def cat(P, n=40):
    out = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = (Vector(P[max(0, min(len(P) - 1, i + k))]) for k in (-1, 0, 1, 2))
        for q in range(n):
            t = q / n
            out.append(.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    return out + [Vector(P[-1])]
TIP = Vector((3.45, -.4, 8.25))
KP = [(bx, by, .9), (bx, by, 2.0), (bx + .03, by - .15, 2.75), (3.35, -2.75, 3.3), (2.0, -3.1, 2.75), (-.4, -3.1, 2.15), (-2.5, -2.4, 2.75), (-3.95, -.8, 4.4),
      (-4.25, .9, 6.6), (-3.2, 2.2, 8.6), (-1.2, 2.5, 9.75), (1.0, 1.9, 9.75), (2.5, .7, 9.1), (3.2, -.1, 8.55), tuple(TIP)]
P = cat(KP); N = len(P)
from mathutils import noise
FR = []; a_ = None
for i, p in enumerate(P):
    t = (P[min(i + 1, N - 1)] - P[max(i - 1, 0)]).normalized()
    a = t.cross(Vector((0, -1, .2))).normalized() if a_ is None else (a_ - t * a_.dot(t)).normalized()
    a_ = a; FR.append((a, t.cross(a)))
V = []; F = []; ns = 28
def tube(rf, of, i0, i1):
    b0 = len(V); k = 0
    for i in range(i0, i1):
        a, b = FR[i]; u = i / (N - 1); w = (i - i0) / (i1 - i0 - 1); r = rf(u, w); ox, oy = of(u, w); c0 = P[i] + a * ox + b * oy; tw = 5 * u
        for q in range(ns):
            th = 2 * math.pi * q / ns; c, s_ = r * math.cos(th), r * .62 * math.sin(th)
            v = c0 + a * (c * math.cos(tw) - s_ * math.sin(tw)) + b * (c * math.sin(tw) + s_ * math.cos(tw))
            if u > .1 and u < .93:
                n_ = noise.noise(v * 1.1 + Vector((3, 1, 7))) * .9 + noise.noise(v * 2.4) * .45
                v = c0 + (v - c0) * max(.6, 1 + .75 * n_)
            V.append(v)
        k += 1
    for i in range(k - 1):
        for q in range(ns):
            z = (q + 1) % ns; F.append((b0 + i * ns + q, b0 + i * ns + z, b0 + (i + 1) * ns + z, b0 + (i + 1) * ns + q))
    F.append(tuple(b0 + q for q in range(ns))[::-1]); F.append(tuple(b0 + (k - 1) * ns + q for q in range(ns)))
tube(lambda u, w: .30 if u < .05 else max(.035, .27 * (1 - u) ** .8 * (1 + .28 * math.sin(u * 23)) + .02), lambda u, w: (0, 0), 0, N)
random.seed(21)
for k in range(9):
    st = random.uniform(.12, .72); ln_ = random.uniform(.12, .24); i0 = int(N * st); i1 = int(N * min(st + ln_, .95))
    ph = random.uniform(0, 6.28); am = random.uniform(.28, .55); rr = random.uniform(.06, .09); turn = random.uniform(1.5, 3.5)
    free = k % 3 == 0
    env = (lambda w: math.sin(math.pi * w / 2) ** 1.2) if free else (lambda w: math.sin(math.pi * w))
    tube(lambda u, w, rr=rr, free=free: rr * ((1 - .6 * w) if free else (1.35 - .6 * math.sin(math.pi * w))),
         lambda u, w, ph=ph, am=am, turn=turn, env=env: (am * env(w) * math.cos(ph + turn * w), am * env(w) * math.sin(ph + turn * w)), i0, i1)
ribbon = mesh('InkRibbon', V, F, INK)
rm = ribbon.modifiers.new('r', 'REMESH'); rm.mode = 'VOXEL'; rm.voxel_size = .011; rm.use_smooth_shade = True
sm = ribbon.modifiers.new('sm', 'SMOOTH'); sm.factor = .6; sm.iterations = 10
# metaball style droplets that have broken away
dm = ball(INK)
for _ in range(64):
    i = random.randrange(int(N * .1), int(N * .97)); p = P[i]
    o = put('InkDrop', dm); r = random.choice((.03, .04, .05, .07, .1)) * random.uniform(.7, 1.25)
    d_ = Vector((random.gauss(0, 1), random.gauss(0, .6), random.gauss(0, 1))).normalized() * random.uniform(.35, .85)
    q = p + d_
    if math.hypot(q.x, q.z - 5.4) < 2.95 and q.y < 1: q.y = 3.2
    o.location = q; o.scale = (r, r, r * random.uniform(1, 1.5)); o.rotation_euler = [random.uniform(0, 3) for _ in range(3)]
# small puddle by the bottle
for (x, y, r) in ((2.9, -2.55, .42), (3.2, -2.75, .25), (2.45, -2.4, .1), (2.2, -2.75, .06)):
    o = put('Puddle', dm); o.location = (x, y, 0); o.scale = (r * 1.2, r * .8, .05)

# ------------------------------------------------ fountain pen
from mathutils import Euler
NROT = 5.4
E = put('FountainPen', None); E.scale = (.9,) * 3; E.location = TIP
E.rotation_euler = (Vector((.27, -.2, .9)).normalized().to_track_quat('Z', 'Y') @ Euler((0, 0, NROT)).to_quaternion()).to_euler()
rot_lathe('Section', [(0, 1.2), (.20, 1.15), (.235, 1.2), (.22, 1.4), (.25, 1.75), (.29, 1.85)], NAVY, E)
rot_lathe('Collar', [(.29, 1.84), (.315, 1.86), (.315, 1.98), (.30, 2.0)], STEEL, E)
rot_lathe('Barrel', [(.30, 1.99), (.335, 2.02), (.36, 2.6), (.355, 3.6), (.31, 4.35), (.22, 4.6), (0, 4.66)], CREAM, E)
rot_lathe('BarrelRing', [(.36, 3.5), (.373, 3.52), (.373, 3.64), (.36, 3.66)], STEEL, E)
V = []; F = []; nu, nv = 40, 24
for i in range(nu + 1):
    u = i / nu; z = 1.35 * u; w = .02 + .20 * math.sin(min(1, u / .62) * math.pi / 2) ** 1.25
    if u > .62: w -= .035 * math.sin((u - .62) / .38 * math.pi / 2)
    for j in range(nv + 1):
        a = (j / nv * 2 - 1) * 1.2
        V.append((w * math.sin(a) / math.sin(1.2), -.21 * (math.cos(a) - .36) * (w / .22) - .03, z))
for i in range(nu):
    for j in range(nv):
        a = i * (nv + 1) + j; F.append((a, a + 1, a + nv + 2, a + nv + 1))
nb = mesh('Nib', V, F, STEEL, E); so = nb.modifiers.new('s', 'SOLIDIFY'); so.thickness = .02
sl = mesh('NibSlit', [(-.006, -.10, .2), (.006, -.10, .2), (.008, -.178, .8), (-.008, -.178, .8)], [(0, 1, 2, 3)], NAVY, E)
sl.location = (0, -.0, 0)
bh = put('BreatherHole', ball(NAVY), E); bh.location = (0, -.168, .84); bh.scale = (.045, .03, .045)
o = put('NibInk', ball(INK)); o.location = TIP; o.scale = (.075, .075, .075)

# ------------------------------------------------ flying notebook sheets
def sheet(loc, rot, sx, sy, bend, tw):
    V = []; F = []; U = []; n = 30
    for i in range(n + 1):
        for j in range(n + 1):
            u, v = i / n * 2 - 1, j / n * 2 - 1
            V.append((u * sx / 2, v * sy / 2, bend * u * u + tw * u * v + .14 * math.sin(v * 2.4 + u)))
            U.append((i / n * sx, j / n * sy))
    for i in range(n):
        for j in range(n):
            a = i * (n + 1) + j; F.append((a, a + n + 1, a + n + 2, a + 1))
    o = mesh('Sheet', V, F, GRID); l = o.data.uv_layers.new(name='UVMap')
    for lp in o.data.loops: l.data[lp.index].uv = U[lp.vertex_index]
    so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .012
    o.location = loc; o.rotation_euler = [math.radians(a) for a in rot]
sheet((-5.4, 4.2, 9.4), (78, 14, 22), 2.3, 3.0, .45, .25)
sheet((5.6, 4.6, 5.9), (82, -18, -24), 2.4, 3.1, -.5, .3)
sheet((-5.3, 1.5, 3.2), (62, 25, 35), 2.0, 2.6, .5, -.3)
sheet((-3.3, -3.4, .03), (0, 0, 24), 2.9, 3.7, .0, .02)

# ------------------------------------------------ crumpled paper balls
def crumple(loc, r, seed):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=r, location=loc); o = bpy.context.object
    from mathutils import noise
    for v in o.data.vertices:
        p = v.co / r; k = 0
        for f, am in ((1.6, .3), (3.4, .2), (7, .08)):
            k += am * abs(noise.noise(p * f + Vector((seed, seed * 2, 0))))
        v.co *= 1.12 - k * 1.3
    l = o.data.uv_layers.new(name='UVMap') if not o.data.uv_layers else o.data.uv_layers[0]
    l.name = 'UVMap'
    for lp in o.data.loops:
        c = o.data.vertices[lp.vertex_index].co; l.data[lp.index].uv = (c.x + c.y * .5, c.z + c.y * .4)
    o.data.materials.append(gridmat('GridBall%d' % seed, '#FFF8E8', '#A9C0EE', 3.2, .07))
crumple((-4.35, -1.55, .55), .68, 3)

# ------------------------------------------------ light
i0 = SRC.index(M + 'light'); i1 = SRC.index("lf = mat('Gobo'")
fn = SRC[i0:i1]; fn = fn[:fn.index('area((-9')]
exec(fn)
area((-9, -7, 13), (0, 1, 4), 4, 2900, (1, .96, .9))
area((9.5, -4, 8), (0, 0, 5), 1.4, 620, (.85, .92, 1), 9)
area((-8, -1, 4), (0, 0, 4.5), .8, 300, (1, .95, .9), 8)
area((0, -12, 15), (0, 0, 3), 7, 480, (1, 1, 1))
area((0, 3, 14), (0, 6, 6), 4, 500, (1, .9, .85))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .45, .45, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .4
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = 1.5').replace('max_bounces = 10', 'max_bounces = 14').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.72))'))
