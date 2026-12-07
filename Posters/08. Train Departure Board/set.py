"""Train Departure Board poster: station platform at dusk. Watch head from the first poster, bespoke navy pebbled leather."""
import sys
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#E4E8EB', .07, 1"), ("'#C98668', .27, 1", "'#C3C9CE', .24, 1"), ("'#1A0A05'", "'#050A1C'")):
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

# ------------------------------------------------ bespoke strap: padded navy pebbled calf, tonal saddle stitch, steel end pieces
def brushed(name, col, rough, sx=1, sy=1, sz=1, st=.22):
    m = mat(name, col, rough, 1); t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    c = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, sy, sz); L.new(c.outputs['Object'], mp.inputs[0])
    q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 1; q.inputs['Detail'].default_value = 3; L.new(mp.outputs[0], q.inputs['Vector'])
    u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = st; u.inputs['Distance'].default_value = .01; L.new(q.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    r = n.new('ShaderNodeMapRange'); r.inputs[3].default_value = rough - .06; r.inputs[4].default_value = rough + .1; L.new(q.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Roughness']); return m
LBR = brushed('LinkBrushed', '#C9CED2', .25, 90, 3, 3)
LEA = bump(bump(mat('NavyLeather', '#12275E', .40, Coat_Weight=.35, Coat_Roughness=.3), 50, .8, .022, 2, 'VORO'), 7, .2, .03, colvar=('#0E1F4E', '#1A3478', 1.6))
LEA2 = bump(bump(mat('NavyLeather2', '#142C69', .38, Coat_Weight=.35, Coat_Roughness=.3), 44, .85, .026, 2, 'VORO'), 7, .2, .03, colvar=('#10245A', '#1D3A86', 1.6))
EDGE = mat('EdgePaint', '#0A1330', .2, Coat_Weight=1, Coat_Roughness=.08)
THN = mat('ThreadTonal', '#6F8FD6', .6)
path = bez((.62, 2.16), (.55, 3.0), (1.0, 3.75), (2.2, 3.72), 60)[:-1] + bez((2.2, 3.72), (4.3, 3.68), (4.9, 1.6), (4.85, 0), 60)[:-1]
path = path + [(y, -z) for y, z in path[::-1]]
wd = lambda u: 2.22 - .46 * (1 - abs(2 * u - 1))
tk = lambda u: .30 - .06 * (1 - abs(2 * u - 1))
pad = lambda u: .16 * (.35 + .65 * abs(2 * u - 1)) * min(1, max(0, min(u, 1 - u) - .012) / .06) ** .6
BOR = .33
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
o = mesh('Strap', V, F, LEA, W); o.data.materials.append(LEA2); o.data.materials.append(EDGE)
uv = o.data.uv_layers.new()
for lp in o.data.loops: uv.data[lp.index].uv = UVS[lp.vertex_index]
for f_, pl in enumerate(o.data.polygons):
    q = f_ % R_; pl.material_index = 1 if K_[q] == 1 or (K_[q] == 0 and K_[(q + 1) % R_] == 1) else K_[q]
bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
me = {-1: ball(THN), 1: ball(THN)}; s = .16
while s < LN - .16:
    i = min(max(j for j in range(N) if d[j] <= s), N - 2); f = (s - d[i]) / (d[i + 1] - d[i])
    y = path[i][0] + (path[i + 1][0] - path[i][0]) * f; z = path[i][1] + (path[i + 1][1] - path[i][1]) * f; tv, nr = frame(i); h = tk(s / LN) / 2
    for sx in (-1, 1):
        o = put('Stitch', me[sx], W); o.location = (sx * (wd(s / LN) / 2 - .15), y + nr.x * h, z + nr.y * h); o.scale = (.03, .026, .064)
        o.rotation_euler = (math.atan2(tv.y, tv.x) - math.pi / 2, 0, sx * .0); o.rotation_euler.rotate_axis('Y', sx * .22)
    s += .152

for sz in (-1, 1):  # fitted polished-steel end pieces
    sweep('EndLink', bez((.40, 1.75 * sz), (.40, 1.95 * sz), (.46, 2.12 * sz), (.58, 2.44 * sz), 20), lambda u: 2.16, lambda u: .62 - .18 * u, LBR, W, seg=8)
    sweep('EndLinkLip', [(.56, 2.42 * sz), (.60, 2.52 * sz)], lambda u: 2.15, lambda u: .40, COPPER, W, seg=8)
    for sx in (-1, 1):
        q = lathe('LugScrew', [(0, .05), (.07, .05), (.085, .035), (.085, 0)], COPPER, W, 48, .006); q.location = (sx * 1.49, .5, 2.3 * sz); q.rotation_euler = (0, 0, -sx * math.pi / 2)
W.rotation_euler = (math.radians(-7), 0, math.radians(-13)); W.location = (0, -.9, 5.4); W.scale = (1.06,) * 3

# ------------------------------------------------ helpers
def emi(name, col, st, img=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .45; b.inputs['Base Color'].default_value = lin(col)
    if img:
        im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(TD + '/' + img); t.links.new(im.outputs[0], b.inputs['Base Color']); t.links.new(im.outputs[0], b.inputs['Emission Color'])
    else: b.inputs['Emission Color'].default_value = lin(col)
    b.inputs['Emission Strength'].default_value = st; return m
def quad(name, v, m, rep=(1, 1)):
    o = mesh(name, v, [(0, 1, 2, 3)], m, None, False); uv = o.data.uv_layers.new()
    for i, p in enumerate(((0, 0), (rep[0], 0), rep, (0, rep[1]))): uv.data[i].uv = p
    return o
STEEL = mat('Steel', '#DDE2E8', .1, 1); IRON = mat('Iron', '#10182C', .45, .4, Coat_Weight=.3)
BRASS = brushed('Brass', '#D9A247', .18, 6, 60, 6, .08); BRP = mat('BrassP', '#E3B358', .08, 1)

# ------------------------------------------------ dusk background at real scale (1 unit = 1 cm)
quad('Sky', [(-9000, 12000, -2500), (9000, 12000, -2500), (9000, 12000, 8200), (-9000, 12000, 8200)], emi('SkyM', '#000000', 1.0, 'sky.png'))
PLAT = mat('Platform', '#2C2F3E', .22, 0, Coat_Weight=.5, Coat_Roughness=.18); bump(PLAT, .012, .35, 2)
mesh('PlatformFloor', [(-4000, 30, -52), (190, 30, -52), (190, 9000, -52), (-4000, 9000, -52)], [(0, 1, 2, 3)], PLAT)
YL = mat('Yellow', '#F2B01E', .5, Emission_Color=lin('#F2A81E'), Emission_Strength=.12); WHT = mat('White', '#D9DEE8', .5)
mesh('SafetyLine', [(112, 30, -51.6), (152, 30, -51.6), (152, 9000, -51.6), (112, 9000, -51.6)], [(0, 1, 2, 3)], YL)
mesh('Coping', [(172, 30, -51.5), (190, 30, -51.5), (190, 9000, -51.5), (172, 9000, -51.5)], [(0, 1, 2, 3)], WHT)
mesh('Ballast', [(190, 30, -150), (4000, 30, -150), (4000, 9000, -150), (190, 9000, -150)], [(0, 1, 2, 3)], mat('Ballast', '#1B2033', .9))
for x in (310, 478, 820, 988):
    box('Rail', (9, 9000, 16), mat('RailM', '#AEB9D6', .15, 1), (x, 4500, -140), None, 0)
box('Skyline', (7000, 10, 420), emi('SkyLn', '#2A2350', .5), (-600, 9800, -80), None, 0)
for i in range(26): box('Bldg', (random.uniform(120, 380), 10, random.uniform(250, 700)), emi('SkyLn2', '#2E2558', .5), (-2600 + i * 250, 9700, 0), None, 0)
# arriving local
TX, TY = 394, 2500
quad('TrainFront', [(TX - 160, TY, -122), (TX + 160, TY, -122), (TX + 160, TY, 268), (TX - 160, TY, 268)], emi('TF', '#000000', .75, 'front.png'))
quad('TrainSide', [(TX - 160, TY + 6500, -122), (TX - 160, TY, -122), (TX - 160, TY, 262), (TX - 160, TY + 6500, 262)], emi('TS', '#000000', .6, 'side.png'), (6, 1))
for dx in (-96, 96):
    o = put('Headlamp', ball(emi('HL', '#FFE9BE', 60))); o.location = (TX + dx, TY - 8, -34); o.scale = (15, 5, 15)
o = put('Panto', None)
for y in range(900, 7000, 900):  # overhead masts
    box('Mast', (16, 16, 760), IRON, (1180, y, 220), None, 0); box('Arm', (760, 12, 12), IRON, (820, y, 560), None, 0)
for x in (394, 904): box('Wire', (3, 9000, 3), IRON, (x, 4800, 520), None, 0)
# canopy, columns, pendants
CAN = mat('Canopy', '#141B38', .6)
mesh('Roof', [(-2400, 500, 470), (-30, 500, 420), (-30, 8000, 420), (-2400, 8000, 470)], [(0, 1, 2, 3)], CAN)
box('Fascia', (8, 7500, 42), mat('Fas', '#C23B2E', .5), (-30, 4250, 402), None, 0)
for y in range(1050, 7000, 750):
    box('Col', (26, 26, 500), mat('ColM', '#3560C4', .4), (-270, y, 190), None, 0); box('Beam', (900, 14, 18), IRON, (-420, y, 410), None, 0)
LAMP = emi('Lamp', '#FFC463', 26); SH = mat('Shade', '#123C36', .4)
lb = ball(LAMP)
for y in range(1240, 7000, 420):
    o = put('Pend', lb); o.location = (-185, y, 165); o.scale = (20, 20, 20); box('Cord', (2, 2, 240), IRON, (-185, y, 290), None, 0)
for i, (x, y, z, c) in enumerate(((640, 3600, 330, '#22FF8E'), (760, 5200, 300, '#FF4A3C'), (1500, 5000, 240, '#FFC463'), (1250, 4200, 330, '#FFC463'), (2000, 6000, 220, '#9FC4FF'), (2300, 6500, 330, '#FFC463'))):
    o = put('Sig', ball(emi('Sig%d' % i, c, 40))); o.location = (x, y, z); o.scale = (20, 8, 20)

# ------------------------------------------------ hanging split-flap title board
BD = put('Board', None); BD.location = (0, 1.6, 11.05); BD.rotation_euler = (math.radians(4), 0, 0)
NAV = mat('NavyEnamel', '#17357F', .28, .2, Coat_Weight=.7, Coat_Roughness=.12)
box('BoardFrame', (11.0, .6, 3.02), NAV, (0, .34, 0), BD, .12)
BF_ = emi('BF', '#000000', .62, 'board.png'); BF_.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .7; BF_.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .95; BF_.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0
q = quad('BoardFace', [(-5.3, -.0, -1.32), (5.3, -.0, -1.32), (5.3, -.0, 1.32), (-5.3, -.0, 1.32)], BF_); q.parent = BD
for x in (-3.4, 3.4):
    box('Hanger', (.16, .16, 3.4), STEEL, (x, .4, 2.9), BD, .03); box('HPlate', (.62, .66, .34), STEEL, (x, .34, 1.52), BD, .06)
for x in (-5.35, 5.35):
    for z in (-1.36, 1.36):
        q = lathe('BBolt', [(0, .06), (.07, .06), (.1, .03), (.1, 0)], STEEL, BD, 32, .01); q.rotation_euler = (math.pi, 0, 0); q.location = (x, .03, z)

# ------------------------------------------------ bench + vintage suitcase
BEN = wood('Bench', '#7C4A26', '#4C2A15', rough=.32, coat=.5)
for i in range(4): box('Slat', (40, 2.9, .5), BEN, (random.uniform(-3, 3), -9.6 + i * 3.02, -.25), None, .09)
TAN = bump(bump(mat('TanLeather', '#8E2B22', .42, Coat_Weight=.3, Coat_Roughness=.25), 30, .35, .025, 2, 'VORO'), 5, .2, .04, colvar=('#7A2019', '#A0362A', .9))
TRIM = bump(mat('Trim', '#B5773E', .45, Coat_Weight=.25), 24, .3, .02, 2, 'VORO'); THT = mat('ThreadT', '#F0D7A4', .7)
SU = put('Suit', None); SU.location = (0, .9, 0); SU.rotation_euler = (0, 0, math.radians(-4))
SW, SD, SHt = 6.6, 4.1, 1.5
box('SuitBody', (SW, SD, SHt), TAN, (0, 0, SHt / 2), SU, .16)
box('SuitSeam', (SW + .03, SD + .03, .07), BRP, (0, 0, SHt * .58), SU, .02)
for z in (.16, SHt - .16): box('SuitTrim', (SW + .04, SD + .04, .2), TRIM, (0, 0, z), SU, .08)
for x in (-2.0, 2.0):
    box('SuitBelt', (.5, SD + .1, SHt + .08), TRIM, (x, 0, SHt / 2), SU, .05)
    yb = -SD / 2 - .08
    box('BuckO', (.74, .06, .46), BRP, (x, yb, SHt * .5), SU, .03); box('BuckI', (.46, .08, .22), TRIM, (x, yb - .004, SHt * .5), SU, .02); box('Prong', (.06, .06, .4), BRP, (x, yb - .05, SHt * .52), SU, .02)
for x in (-SW / 2, SW / 2):
    for y in (-SD / 2, SD / 2):
        for z in (.2, SHt - .2):
            o = put('Corner', ball(BRP), SU); o.location = (x * .955, y * .925, z + (.06 if z < 1 else -.06)); o.scale = (.25, .25, .27)
box('Lock', (.6, .07, .42), BRP, (0, -SD / 2 - .02, SHt * .58), SU, .04)
tube('Handle', bez((-.72, -SD / 2 - .02, .62), (-.66, -SD / 2 - .5, .16), (.66, -SD / 2 - .5, .16), (.72, -SD / 2 - .02, .62), 30), .085, TRIM, SU)
st = ball(THT)
for z in (.23, SHt - .23):
    x = -SW / 2 + .4
    while x < SW / 2 - .4:
        if min(abs(x - 2), abs(x + 2)) > .3:
            o = put('S', st, SU); o.location = (x, -SD / 2 - .022, z + (.02 if z < 1 else -.02)); o.scale = (.05, .012, .016)
        x += .145

# ------------------------------------------------ brass hand bell (left)
e = put('Bell', None); e.location = (-4.35, -.9, 0); e.scale = (1.12,) * 3; e.rotation_euler = (0, math.radians(3), 0)
up(lathe('BellB', [(1.02, 0), (1.10, .02), (1.11, .10), (1.02, .24), (.86, .62), (.74, 1.0), (.66, 1.3), (.5, 1.56), (.24, 1.68), (0, 1.7)], BRASS, e, 192, .01))
up(lathe('BellR', [(1.02, .22), (1.06, .2), (1.07, .26), (1.0, .30)], BRP, e, 192, .004)); up(lathe('BellR2', [(.72, 1.02), (.775, 1.02), (.76, 1.1), (.69, 1.12)], BRP, e, 192, .004))
up(lathe('BellH0', [(.26, 1.64), (.26, 1.74), (.17, 1.8), (.17, 1.88), (.24, 1.92), (.24, 1.98), (.12, 2.02)], BRP, e, 128, .01))
up(lathe('BellH', [(.13, 1.98), (.2, 2.1), (.29, 2.45), (.25, 2.8), (.17, 3.1), (.19, 3.25), (.26, 3.36), (.2, 3.5), (0, 3.55)], BEN, e, 128, .01))

# ------------------------------------------------ guard's signal lantern (right)
e = put('Lantern', None); e.location = (4.35, -.4, 0); e.scale = (1.06,) * 3; e.rotation_euler = (0, 0, math.radians(16))
LN_ = mat('LanternBody', '#1C2E63', .25, .3, Coat_Weight=.8, Coat_Roughness=.1)
up(lathe('L0', [(0, 0), (1.0, 0), (1.04, .05), (1.04, .22), (.94, .3)], STEEL, e, 160, .02))
up(lathe('L1', [(.9, .26), (.92, .34), (.92, 2.0), (.9, 2.08)], LN_, e, 160, .02))
up(lathe('L2', [(.9, 2.04), (1.0, 2.1), (1.0, 2.2), (.86, 2.28), (.62, 2.5), (.5, 2.52), (.5, 2.78), (.62, 2.84), (.6, 2.94), (.3, 3.04), (0, 3.06)], STEEL, e, 160, .02))
q = lathe('LensRim', [(.5, 0), (.66, 0), (.7, .1), (.66, .26), (.56, .3), (.52, .2)], BRP, e, 128, .02); q.rotation_euler = (math.pi, 0, 0); q.location = (0, -.82, 1.16)
GL = emi('GreenLens', '#009A48', .8); GL.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 1
q = lathe('Lens', [(0, .34), (.2, .32), (.4, .25), (.55, .1)], GL, e, 96, 0); q.rotation_euler = (math.pi, 0, 0); q.location = (0, -.82, 1.16)
for r in (.2, .36):
    q = lathe('LensRing', [(r - .03, .30 if r < .3 else .26), (r, .345 if r < .3 else .30), (r + .03, .30 if r < .3 else .24)], GL, e, 96, 0); q.rotation_euler = (math.pi, 0, 0); q.location = (0, -.83, 1.16)
tube('LHandle', bez((-.95, 0, 2.15), (-1.05, 0, 4.1), (1.05, 0, 4.1), (.95, 0, 2.15), 50), .05, STEEL, e)
tube('LGrip', bez((-.36, 0, 3.58), (-.15, 0, 3.64), (.15, 0, 3.64), (.36, 0, 3.58), 12), .1, BEN, e)

# ------------------------------------------------ punched card tickets + whistle
for i, (x, y, r, c) in enumerate(((-2.1, -2.05, 14, '#F3DDAE'), (-1.45, -2.3, -10, '#8FD0B0'), (-2.55, -2.45, 30, '#F2B45A'))):
    m = bump(mat('Tk%d' % i, c, .8), 30, .15, .01); box('Ticket', (1.25, .68, .05), m, (x, y, .03 + i * .05), None, .012, r)
    a = math.radians(r)
    for dx, dy, sx in ((0, .16, .85), (-.15, -.02, .55), (-.1, -.18, .65)):  # abstract print lines
        box('Pr', (sx, .05, .012), mat('Ink', '#3A2E4A', .8), (x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a), .03 + i * .05 + .026), None, 0, r)
    o = put('Punch', ball(mat('Hole', '#22120A', .9))); o.location = (x + .46 * math.cos(a), y + .46 * math.sin(a), .03 + i * .05 + .022); o.scale = (.09, .09, .006)
e = put('Whistle', None); e.location = (1.9, -2.1, .3); e.rotation_euler = (0, 0, math.radians(28))
q = lathe('WBody', [(0, -.28), (.27, -.28), (.3, -.24), (.3, .24), (.27, .28), (0, .28)], STEEL, e, 96, .02)
box('WMouth', (.95, .4, .2), STEEL, (.5, 0, .2), e, .04); box('WSlot', (.14, .3, .02), IRON, (.22, 0, .302), e, 0)
pts = [(-.28, 0, .0)] + [(-.28 - .06 * i + 0, .5 * math.sin(i * .32), -.24) for i in range(1, 26)]
tor = bpy.ops.mesh.primitive_torus_add(major_radius=.075, minor_radius=.02, major_segments=20, minor_segments=8); T_ = bpy.context.object; TM = T_.data; TM.materials.append(BRP); TM.shade_smooth(); bpy.data.objects.remove(T_)
for i in range(34):
    u = i / 33; o = put('Chain', TM, e); o.location = (-.3 - 1.9 * u, -.6 * math.sin(u * 5), -.24); o.scale = (1.35, 1, 1); o.rotation_euler = (math.pi / 2 * (i % 2) * .7, 0, math.atan2(-3 * math.cos(u * 5), -1.9))

# ------------------------------------------------ light
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
area((-9, -6, 11), (0, 0, 4.5), 2.4, 2100, (1, .74, .46)); area((9.5, -3, 7.5), (0, 0, 4.8), 1.6, 800, (.55, .68, 1), 9)
area((-8, -2, 5), (0, 0, 4.8), 1.2, 520, (1, .80, .58), 9); area((-2, -11, 10), (0, 0, 5), 4, 420, (.95, .95, 1)); area((3, -10, 3), (1, -1, 1), 5, 240, (1, .78, .6))
area((0, 1, 15), (0, 0, 8), 5, 260, (.8, .85, 1), 1.5); area((0, -7, 13.5), (0, 1.6, 11), 9, 420, (1, .93, .82), 1)
l = bpy.data.lights.new('gp', 'POINT'); l.energy = 26; l.color = (.1, 1, .5); l.shadow_soft_size = .3; o = put('gp', l); o.location = (4.0, -2.0, 1.2)
su = bpy.data.lights.new('sun', 'SUN'); su.energy = .25; su.color = (.6, .6, 1); o = put('sun', su); o.rotation_euler = (.5, .3, 0)
for y in range(1240, 4200, 420):
    l = bpy.data.lights.new('pl', 'POINT'); l.energy = 420000; l.color = (1, .66, .3); l.shadow_soft_size = 17; o = put('pl', l); o.location = (-185, y, 120)
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.20, .20, .42, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .45
bpy.context.view_layer.update()
cr = SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .34').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))').replace("cam.lens = 52", "cam.lens = 52; cam.clip_end = 60000")
cr = cr.replace("S.render.image_settings.file_format", "board_json(); S.render.image_settings.file_format", 1)
def board_json():
    o_ = []
    for x, z in ((-5.3, 1.32), (5.3, 1.32), (5.3, -1.32), (-5.3, -1.32)):
        v = w2c(S, S.camera, BD.matrix_world @ Vector((x, 0, z))); o_.append((v.x, 1 - v.y))
    json.dump(o_, open(OUT + '_b.json', 'w'))
exec(cr)
