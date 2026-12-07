import bpy, math, random, sys, json
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
OUT = sys.argv[1]; PCT = int(sys.argv[2]); SPP = int(sys.argv[3])
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection

# ---------------------------------------------------------------- materials
def lin(h):
    h = h.lstrip('#')
    f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (1,)

def mat(name, col, rough=.5, metal=0, **k):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    for a, v in k.items():
        b.inputs[a.replace('_', ' ')].default_value = v
    return m

def bump(m, scale, strength, dist=.02, detail=6, kind='NOISE', rough=None, colvar=None):
    t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    co = n.new('ShaderNodeTexCoord')
    if kind == 'NOISE':
        x = n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = scale
        x.inputs['Detail'].default_value = detail; o = x.outputs['Fac']
    else:
        x = n.new('ShaderNodeTexVoronoi'); x.inputs['Scale'].default_value = scale
        x.feature = 'SMOOTH_F1'; o = x.outputs['Distance']
    L.new(co.outputs['Object'], x.inputs['Vector'])
    u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = strength
    u.inputs['Distance'].default_value = dist
    L.new(o, u.inputs['Height'])
    prev = b.inputs['Normal'].links
    if prev:
        L.new(prev[0].from_socket, u.inputs['Normal'])
    L.new(u.outputs[0], b.inputs['Normal'])
    if rough:
        r = n.new('ShaderNodeMapRange')
        r.inputs[3].default_value, r.inputs[4].default_value = rough
        L.new(o, r.inputs[0]); L.new(r.outputs[0], b.inputs['Roughness'])
    if colvar:
        z = n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = colvar[2]
        z.inputs['Detail'].default_value = 8; L.new(co.outputs['Object'], z.inputs['Vector'])
        r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
        e[0].color = lin(colvar[0]); e[1].color = lin(colvar[1]); e[0].position = .3; e[1].position = .7
        L.new(z.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])
    return m

PLASTER = bump(bump(mat('Plaster', '#DDB393', .85), 1.3, .35, .25, 5, colvar=('#CFA07D', '#E6C3A6', .3)), 26, .22, .03)
STONE = bump(mat('Stone', '#EFE3D6', .6), 40, .12, .02, colvar=('#E4D3C2', '#F5ECE2', .8))
COPPER = mat('CopperPol', '#D99B7C', .1, 1)
COPBR = bump(mat('CopperBrushed', '#C98668', .27, 1), 60, .05, .005, 3, rough=(.2, .36))
DARK = mat('DarkRing', '#1A0A05', .22, .5)
LEATHER = bump(bump(mat('Leather', '#4A1C0D', .5, Coat_Weight=.15, Coat_Roughness=.4), 30, .5, .03, 2, 'VORO'),
               9, .25, .04, colvar=('#3E1508', '#5E2612', 1.4))
THREAD = mat('Thread', '#F08A45', .7)
STAIN = bump(mat('HennaDark', '#3A1207', .42, Coat_Weight=.25, Coat_Roughness=.3), 30, .25, .03)
FRESH = bump(mat('HennaFresh', '#E8651C', .2, Coat_Weight=.8, Coat_Roughness=.08), 20, .15, .03)
PENCIL = mat('Pencil', '#A9613F', .9)
FOIL = bump(mat('Cone', '#FBEFE4', .22, 0, Coat_Weight=.7, Coat_Roughness=.08), 3, .25, .1)
CONEH = mat('ConeHenna', '#B4481A', .2, Coat_Weight=.9, Coat_Roughness=.05)
BAND = mat('ConeBand', '#E8651C', .35)

# ---------------------------------------------------------------- mesh helpers
def mesh(name, V, F, m, parent=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.update(); me.materials.append(m)
    if smooth:
        me.shade_smooth()
    o = bpy.data.objects.new(name, me); C.objects.link(o); o.parent = parent
    return o

def lathe(name, prof, m, parent=None, n=256, bw=.022):
    V = []; F = []; k = len(prof)
    for i in range(n):
        a = 2 * math.pi * i / n
        for r, y in prof:
            V.append((r * math.cos(a), y, r * math.sin(a)))
    for i in range(n):
        j = (i + 1) % n
        for q in range(k - 1):
            F.append((i * k + q, i * k + q + 1, j * k + q + 1, j * k + q))
    o = mesh(name, V, F, m, parent)
    if bw:
        bv = o.modifiers.new('b', 'BEVEL'); bv.width = bw; bv.segments = 3
        bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(20)
        o.modifiers.new('w', 'WEIGHTED_NORMAL')
    return o

def sweep(name, path, wid, thk, m, parent=None, x0=0, seg=6):
    V = []; F = []; N = len(path); ring = 0
    for i, (y, z) in enumerate(path):
        a = path[max(i - 1, 0)]; b = path[min(i + 1, N - 1)]
        t = Vector((b[0] - a[0], b[1] - a[1])).normalized(); nr = Vector((-t.y, t.x))
        w = wid(i / (N - 1)) / 2; h = thk(i / (N - 1)) / 2; r = h * .85; sec = []
        for cx, cy, s in ((w - r, h - r, 0), (-w + r, h - r, 1), (-w + r, -h + r, 2), (w - r, -h + r, 3)):
            for q in range(seg + 1):
                an = math.pi / 2 * (s + q / seg)
                sec.append((cx + r * math.cos(an), cy + r * math.sin(an)))
        ring = len(sec)
        for sx, sy in sec:
            V.append((x0 + sx, y + nr.x * sy, z + nr.y * sy))
    for i in range(N - 1):
        for q in range(ring):
            p = (q + 1) % ring
            F.append((i * ring + q, i * ring + p, (i + 1) * ring + p, (i + 1) * ring + q))
    F.append(tuple(range(ring))[::-1]); F.append(tuple((N - 1) * ring + q for q in range(ring)))
    return mesh(name, V, F, m, parent)

def bez(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        t = i / n
        out.append(tuple((1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t * t * c + t ** 3 * d
                         for a, b, c, d in zip(p0, p1, p2, p3)))
    return out

def ball(m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=1)
    o = bpy.context.object; me = o.data; me.shade_smooth(); me.materials.append(m)
    bpy.data.objects.remove(o)
    return me

def put(name, me, parent=None):
    o = bpy.data.objects.new(name, me); C.objects.link(o); o.parent = parent
    return o

# ---------------------------------------------------------------- watch (faces -y)
W = bpy.data.objects.new('WATCH', None); C.objects.link(W)
RS = 2.06
lathe('Case', [(0, .95), (2.0, .95), (2.16, .85), (2.33, .6), (2.36, .25), (2.36, -.02), (2.30, -.10), (2.22, -.10)], COPBR, W)
lathe('CasePolish', [(2.30, -.06), (2.34, -.12), (2.27, -.25), (2.17, -.30), (2.10, -.27), (2.085, -.18)], COPPER, W)
lathe('InnerRing', [(2.12, -.262), (2.075, -.19), (2.065, -.165)], DARK, W)
lathe('ScreenBase', [(0, -.17), (2.08, -.17)], mat('Screen', '#000000', .5), W, bw=0)
g = bpy.data.materials.new('Glass'); g.use_nodes = True; t = g.node_tree; t.nodes.clear()
no = t.nodes.new('ShaderNodeOutputMaterial'); mx = t.nodes.new('ShaderNodeMixShader')
tr = t.nodes.new('ShaderNodeBsdfTransparent'); gl = t.nodes.new('ShaderNodeBsdfGlossy'); fr = t.nodes.new('ShaderNodeFresnel')
gl.inputs['Roughness'].default_value = .02; fr.inputs[0].default_value = 1.36
for a, b in ((fr.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (gl.outputs[0], mx.inputs[2]), (mx.outputs[0], no.inputs[0])):
    t.links.new(a, b)
lathe('Glass', [(2.09 * i / 24, -.255 + .04 * (i / 24) ** 2) for i in range(25)], g, W, n=192, bw=0)
for ang, rr, ln, nm in ((0, .27, .34, 'Crown'), (34, .15, .2, 'Pusher')):
    n = 160; V = []; F = []
    prof = [(0, 0), (rr * .8, 0), (rr * .8, .06), (rr, .09), (rr, ln - .06), (rr * .86, ln), (0, ln + .02)]; k = len(prof)
    for i in range(n):
        th = 2 * math.pi * i / n
        for pi_, (r, l) in enumerate(prof):
            kk = r - (.022 if nm == 'Crown' and pi_ in (3, 4) and i % 4 < 2 else 0)
            V.append((2.33 + l, .36 + kk * math.cos(th), kk * math.sin(th)))
    for i in range(n):
        j = (i + 1) % n
        for q in range(k - 1):
            F.append((i * k + q, i * k + q + 1, j * k + q + 1, j * k + q))
    mesh(nm, V, F, COPPER, W, smooth=False).rotation_euler = (0, -math.radians(ang), 0)
for sx in (-1, 1):
    for sz in (-1, 1):
        sweep('Lug', bez((.42, 1.6 * sz), (.36, 2.05 * sz), (.42, 2.35 * sz), (.72, 2.62 * sz)),
              lambda u: .40 - .10 * u, lambda u: .66 - .30 * u, COPBR, W, x0=sx * 1.30)
path = bez((.62, 2.18), (.55, 3.0), (1.0, 3.75), (2.2, 3.72), 40)[:-1] + bez((2.2, 3.72), (4.3, 3.68), (4.9, 1.6), (4.85, 0), 40)[:-1]
path = path + [(y, -z) for y, z in path[::-1]]
wd = lambda u: 2.2 - .42 * (1 - abs(2 * u - 1))
tk = lambda u: .34 - .10 * (1 - abs(2 * u - 1))
sweep('Strap', path, wd, tk, LEATHER, W, seg=8)
d = [0]
for a, b in zip(path, path[1:]):
    d.append(d[-1] + math.dist(a, b))
LN = d[-1]; s = .22; stm = ball(THREAD)
while s < LN - .2:
    i = min(max(j for j in range(len(d)) if d[j] <= s), len(path) - 2); f = (s - d[i]) / (d[i + 1] - d[i])
    y = path[i][0] + (path[i + 1][0] - path[i][0]) * f; z = path[i][1] + (path[i + 1][1] - path[i][1]) * f
    tv = Vector((path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1])).normalized(); nr = Vector((-tv.y, tv.x))
    th = tk(s / LN) / 2; sg = 1 if nr.x * (y - 2.4) + nr.y * z > 0 else -1
    for sx in (-1, 1):
        o = put('Stitch', stm, W)
        o.location = (sx * (wd(s / LN) / 2 - .15), y + nr.x * th * sg * .98, z + nr.y * th * sg * .98)
        o.scale = (.028, .024, .075); o.rotation_euler = (math.atan2(tv.y, tv.x) - math.pi / 2, 0, 0)
    s += .205
W.rotation_euler = (math.radians(-7), 0, math.radians(-13)); W.location = (0, -.9, 5.4); W.scale = (1.06,) * 3

# ---------------------------------------------------------------- set
WALL = 5.6; CX, CZ = .1, 5.5
mesh('Wall', [(-30, WALL, -5), (30, WALL, -5), (30, WALL, 30), (-30, WALL, 30)], [(0, 1, 2, 3)], PLASTER)
mesh('Floor', [(-30, -30, 0), (30, -30, 0), (30, WALL, 0), (-30, WALL, 0)], [(0, 1, 2, 3)], PLASTER)
for nm, r, h, m in (('Plinth', 3.5, 1.28, STONE), ('Plinth2', 4.5, .55, PLASTER)):
    o = lathe(nm, [(0, h), (r, h), (r, 0)], m, bw=.06)
    o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, 1.6, 0)

# ---------------------------------------------------------------- henna mandala on the wall
strokes = {'S': [], 'F': [], 'P': []}; dots = {'S': [], 'F': [], 'P': []}
def stage(a): return 'S' if a < 190 else ('F' if a < 245 else 'P')
def pt(a, r): a = math.radians(a); return (CX + r * math.sin(a), CZ + r * math.cos(a))
def add(a, p): strokes[stage(a % 360)].append(p)
def dot(a, r, sz): dots[stage(a % 360)].append((pt(a, r), sz))
def arc(r):
    for a, b in ((0, 190), (190, 245), (245, 360)):
        strokes[stage(a + 1)].append([pt(a + (b - a) * i / 90, r) for i in range(91)])
def leaf(a, r0, r1, w):
    p = []
    for sg, rg in ((1, range(33)), (-1, range(32, -1, -1))):
        for i in rg:
            u = i / 32; v = max(0, math.sin(math.pi * u)) ** .8 * (1 - .35 * u)
            p.append(pt(a + sg * w * v, r0 + (r1 - r0) * u))
    add(a, p)
def spiral(a, r, R, dr):
    c = pt(a, r); p = []
    for i in range(61):
        u = i / 60 * .92; q = dr * u * 2.1 * 6.283 + math.radians(a)
        p.append((c[0] + R * (1 - u) * math.cos(q), c[1] + R * (1 - u) * math.sin(q)))
    add(a, p)
for r in (3.55, 3.68, 4.42, 4.52): arc(r)
for k in range(72):
    a = k * 5; add(a + .1, [pt(a, 3.68), pt(a + 2.5, 3.9), pt(a + 5, 3.68)]); dot(a + 2.5, 4.02, .035)
for k in range(36):
    spiral(k * 10 + 5, 4.24, .13, 1 if k % 2 else -1); dot(k * 10, 4.24, .06)
for k in range(24):
    a = k * 15 + .2
    leaf(a, 4.55, 5.55, 5.2); leaf(a, 4.68, 5.25, 2.6); add(a, [pt(a, 4.75), pt(a, 5.1)])
    for r, z in ((5.68, .06), (5.83, .042), (5.94, .028)): dot(a, r, z)
    b = a + 7.3; leaf(b, 5.05, 5.75, 2.2); dot(b, 5.87, .045)
    for w, r0, h in ((5.2, 5.86, .34), (3.6, 5.94, .2)):
        add(b, [pt(b - w * math.cos(math.pi * i / 20), r0 + h * math.sin(math.pi * i / 20)) for i in range(21)])
    for q in (-5.6, -2.8, 0, 2.8, 5.6): dot(b + q, 6.33 - .012 * q * q, .034)
def curves(name, ss, rad, m, yo):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = rad; cu.bevel_resolution = 4; cu.use_fill_caps = True
    for s_ in ss:
        sp = cu.splines.new('POLY'); sp.points.add(len(s_) - 1)
        for i, (x, z) in enumerate(s_):
            sp.points[i].co = (x, WALL - yo, z, 1)
            sp.points[i].radius = (.9 + .22 * math.sin(i * .37 + x * 9) + random.uniform(-.06, .06)) * (1.25 if min(i, len(s_) - 1 - i) == 0 else 1)
    cu.materials.append(m); C.objects.link(bpy.data.objects.new(name, cu))
curves('Stain', strokes['S'], .034, STAIN, .008); curves('Fresh', strokes['F'], .042, FRESH, .018); curves('Pencil', strokes['P'], .010, PENCIL, -.003)
for k, m, f in (('S', STAIN, 1), ('F', FRESH, 1.15), ('P', PENCIL, .4)):
    me = ball(m)
    for (x, z), r in dots[k]:
        o = put('HDot', me); o.location = (x, WALL, z); o.scale = (r * f, r * f * .6, r * f)

# ---------------------------------------------------------------- henna cone
px, pz = pt(246, 5.2); tip = Vector((px, WALL - .10, pz))
LC = 2.5; V = []; F = []; n = 64
for j in range(31):
    u = j / 30; r = .022 + .36 * u
    for i in range(n):
        a = 2 * math.pi * i / n; rr = r * (1 + .04 * math.sin(3 * a + 5 * u) * u); sq = 1 - .28 * max(0, (u - .8) / .2)
        V.append((rr * math.cos(a), rr * math.sin(a) * sq, LC * u))
for j in range(30):
    for i in range(n):
        p = (i + 1) % n; F.append((j * n + i, j * n + p, (j + 1) * n + p, (j + 1) * n + i))
F.append(tuple(30 * n + i for i in range(n)))
cone = mesh('ConeFoil', V, F, FOIL); cone.data.materials.append(CONEH); cone.data.materials.append(BAND)
for p in cone.data.polygons:
    zc = p.center.z / LC
    p.material_index = 1 if zc < .6 else (2 if zc < .63 or .9 < zc < .93 else 0)
o = put('Drop', ball(FRESH)); o.location = tip; o.scale = (.07, .07, .07)
cone.rotation_euler = Vector((-.45, -.72, -.42)).normalized().to_track_quat('Z', 'Y').to_euler(); cone.location = tip

# ---------------------------------------------------------------- marigolds
def petal(nm, m):
    V = []; F = []; nu, nv = 16, 20
    for i in range(nu + 1):
        u = i / nu
        for j in range(nv + 1):
            v = j / nv * 2 - 1; w = .6 * (u ** .6) * max(0, 1 - u ** 5) ** .5
            V.append((v * w, u * (1 - .10 * v * v + .05 * math.cos(v * 11)), .30 * u * u + .13 * math.sin(v * 8 + 1) * u * u * u + .22 * v * v * u))
    for i in range(nu):
        for j in range(nv):
            a = i * (nv + 1) + j; F.append((a, a + 1, a + nv + 2, a + nv + 1))
    me = bpy.data.meshes.new(nm); me.from_pydata(V, [], F); me.materials.append(m); me.shade_smooth()
    return me
PM = [petal('Pet%d' % i, mat('Marigold%d' % i, c, .6, Subsurface_Weight=.6, Subsurface_Scale=.25))
      for i, c in enumerate(('#F28A12', '#EE6F0C', '#F7A31B', '#E25A0A'))]
def petals(n, cx, cy, sx, sy, h, zb=0):
    for _ in range(n):
        x, y = random.gauss(0, 1), random.gauss(0, 1)
        o = put('petal', random.choice(PM)); sc = random.uniform(.34, .62)
        px_, py_ = cx + x * sx, min(cy + y * sy, 4.8)
        hh = h * math.exp(-(x * x + y * y) * .9)
        o.location = (px_, py_, zb + .05 + random.uniform(.0, 1) * hh)
        til = .35 + (.5 if hh > .1 else 0)
        o.rotation_euler = (random.uniform(-til, til), random.uniform(-til, til), random.uniform(0, 6.3)); o.scale = (sc, sc, sc)
petals(520, -4.7, -2.1, .95, .8, .75); petals(90, -3.2, -3.4, 1.0, .7, .1)
petals(430, 4.9, -2.0, .9, .8, .62); petals(80, 3.4, -3.5, 1.0, .6, .1)
petals(14, 0, -4.2, 1.6, .5, 0)
for x, y in ((-2.2, -.9), (-1.75, -1.25), (2.3, -.6), (1.6, -1.2), (-2.6, 0)):
    o = put('petal', random.choice(PM)); o.location = (x, y, 1.33); sc = random.uniform(.36, .5); o.scale = (sc, sc, sc)
    o.rotation_euler = (random.uniform(-.2, .3), random.uniform(-.3, .3), random.uniform(0, 6.3))

# ---------------------------------------------------------------- light
def area(loc, tgt, size, pw, col, sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = pw; l.color = col; l.size = size
    if sy:
        l.shape = 'RECTANGLE'; l.size_y = sy
    o = put('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
area((-9, -6, 13), (0, 2, 4), 3.2, 3000, (1, .93, .84))
area((10, -3, 7), (0, 0, 4.5), 1.2, 560, (1, .84, .7), 9)
area((-8, 0, 4), (0, 0, 4.5), .8, 330, (1, .9, .8), 8)
area((0, -12, 14), (0, 0, 3), 7, 420, (.92, .95, 1))
lf = mat('Gobo', '#402010', .9)
for i in range(11):
    u = i / 10; V = []
    base = Vector((-8.2 + 3.4 * u, -2.2 + u * .6, 12.6 - 1.2 * u + 1.4 * u * (1 - u)))
    for sg in (-1, 1):
        dv = Vector((.45 * sg * .4 + .5, .2, sg * .95 - .15)).normalized(); L_ = 2.3 * (1 - .45 * u); wv = Vector((.16, 0, -.08 * sg))
        o = mesh('gobo', [base, base + dv * L_ * .45 + wv, base + dv * L_, base + dv * L_ * .45 - wv], [(0, 1, 2, 3)], lf)
        o.visible_camera = False; o.visible_glossy = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.34, .33, .34, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .28

# ---------------------------------------------------------------- camera + render
cam = bpy.data.cameras.new('c'); co = put('c', cam); S.camera = co
co.location = (0, -24, 7.2); co.rotation_euler = (Vector((0, 0, 6.1)) - co.location).to_track_quat('-Z', 'Y').to_euler()
cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 30; cam.lens = 52
cam.dof.use_dof = True; cam.dof.focus_distance = 23.6; cam.dof.aperture_fstop = .95
S.render.resolution_x = 2400; S.render.resolution_y = 3000; S.render.resolution_percentage = PCT
S.render.engine = 'CYCLES'
bpy.ops.preferences.addon_enable(module='cycles')
P = bpy.context.preferences.addons['cycles'].preferences
P.compute_device_type = 'OPTIX'; P.get_devices()
for dv in P.devices:
    dv.use = dv.type == 'OPTIX'
S.cycles.device = 'GPU'; S.cycles.samples = SPP; S.cycles.use_denoising = True
S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.max_bounces = 10
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .15
bpy.context.view_layer.update()
q = []
for x, z in ((-RS, RS), (RS, RS), (RS, -RS), (-RS, -RS)):
    v = w2c(S, co, W.matrix_world @ Vector((x, -.17, z))); q.append((v.x, 1 - v.y))
json.dump(q, open(OUT + '.json', 'w'))
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_depth = '16'
S.render.filepath = OUT + '.png'
bpy.ops.render.render(write_still=True)
