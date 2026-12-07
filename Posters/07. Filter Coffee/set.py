"""Filter Coffee poster: sunlit Kumbakonam coffee counter. Watch head from the first poster, bespoke steel link bracelet."""
import sys
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#E4E8EB', .07, 1"), ("'#C98668', .27, 1", "'#C3C9CE', .24, 1"), ("'#1A0A05'", "'#0A0604'")):
    assert a in watch, a
    watch = watch.replace(a, b)
i0, i1 = watch.index("path = bez((.62"), watch.index("W.rotation_euler")
exec(watch[:i0])
OLD = open(r'D:\Watch Face Design\Posters\04. Chalk & Slate\set.py', encoding='utf8').read()
exec(OLD[OLD.index('def wood'):OLD.index('def chm')])
import bmesh
TD = sys.argv[4]
def tube(name, pts, r, m, par=None, taper=None):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 8; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        s.points[i].co = (*p, 1); s.points[i].radius = taper(i / (len(pts) - 1)) if taper else 1
    c.materials.append(m); return put(name, c, par)
def up(o, loc=(0, 0, 0), sc=1):
    o.rotation_euler = (math.pi / 2, 0, 0); o.location = loc; o.scale = (sc,) * 3; return o

# ------------------------------------------------ bespoke bracelet: solid three-row steel, brushed centre, mirror outer links
def brushed(name, col, rough, sx=1, sy=1, sz=1, st=.22):
    m = mat(name, col, rough, 1); t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    c = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, sy, sz); L.new(c.outputs['Object'], mp.inputs[0])
    q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 1; q.inputs['Detail'].default_value = 3; L.new(mp.outputs[0], q.inputs['Vector'])
    u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = st; u.inputs['Distance'].default_value = .01; L.new(q.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    r = n.new('ShaderNodeMapRange'); r.inputs[3].default_value = rough - .06; r.inputs[4].default_value = rough + .1; L.new(q.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Roughness']); return m
LBR = brushed('LinkBrushed', '#C9CED2', .27, 90, 3, 3)
LPO = mat('LinkPolish', '#E6E9EC', .085, 1)
PIN = mat('LinkCore', '#24282C', .4, 1)
path = bez((.60, 2.02), (.55, 2.95), (1.0, 3.75), (2.2, 3.72), 90)[:-1] + bez((2.2, 3.72), (4.3, 3.68), (4.9, 1.6), (4.85, 0), 90)[:-1]
path = path + [(y, -z) for y, z in path[::-1]]
d = [0]
for a, b in zip(path, path[1:]): d.append(d[-1] + math.dist(a, b))
LN = d[-1]; N = len(path)
def at(s):
    i = min(max(j for j in range(N) if d[j] <= s), N - 2); f = (s - d[i]) / (d[i + 1] - d[i])
    a, b = path[i], path[i + 1]; tv = Vector((b[0] - a[0], b[1] - a[1])).normalized()
    return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, math.atan2(-tv.x, tv.y)
def link_mesh(name, w, l, h, m, bev=.035):  # stadium profile extruded across the strap
    V = []; F = []; pr = []; r = h / 2 * .98; k = 14
    for sg, c in ((1, l / 2 - r * .9), (-1, -l / 2 + r * .9)):
        for q in range(k + 1):
            a = -math.pi / 2 + math.pi * q / k
            pr.append((sg * r * .9 * math.cos(a) + c, r * math.sin(a) * sg))
    n = len(pr)
    for x in (-w / 2, w / 2): V += [(x, y, z) for z, y in pr]
    F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ed = [e for e in bm.edges if abs(e.verts[0].co.x - e.verts[1].co.x) < 1e-5]
    bmesh.ops.bevel(bm, geom=ed, offset=bev, segments=4, affect='EDGES'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); return me
P_ = .405; row = 0; s = .18
while s < LN - .1:
    e = abs(2 * s / LN - 1); w = 1.72 + .86 * max(0, (e - .35) / .65) ** 1.2; h = .25 + .05 * e
    wc = w * .46; wo = (w - wc) / 2 - .012
    for (x, ww, off, m, hh) in ((0, wc, 0, LBR, h * 1.06), (-1, wo, P_ / 2, LPO, h), (1, wo, P_ / 2, LPO, h)):
        y, z, th = at(min(s + off, LN - .05)); o = put('Link', link_mesh('L', ww, P_ * .965, hh, m), W)
        o.location = (x * (wc / 2 + .012 + wo / 2), y, z); o.rotation_euler = (th, 0, 0); o.modifiers.new('w', 'WEIGHTED_NORMAL')
    s += P_
sweep('BraceletCore', path, lambda u: 1.5, lambda u: .10, PIN, W)
# fitted end links close the gap between case and bracelet
for sz in (-1, 1):
    sweep('EndLink', bez((.40, 1.75 * sz), (.40, 1.95 * sz), (.46, 2.1 * sz), (.56, 2.34 * sz), 20), lambda u: 2.54, lambda u: .54 - .2 * u, LBR, W, seg=8)
    for sx in (-1, 1):
        q = lathe('LugScrew', [(0, .05), (.07, .05), (.085, .035), (.085, 0)], COPPER, W, 48, .006); q.location = (sx * 1.49, .5, 2.3 * sz); q.rotation_euler = (0, 0, -sx * math.pi / 2)
W.rotation_euler = (math.radians(-7), 0, math.radians(-13)); W.location = (0, -.9, 5.4); W.scale = (1.06,) * 3

# ------------------------------------------------ wall: jade lime plaster over an Athangudi tile dado
WALL = 5.6
LIME = bump(bump(mat('Lime', '#1F5A50', .86), 1.1, .35, .25, 6, colvar=('#17483F', '#2A6E61', .35)), 22, .25, .03)
mesh('Wall', [(-30, WALL, -5), (30, WALL, -5), (30, WALL, 30), (-30, WALL, 30)], [(0, 1, 2, 3)], LIME)
TL = mat('Tile', '#FFFFFF', .3, Coat_Weight=.4, Coat_Roughness=.15); t = TL.node_tree; b = t.nodes['Principled BSDF']; im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(TD + '/tile.png')
t.links.new(im.outputs[0], b.inputs['Base Color'])
o = mesh('Dado', [(-12, WALL - .12, 0), (12, WALL - .12, 0), (12, WALL - .12, 4.4), (-12, WALL - .12, 4.4)], [(0, 1, 2, 3)], TL, None, False)
uv = o.data.uv_layers.new()
for i, p in enumerate(((0, 0), (24 / 2.2, 0), (24 / 2.2, 2), (0, 2))): uv.data[i].uv = p
TEAK = wood('Teak', '#8A5227', '#57301A', rough=.4, coat=.3); DESK = wood('Desk', '#9C6232', '#653A1B', rough=.3, coat=.5)
box('DadoRail', (30, .36, .28), TEAK, (0, WALL - .2, 4.5), None, .06)
for i in range(13): box('Plank', (34, 1.5, .3), DESK, (random.uniform(-3, 3), -13.6 + i * 1.52, -.15), None, .03)

# ------------------------------------------------ pedestal: turned teak with a brass band
BRASS = brushed('Brass', '#E0AC55', .24, 4, 4, 90, .12); BRP = mat('BrassP', '#DBA650', .1, 1)
up(lathe('P0', [(0, .34), (3.45, .34), (3.45, 0)], TEAK, bw=.08), (0, 1.1, 0)); up(lathe('PB', [(3.0, .34), (3.22, .34), (3.26, .44), (3.22, .54), (3.0, .54)], BRP, bw=.02), (0, 1.1, 0)); up(lathe('P1', [(0, 1.12), (3.0, 1.12), (3.0, .5)], TEAK, bw=.1), (0, 1.1, 0))

# ------------------------------------------------ steel tumbler + dabarah
SS = brushed('SSteel', '#D3D8DC', .15, 3, 60, 3, .08); SSP = mat('SSP', '#E9EDEF', .06, 1)
COF = mat('Coffee', '#6A3414', .12, 0, Coat_Weight=.6, Subsurface_Weight=.3, Subsurface_Scale=.2)
FROTH = bump(bump(mat('Froth', '#E9C692', .5, 0, Subsurface_Weight=.5, Subsurface_Scale=.15), 16, .7, .05, 2, 'VORO'), 5, .5, .06, colvar=('#D3A468', '#F6E2BC', 4))
def tumbler(par, froth=True, sc=1):
    up(lathe('T', [(0, 0), (.52, 0), (.56, .03), (.62, .4), (.74, 1.5), (.80, 1.56), (.83, 1.63), (.80, 1.67), (.755, 1.63), (.71, 1.5), (.59, .4), (.5, .1), (0, .1)], SS, par, 192, .006))
    up(lathe('TL', [(.80, 1.56), (.835, 1.61), (.835, 1.64), (.80, 1.675), (.765, 1.64)], SSP, par, 192, .004))
    if froth: up(lathe('TF', [(0, 1.68), (.3, 1.67), (.55, 1.63), (.7, 1.56), (.735, 1.5)], FROTH, par, 128, 0))
e = put('Set', None); e.location = (-3.95, -1.2, 0); e.scale = (1.12,) * 3
up(lathe('Dab', [(0, .04), (.62, .04), (.66, .0), (.7, .05), (.98, .3), (1.2, .68), (1.27, .72), (1.28, .76), (1.24, .78), (1.16, .72), (.94, .36), (.64, .12), (0, .10)], SS, e, 192, .008))
k = put('Tum', None, e); k.location = (0, 0, .12); tumbler(k)
# meter coffee: a floating tumbler pours a long ribbon into the cup
k = put('Pour', None); k.location = (-5.65, -1.2, 8.35); k.scale = (1.0,) * 3; k.rotation_euler = (0, math.radians(102), 0); tumbler(k, False)
mx, mz = -5.65 + 1.60, 8.35 - .35 - .72
X0 = -3.95
st = [(-4.35 + .0, -1.2, 7.35)]
ps = bez((-4.30, -1.2, 7.34), (-3.98, -1.2, 7.22), (X0 + .02, -1.2, 6.3), (X0, -1.2, 5.2), 40) + [(X0 + .012 * math.sin(i * .5), -1.2, 5.2 - 3.3 * i / 60) for i in range(1, 61)]
STREAM = mat('Stream', '#8A4A1E', .08, 0, Coat_Weight=.8, Subsurface_Weight=.5, Subsurface_Scale=.15)
tube('Stream', ps, .135, STREAM, None, lambda u: (1.15 - .75 * u ** .6 + .05 * math.sin(u * 40)))
o = put('LipCoffee', ball(STREAM)); o.location = (-4.45, -1.2, 7.40); o.scale = (.32, .42, .13); o.rotation_euler = (0, .25, 0)
db = ball(STREAM)
for x, y, z, r in ((-3.72, -1.35, 2.25, .045), (-4.22, -1.3, 2.35, .055), (-4.1, -1.5, 2.6, .032), (-3.8, -1.1, 2.75, .028), (-3.62, -1.4, 2.5, .022)):
    o = put('Drip', db); o.location = (x, y, z); o.scale = (r, r, r * 1.15)

# ------------------------------------------------ brass coffee filter
e = put('Filter', None); e.location = (4.0, -.5, 0); e.scale = (1.06,) * 3
up(lathe('F0', [(0, 0), (.98, 0), (1.02, .05), (1.02, 1.42), (1.10, 1.46), (1.10, 1.56), (1.0, 1.6)], BRASS, e, 192, .012))
up(lathe('F1', [(.94, 1.5), (.95, 2.9), (1.06, 2.95), (1.07, 3.03), (.98, 3.06)], BRASS, e, 192, .012))
up(lathe('F2', [(1.02, 3.05), (1.03, 3.13), (.96, 3.2), (.55, 3.34), (.16, 3.4), (.11, 3.48), (.13, 3.56), (.2, 3.64), (.2, 3.74), (.12, 3.82), (0, 3.84)], BRP, e, 192, .012))
for z in (.35, 1.05, 1.9, 2.55): up(lathe('FR', [(.9, z - .03), (1.035 if z < 1.5 else .965, z - .02), (1.05 if z < 1.5 else .98, z), (1.035 if z < 1.5 else .965, z + .02), (.9, z + .03)], BRP, e, 192, .004))

# ------------------------------------------------ beans
BEAN = bump(mat('Bean', '#3A1B0C', .34, Coat_Weight=.35, Coat_Roughness=.3), 9, .25, .03, colvar=('#2C1208', '#55290F', 1.5))
def bean():
    V = []; F = []; nu, nv = 40, 24
    for i in range(nu + 1):
        u = math.pi * i / nu
        for j in range(nv):
            a = 2 * math.pi * j / nv; x = math.cos(u); r = math.sin(u) ** .9; y = r * math.cos(a) * .68; z = r * math.sin(a)
            z = z * .52 if z > 0 else z * .16
            if z <= 0: z += .13 * math.exp(-((y - .06 * math.sin(x * 2.5)) / .07) ** 2)
            V.append((x, y, z))
    for i in range(nu):
        for j in range(nv): F.append((i * nv + j, i * nv + (j + 1) % nv, (i + 1) * nv + (j + 1) % nv, (i + 1) * nv + j))
    me = bpy.data.meshes.new('Bean'); me.from_pydata(V, [], F); me.materials.append(BEAN); me.shade_smooth(); return me
BN = bean()
def beans(n, cx, cy, sx, sy, h):
    for _ in range(n):
        x, y = random.gauss(0, 1), random.gauss(0, 1); hh = h * math.exp(-(x * x + y * y) * .8); s = random.uniform(.15, .19)
        X, Y = cx + x * sx, cy + y * sy
        if math.hypot(X, Y - 1.1) < 3.62 or math.hypot(X + 3.95, Y + 1.2) < 1.1 or math.hypot(X - 4, Y + .5) < 1.25: continue
        o = put('Bean', BN); o.location = (X, Y, .06 + random.random() * hh); o.scale = (s, s, s)
        f = random.random() < .5; o.rotation_euler = ((math.pi if f else 0) + random.gauss(0, .3), random.gauss(0, .25), random.uniform(0, 6.3))
beans(330, 2.9, -3.1, 1.3, .55, .5); beans(130, -1.2, -3.5, 1.3, .35, .18); beans(50, -4.2, -3.2, .8, .4, .1)

# ------------------------------------------------ steam
def steam(x, y, z, h, w, dn):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + h / 2)); o = bpy.context.object; o.scale = (w, w, h)
    m = bpy.data.materials.new('Steam'); m.use_nodes = True; t = m.node_tree; n = t.nodes; L = t.links; n.clear(); out = n.new('ShaderNodeOutputMaterial'); v = n.new('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value = (1, .97, .92, 1); v.inputs['Anisotropy'].default_value = .2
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
steam(-4.0, -1.2, 2.0, 3.2, 1.9, 1.8)

# ------------------------------------------------ light
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
area((-10, -6, 13.5), (0, 2, 4.5), 1.6, 3800, (1, .80, .56))
area((9.5, -4, 8), (0, 0, 4.8), 1.6, 620, (.80, .92, 1), 9); area((-8, -1, 5), (0, 0, 4.8), 1.2, 520, (1, .88, .72), 9)
area((-3, -11, 10), (0, 0, 5), 4, 380, (1, .95, .88)); area((4, -10, 3), (3.2, -1, 2), 4, 420, (1, .86, .68)); area((0, -2, 15), (0, 0, 8), 5, 260, (1, .97, .92), 1.5)
sl = bpy.data.lights.new('Win', 'SPOT'); sl.energy = 22000; sl.color = (1, .74, .44); sl.spot_size = .62; sl.spot_blend = .15; sl.shadow_soft_size = .06
so = put('Win', sl); so.location = (-13, -7, 15); so.rotation_euler = (Vector((3.0, WALL, 7.6)) - so.location).to_track_quat('-Z', 'Y').to_euler()
g = put('Gobo', None); g.matrix_world = so.matrix_world = __import__('mathutils').Matrix.LocRotScale(so.location, so.rotation_euler, None); lf = mat('GoboM', '#100804', .9)
for i in range(-6, 7):
    o = box('slat', (4, .12, .02), lf, (0, i * .27, -4), None, 0); o.parent = g; o.visible_camera = False; o.visible_glossy = False
for x in (-1.4, 0, 1.4):
    o = box('mull', (.1, 4, .02), lf, (x, 0, -4), None, 0); o.parent = g; o.visible_camera = False; o.visible_glossy = False
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.40, .36, .31, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .35
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .7').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))'))
