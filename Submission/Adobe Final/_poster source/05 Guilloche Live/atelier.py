# Watchmaker's atelier: walnut bench, rainy window, rose engine with rosettes, engine-turned discs, gravers, loupe. Z up, camera looks +y.
import numpy as np
WAL = wood('Walnut', '#6B4128', '#2E180C', 'X', .55, .34, .45)
GRNP = bump(mat('GreenPaint', '#0A3226', .34, Coat_Weight=.3, Coat_Roughness=.2), 18, .10, .02); IRON = bump(mat('CastIron', '#0B2B21', .42, .2, Coat_Weight=.35, Coat_Roughness=.22), 40, .16, .02)
LEA = bump(mat('GreenLeather', '#12503B', .55), 46, .32, .015, 3, 'VORO')
RG = mat('RoseGold', '#D9886A', .2, 1); RGS = bump(mat('RoseGoldSatin', '#E09A7C', .28, 1), 60, .05, .01)
STL = brushed('ToolSteel', '#A9AEB1', .24, 40, 40, 3, .08); BRS = bump(mat('Brass', '#BE9049', .22, 1), 14, .06, .02, 4, rough=(.14, .3)); EBO = wood('Ebony', '#2A1A12', '#100805', 'Z', 1, .3, .5)
def obj_lathe(nm, prof, m, loc, rot=(0, 0, 0), bw=.02, n=128):  # prof (r, height), axis +Z
    o = lathe(nm, [(r, -h) for r, h in prof], m, None, n, bw); e = bpy.data.objects.new(nm + '_e', None); C.objects.link(e); o.parent = e; o.rotation_euler = (-math.pi / 2, 0, 0)
    e.location = loc; e.rotation_euler = tuple(math.radians(a) for a in rot); return e
WY = 6.4
# ---- bench
for k in range(5): box('Plank', (22, 2.36, .5), WAL, (0, -5.4 + 2.38 * k, -.25), None, .035)
box('BenchLip', (22, .2, .62), WAL, (0, -6.65, -.28), None, .05)
# ---- window wall
X0 = 6.1; ZB, ZT = 1.5, 10.75
box('SillWall', (26, .3, ZB), GRNP, (0, WY + .1, ZB / 2)); box('Sill', (2 * X0 + .7, 1.1, .22), GRNP, (0, WY - .3, ZB + .02), None, .05)
for sx in (-1, 1): box('WallSide', (8, .4, 20), GRNP, (sx * (X0 + 4.1), WY + .1, 8)); box('Jamb', (.5, .55, ZT), GRNP, (sx * (X0 + .1), WY - .1, ZT / 2), None, .06)
for i in range(1, 4): box('Mull', (.22, .34, ZT - ZB), GRNP, (-X0 + 2 * X0 * i / 4, WY, (ZT + ZB) / 2), None, .04)
for k in range(1, 4): box('Bar', (2 * X0, .26, .16), GRNP, (0, WY, ZB + (ZT - ZB) * k / 4), None, .04)
box('Transom', (26, .5, 5), GRNP, (0, WY, ZT + 2.5), None, .05)
for z, h, d in ((ZT + .12, .30, .34), (ZT + .34, .10, .22), (ZT + 3.95, .12, .2)): box('Mould', (26, d, h), GRNP, (0, WY - .25 - d / 2 + .02, z), None, .05)
for z in (ZT + .50, ZT + 3.82): box('RGline', (26, .06, .035), RG, (0, WY - .27, z), None, .01)
em = bpy.data.materials.new('Garden'); em.use_nodes = True; t = em.node_tree; t.nodes.clear(); tx = t.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(TD + '/garden.png'); e = t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = 1.25; ou = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(tx.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], ou.inputs[0])
grid('Garden', 2, 2, lambda u, v: (-13 + 26 * u, 15, -3 + 20 * v), em)
DR = mat('Drop', '#FFFFFF', .02, 0, Transmission_Weight=1, IOR=1.33); dm = ball(DR)
for _ in range(700):
    o = put('drop', dm); r = random.choice((.012, .015, .018, .022, .03, .045)) * random.uniform(.8, 1.3); o.location = (random.uniform(-X0, X0), WY + .05, random.uniform(ZB, ZT)); o.scale = (r, r * .5, r * random.uniform(1, 1.35))
for _ in range(16):
    x = random.uniform(-X0, X0); z = random.uniform(ZB + 2, ZT); L_ = random.uniform(.5, 1.8); p = []
    for k in range(14): x += random.gauss(0, .012); p.append((x, WY + .05, z - L_ * k / 13))
    tube('run', p, .014, DR, None, lambda u: .4 + .9 * u)
# ---- title: rose-gold letters on the fascia
def letters(key, z, ext, bev, m):
    c = bpy.data.curves.new(key, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = ext; c.bevel_depth = bev; c.bevel_resolution = 3; c.materials.append(m)
    for p in json.load(open(TD + '/text.json'))[key]:
        sp = c.splines.new('POLY'); sp.points.add(len(p) - 1); sp.use_cyclic_u = True
        for q, (x, y) in zip(sp.points, p): q.co = (x, y, 0, 1)
    o = put(key, c); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, WY - .25 - ext, z)
letters('title', ZT + 1.62, .06, .016, RG); letters('tag', ZT + .80, .03, .004, RGS)
# ---- display block
BH = 1.0; BW_ = 6.2; BD = 3.6; BY = 1.0
box('Block', (BW_, BD, BH), WAL, (0, BY, BH / 2), None, .05); box('BlockTop', (BW_ - .24, BD - .24, .10), LEA, (0, BY, BH + .03), None, .05); box('BlockFoot', (BW_ + .28, BD + .28, .2), WAL, (0, BY, .1), None, .06)
for z in (BH - .10, .30): box('BlockLine', (BW_ + .03, BD + .03, .035), RG, (0, BY, z), None, .01)
nx, nz = 2200, 60; fx = np.linspace(-BW_ / 2 + .12, BW_ / 2 - .12, nx); fz = np.linspace(.36, BH - .16, nz)
def ecg(p):
    p = p % 1; g = lambda c, w, a: a * np.exp(-((p - c) / w) ** 2)
    return g(.2, .035, .10) + g(.36, .012, -.18) + g(.40, .016, 1) + g(.44, .014, -.28) + g(.62, .05, .22)
XX, ZZ = np.meshgrid(fx, fz); hh = .012 * np.cos(2 * np.pi * (ZZ - .17 * ecg(XX / 1.0)) / .078); yy = BY - BD / 2 - .028 - hh
V = np.stack([XX, yy, ZZ], -1).reshape(-1, 3).tolist(); F = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)]
mesh('Frieze', V, F, RGS)
# ---- guilloche discs
def gdisc(nm, R, fn, m, loc, rot, rim=RG, th=.10):
    nr, na = 110, 900; r = np.linspace(.02, R * .93, nr); a = np.linspace(0, 2 * np.pi, na, endpoint=False); A, Q = np.meshgrid(a, r); h = fn(Q / R, A)
    V = np.stack([Q * np.cos(A), Q * np.sin(A), th + h], -1).reshape(-1, 3).tolist(); F = [(j * na + i, j * na + (i + 1) % na, (j + 1) * na + (i + 1) % na, (j + 1) * na + i) for j in range(nr - 1) for i in range(na)]
    o = mesh(nm, V, F, m); o.location = loc; o.rotation_euler = tuple(math.radians(q) for q in rot)
    obj_lathe(nm + 'r', [(0, 0), (R, 0), (R, th + .03), (R * .94, th + .03), (R * .93, th - .02)], rim, loc, rot, .012)
f_wave = lambda q, A: .010 * np.cos(2 * np.pi * (q * 17 + .55 * np.cos(A * 24)))
f_burst = lambda q, A: .014 * np.cos(A * 48 + 9 * q) * np.clip(q * 2, 0, 1) + .006 * np.cos(q * 90)
f_barley = lambda q, A: .012 * (np.abs(np.sin(A * 30 + q * 26)) + np.abs(np.sin(A * 30 - q * 26)) - 1) * np.clip(q * 2.5, 0, 1)
EMR = mat('Enamel', '#0C5A41', .16, .35, Coat_Weight=1, Coat_Roughness=.03); SLV = mat('SilverDisc', '#D5DAD8', .2, 1)
RX, RYY = -3.72, -1.7
box('Rack', (3.0, 1.0, .24), EBO, (RX, RYY, .12), None, .05, 10); box('RackBack', (3.0, .16, .62), EBO, (RX - .06, RYY + .38, .42), None, .05, 10)
for dx, R, fn, m, dy in ((-.78, .78, f_barley, SLV, .02), (.72, .92, f_wave, EMR, -.06)): gdisc('Dial', R, fn, m, (RX + dx, RYY + dy + dx * .17, .24 + R * .985), (74, 0, 10), RG)
# ---- rose engine: rosette stack left, flywheel right
LY = 3.6
box('Bed', (12.6, 1.5, .42), IRON, (0, LY, .5), None, .1); box('Bed2', (12.4, .5, .12), STL, (0, LY - .4, .76), None, .03); box('Bed3', (12.4, .5, .12), STL, (0, LY + .4, .76), None, .03)
for x in (-5.4, 5.4): box('BedFoot', (1.4, 1.9, .34), IRON, (x, LY, .17), None, .1)
def post(x, h, w0, w1):
    V = []
    for z, w, d in ((.7, w0, .62), (1.0, w0 * .92, .56), (1.9, w1, .42), (h, w1 * .9, .4)): V += [(x - w, LY - d, z), (x + w, LY - d, z), (x + w, LY + d, z), (x - w, LY + d, z)]
    F = [(0, 3, 2, 1), (12, 13, 14, 15)] + [(k * 4 + i, k * 4 + (i + 1) % 4, k * 4 + 4 + (i + 1) % 4, k * 4 + 4 + i) for k in range(3) for i in range(4)]
    o = mesh('Post', V, F, IRON); b = o.modifiers.new('b', 'BEVEL'); b.width = .09; b.segments = 5; o.modifiers.new('wn', 'WEIGHTED_NORMAL')
RX0, RZ0 = -4.35, 3.75; post(RX0, RZ0, 1.0, .5)
def rosette(R, n, amp, y, m, th=.2):
    N = 720; V = []; F = []; pr = ((.3, 0), (.94, 0), (1, .03), (1, th - .03), (.94, th), (.3, th))
    for i in range(N):
        a = 2 * math.pi * i / N; wv = R * (1 + amp * abs(math.cos(a * n / 2)) ** .8)
        for k, (f, d) in enumerate(pr): q = R * f if f < .9 else wv * f; V.append((RX0 + q * math.cos(a), y - d, RZ0 + q * math.sin(a)))
    for i in range(N):
        j = (i + 1) % N
        for q in range(6): F.append((i * 6 + q, i * 6 + (q + 1) % 6, j * 6 + (q + 1) % 6, j * 6 + q))
    o = mesh('Rosette', V, F, m); b = o.modifiers.new('b', 'BEVEL'); b.width = .02; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
    for f in (.84, .89): bpy.ops.mesh.primitive_torus_add(major_radius=R * f, minor_radius=.012, major_segments=160, location=(RX0, y - th, RZ0), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(m); bpy.context.object.data.shade_smooth()
y = LY - .45
for R, n, amp, m in ((1.95, 48, .05, BRS), (1.68, 12, .09, STL), (1.42, 24, .07, BRS), (1.12, 8, .12, STL)): rosette(R, n, amp, y, m); y -= .25
obj_lathe('Chuck', [(0, 0), (.62, 0), (.66, .05), (.66, .2), (.5, .28), (.5, .4)], STL, (RX0, y + .05, RZ0), (90, 0, 0))
gdisc('Work', .56, f_burst, EMR, (RX0, y - .30, RZ0), (90, 0, 0), BRS, .08)
bm_ = ball(STPOL)
for k in range(6): a = math.pi / 3 * k; o = put('bolt', bm_); o.location = (RX0 + .86 * math.cos(a), y + .24, RZ0 + .86 * math.sin(a)); o.scale = (.07, .05, .07)
WX, WZ = 4.55, 3.55; post(WX, WZ, .9, .42)
def torus(nm, R, r, m, loc, rx=90):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=160, minor_segments=20, location=loc, rotation=(math.radians(rx), 0, 0)); o = bpy.context.object; o.data.materials.append(m); o.data.shade_smooth(); return o
wy = LY - .75; torus('Wheel', 1.85, .13, IRON, (WX, wy, WZ)); torus('WheelRim', 1.97, .045, BRS, (WX, wy, WZ)); torus('WheelIn', .55, .04, BRS, (WX, wy - .08, WZ))
obj_lathe('Hub', [(0, -.3), (.34, -.3), (.34, .12), (.2, .2), (.2, .36), (0, .4)], BRS, (WX, wy, WZ), (90, 0, 0))
for k in range(6):
    a = math.pi / 3 * k + .25; p = []
    for i in range(17): u = i / 16; q = .3 + 1.48 * u; b_ = a + .34 * math.sin(math.pi * u); p.append((WX + q * math.cos(b_), wy, WZ + q * math.sin(b_)))
    tube('Spoke', p, .085, IRON, None, lambda u: 1.15 - .3 * math.sin(math.pi * u))
a = math.radians(-52); hx, hz = WX + 1.85 * math.cos(a), WZ + 1.85 * math.sin(a)
obj_lathe('Crank', [(0, 0), (.09, 0), (.09, .12), (.16, .16), (.2, .35), (.17, .6), (.2, .72), (.14, .82), (0, .84)], EBO, (hx, wy - .1, hz), (90, 0, 0))
BLT = mat('BeltL', '#4A2A16', .6)
for s_ in (-1, 1): tube('Belt', [(RX0, LY, RZ0 + s_ * .5), (WX, LY, WZ + s_ * .6)], .05, BLT)
# ---- gravers, loupe, blanks
def graver(loc, rz, L_=2.6):
    e = obj_lathe('Handle', [(0, 0), (.10, .02), (.19, .14), (.2, .3), (.12, .55), (.11, .9), (.15, 1.02), (.15, 1.1)], EBO, loc, (90, 0, rz)); f_ = lathe('Ferr', [(.155, -1.08), (.14, -1.26), (0, -1.26)], BRS, None, 64, .01); f_.parent = e; f_.rotation_euler = (-math.pi / 2, 0, 0)
    mesh('Blade', [(-.07, -.07, 1.2), (.07, -.07, 1.2), (.07, .07, 1.2), (-.07, .07, 1.2), (-.06, -.06, L_ - .25), (.06, -.06, L_ - .25), (.06, .06, L_), (-.06, .06, L_)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], STL, e, False)
graver((1.9, -4.6, .2), 104); graver((1.75, -4.15, .2), 97, 2.4)
obj_lathe('Loupe', [(.42, 0), (.46, .03), (.40, .42), (.50, .62), (.56, .66), (.56, .74), (.50, .78), (.46, .72), (.36, .42), (.38, .02)], mat('LoupeBlk', '#0B0B0C', .25, 0, Coat_Weight=.6), (4.55, -2.0, 0)); torus('LoupeRing', .55, .03, RG, (4.55, -2.0, .70), 0)
obj_lathe('LoupeGlass', [(0, .62), (.3, .66), (.48, .62), (.3, .58), (0, .56)], mat('LGl', '#FFFFFF', .01, 0, Transmission_Weight=1, IOR=1.5), (4.55, -2, 0))
gdisc('Blank', .62, f_wave, SLV, (3.1, -2.2, 0), (0, 0, 0), RG); gdisc('Blank2', .5, f_burst, EMR, (-2.0, -3.5, 0), (0, 0, 0), RG)
cm = ball(RG)
for _ in range(60):
    o = put('chip', cm); o.location = (random.gauss(-.4, 1.9), random.gauss(-4.3, .5), .012); o.scale = (random.uniform(.01, .03), .008, .008); o.rotation_euler = (0, 0, random.uniform(0, 6))
# ---- light
def area(loc, tgt, size, pw, col, sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = pw; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = put('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
bk = area((0, 9, 9), (0, 0, 2), 12, 2400, (.86, .95, 1), 8); bk.visible_transmission = False; bk.visible_camera = False
area((0, -9, 15), (0, 0, 7), 9, 1000, (1, 1, 1), 3); area((0, -16, 1.5), (0, 0, 4), 9, 420, (1, .98, .95), 3)
area((-9, -7, 12), (0, 0, 5), 3.6, 2600, (1, .93, .84)); area((9, -4, 7), (0, 0, 5), 1.3, 620, (1, .82, .66), 9); area((-8, -1, 5), (0, 0, 5), .9, 420, (.85, .95, 1), 9); area((0, -13, 14), (0, 0, 4), 7, 560, (.95, .97, 1))
area((0, -3, 16), (0, 6, 12.3), 5, 260, (1, .88, .74))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.40, .46, .46, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .30
