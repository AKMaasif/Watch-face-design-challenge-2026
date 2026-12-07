"""Auto Rickshaw Meter poster: wet city road at dusk. Reuses the watch model from the first poster."""
import sys
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#C9CED6', .09, 1"), ("'#C98668', .27, 1", "'#8B919B', .25, 1"), ("'#1A0A05'", "'#050505'"),
             ("'#4A1C0D', .5", "'#12702C', .5"), ("('#3E1508', '#5E2612', 1.4)", "('#0D5A22', '#178036', 1.4)"), ("'#F08A45', .7", "'#FFC61A', .6"),
             ("30, .5, .03, 2, 'VORO'", "46, .28, .02, 2, 'VORO'")):
    assert a in watch, a
    watch = watch.replace(a, b)
exec(watch)
import bmesh
def emit(name, col, k):
    return mat(name, col, .5, Emission_Color=lin(col), Emission_Strength=k)
def box(name, x, y, z, m, par=None, bev=.02):
    (x0, x1), (y0, y1), (z0, z1) = x, y, z
    v = [(a, b, c) for c in (z0, z1) for a, b in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    o = mesh(name, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, par, bev > 0)
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 5; o.modifiers.new('w', 'WEIGHTED_NORMAL')
    return o
def tube(name, pts, r, m, par=None):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 5; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts): s.points[i].co = (*p, 1)
    c.materials.append(m); o = put(name, c, par); return o
def grid(name, f, nu, nv, m, par=None, thick=0):
    V = [f(i / nu, j / nv) for i in range(nu + 1) for j in range(nv + 1)]
    F = [(i * (nv + 1) + j, i * (nv + 1) + j + 1, (i + 1) * (nv + 1) + j + 1, (i + 1) * (nv + 1) + j) for i in range(nu) for j in range(nv)]
    o = mesh(name, V, F, m, par)
    if thick: s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = thick; s.offset = 0
    return o

# ------------------------------------------------ wet asphalt
def wet(name, col, col2, dry):
    m = bump(mat(name, col, .5), 14, .55, .03, 8); t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    g = n.new('ShaderNodeNewGeometry')
    q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = .42; q.inputs['Detail'].default_value = 5; L.new(g.outputs['Position'], q.inputs['Vector'])
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .44; e[1].position = .60
    e[0].color = (.035,) * 3 + (1,); e[1].color = (dry,) * 3 + (1,)
    L.new(q.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Roughness'])
    for k in list(n):
        if k.type == 'BUMP':
            mr = n.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .42; mr.inputs[2].default_value = .58; mr.inputs[3].default_value = .02; mr.inputs[4].default_value = .6
            L.new(q.outputs['Fac'], mr.inputs[0]); L.new(mr.outputs[0], k.inputs['Strength'])
    z = n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = 5; z.inputs['Detail'].default_value = 10; L.new(g.outputs['Position'], z.inputs['Vector'])
    c = n.new('ShaderNodeValToRGB'); e = c.color_ramp.elements; e[0].color = lin(col); e[1].color = lin(col2); e[0].position = .35; e[1].position = .65
    L.new(z.outputs['Fac'], c.inputs[0]); L.new(c.outputs[0], b.inputs['Base Color']); return m
ROAD = wet('Asphalt', '#15181D', '#2B3038', .42)
PAINT = wet('RoadPaint', '#9C9C96', '#E6E4DA', .4)
mesh('Road', [(-60, -40, 0), (60, -40, 0), (60, 140, 0), (-60, 140, 0)], [(0, 1, 2, 3)], ROAD)
for i in range(12):
    y = 7 + i * 6
    mesh('Lane', [(-.18, y, .006), (.18, y, .006), (.18, y + 3, .006), (-.18, y + 3, .006)], [(0, 1, 2, 3)], PAINT)

# ------------------------------------------------ traffic island in black and yellow
YEL = bump(mat('IslandYellow', '#F5B400', .34, Coat_Weight=.4, Coat_Roughness=.1), 18, .12, .02)
BLK = bump(mat('IslandBlack', '#101010', .36, Coat_Weight=.4, Coat_Roughness=.1), 18, .12, .02)
CONC = bump(mat('IslandTop', '#3A3D42', .6, Coat_Weight=.5, Coat_Roughness=.06), 22, .3, .02)
for k in range(24):
    a0 = 2 * math.pi * k / 24 + .006; a1 = 2 * math.pi * (k + 1) / 24 - .006
    pr = [(2.55, 1.38), (3.12, 1.38), (3.2, 1.3), (3.2, .06), (3.2, -.05), (2.55, -.05)]
    V = []; F = []
    for i in range(9):
        a = a0 + (a1 - a0) * i / 8
        V += [(r * math.cos(a), r * math.sin(a), z) for r, z in pr]
    for i in range(8):
        for q in range(6): F.append((i * 6 + q, i * 6 + (q + 1) % 6, i * 6 + 6 + (q + 1) % 6, i * 6 + 6 + q))
    F += [tuple(range(6))[::-1], tuple(48 + q for q in range(6))]
    o = mesh('Kerb', V, F, YEL if k % 2 else BLK, None, False); o.location = (0, 1.5, 0)
    b = o.modifiers.new('b', 'BEVEL'); b.width = .035; b.segments = 3; b.limit_method = 'ANGLE'
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
o = lathe('IslandTop', [(0, 1.35), (2.56, 1.35), (2.56, 0)], CONC, bw=0); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, 1.5, 0)

# ------------------------------------------------ auto rickshaw (metres, front = +x)
GRN = mat('AutoGreen', '#0F7A30', .22, Coat_Weight=1, Coat_Roughness=.04)
CAN = bump(mat('AutoCanopy', '#FFC21A', .42), 60, .25, .006)
RUB = mat('Rubber', '#0B0B0B', .6); TRIM = mat('Trim', '#101010', .28); CHR = mat('Chrome', '#E6EAF0', .07, 1)
GLS = mat('AutoGlass', '#EAF6FA', 0, 0, Transmission_Weight=1, IOR=1.02, Specular_IOR_Level=.8)
SEAT = bump(mat('Seat', '#7A1515', .45), 40, .2, .01)
HEAD = emit('Headlamp', '#FFF0C8', 26); AMBER = emit('Amber', '#FF9A1A', 5); TAIL = emit('Tail', '#FF2A1A', 9)
def auto(loc, deg, sc, front=True):
    A = put('AUTO', None); A.location = loc; A.rotation_euler = (0, 0, math.radians(deg)); A.scale = (sc,) * 3
    def arch(x, w, zt, zs, p=.55, n=32):
        out = []
        for j in range(n + 1):
            a = (j / n * 2 - 1) * math.pi / 2; s, c = math.sin(a), max(0, math.cos(a))
            out.append((x, w / 2 * math.copysign(abs(s) ** p, s), zs + (zt - zs) * c ** p))
        return out
    rows = [arch(.78, 1.16, 1.60, 1.50), arch(.74, 1.24, 1.66, 1.50), arch(.5, 1.28, 1.70, 1.50), arch(0, 1.30, 1.72, 1.50), arch(-.48, 1.30, 1.72, 1.50),
            arch(-.52, 1.31, 1.72, 1.20), arch(-.6, 1.31, 1.72, .72), arch(-1.0, 1.31, 1.70, .70), arch(-1.2, 1.29, 1.66, .70), arch(-1.28, 1.24, 1.58, .72)]
    V = [p for r in rows for p in r]; n = 33
    F = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(len(rows) - 1) for j in range(n - 1)]
    o = mesh('Canopy', V, F, CAN, A); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .025
    def plan(z, t, x0, d, w):
        a = (t * 2 - 1) * math.pi / 2; s, c = math.sin(a), max(0, math.cos(a))
        return (x0 + d * c ** .75, w / 2 * math.copysign(abs(s) ** .7, s), z)
    def cowl(u, t):
        z = .30 + .70 * u; d = .40 + .16 * math.sin(min(1, u * 1.5) * math.pi / 2) - .26 * max(0, u - .55) / .45; w = .92 + .32 * min(1, u * 1.25) ** .7
        return plan(z, t, .52, d, w)
    grid('Cowl', cowl, 30, 48, GRN, A, .03)
    ws = lambda u, t: plan(1.0 + .52 * u, t, .52 - .06 * u, .30 - .10 * u, 1.24 - .06 * u)
    grid('Windshield', lambda u, t: ws(u, .06 + .88 * t), 4, 40, GLS, A)
    for u in (0, .97): tube('WsFrame', [ws(u, i / 40) for i in range(41)], .022, TRIM, A)
    for t in (.07, .93): tube('WsPost', [ws(u / 6, t) for u in range(7)], .022, TRIM, A)
    tube('WsMid', [ws(u / 6, .5) for u in range(7)], .012, TRIM, A)
    tube('Wiper', [ws(.03, .42), ws(.4, .62)], .008, TRIM, A)
    box('Tub', (-1.3, -.42), (-.655, .655), (.30, .78), GRN, A, .06); box('Floor', (-.5, .62), (-.6, .6), (.26, .34), TRIM, A, .02)
    box('SideStep', (-.5, .62), (-.63, .63), (.27, .42), GRN, A, .03)
    box('Skirt', (-1.31, -.3), (-.66, .66), (.26, .34), TRIM, A, .02); box('Stripe', (-1.28, -.44), (-.662, .662), (.60, .66), CAN, A, .005)
    for y in (-.6, .6):
        tube('Pillar', [(-.42, y, .7), (-.46, y, 1.52)], .024, TRIM, A); tube('Post', [(.5, y, .95), (.47, y, 1.54)], .024, TRIM, A)
        tube('Rail', [(-.42, y, .98), (-.1, y, .95), (-.1, y, .42)], .014, CHR, A)
    box('RearPanel', (-1.29, -1.22), (-.615, .615), (.72, 1.36), CAN, A, .03); box('RearWindow', (-1.30, -1.2), (-.3, .3), (1.02, 1.28), TRIM, A, .03); o = grid('RearTop', lambda u, t: (-1.28 + .0 * u, (arch(0, 1.24, 1.58, .72)[int(round(t * 32))][1]) * (1 - .6 * u), 1.0 + (arch(0, 1.24, 1.58, .72)[int(round(t * 32))][2] - 1.0) * (1 - .6 * u)), 4, 32, CAN, A)
    box('PSeat', (-1.0, -.55), (-.52, .52), (.62, .82), SEAT, A, .05); box('PBack', (-1.1, -.96), (-.52, .52), (.75, 1.25), SEAT, A, .05)
    box('DSeat', (-.28, .05), (-.26, .26), (.64, .74), SEAT, A, .04); box('DPost', (-.2, -.02), (-.2, .2), (.3, .65), TRIM, A, .02)
    tube('Handle', [(.36, -.33, 1.02), (.45, -.12, .98), (.45, .12, .98), (.36, .33, 1.02)], .018, TRIM, A); tube('Column', [(.45, 0, .98), (.58, 0, .4)], .025, TRIM, A)
    def wheel(x, y, r=.225, w=.13):
        e = put('Wheel', None, A); e.location = (x, y, r)
        lathe('Tyre', [(r * .6, -w * .42), (r * .9, -w / 2), (r * .985, -w * .3), (r, 0), (r * .985, w * .3), (r * .9, w / 2), (r * .6, w * .42)], RUB, e, 96, 0)
        lathe('Rim', [(0, -w * .36), (r * .3, -w * .4), (r * .34, -w * .25), (r * .55, -w * .2), (r * .62, -w * .42)], CHR, e, 64, 0)
        lathe('Rim2', [(0, w * .36), (r * .3, w * .4), (r * .34, w * .25), (r * .55, w * .2), (r * .62, w * .42)], CHR, e, 64, 0)
    wheel(-.86, .58); wheel(-.86, -.58); wheel(.82, 0)
    grid('Mudguard', lambda u, t: (.82 + .28 * math.cos(math.radians(-5 + 190 * u)), (t - .5) * .26, .24 + (.28 - .06 * (2 * t - 1) ** 2) * math.sin(math.radians(-5 + 190 * u))), 40, 12, GRN, A, .015)
    tube('Bumper', [(1.02, -.34, .34), (1.14, -.26, .34), (1.18, 0, .34), (1.14, .26, .34), (1.02, .34, .34)], .022, CHR, A)
    def lamp(x, y, z, r, m, yaw=0):
        e = put('Lamp', None, A); e.location = (x, y, z); e.rotation_euler = (0, 0, math.radians(90 + yaw))
        lathe('Ring', [(r * 1.0, -.035), (r * 1.14, -.02), (r * 1.2, .03), (r * 1.1, .1)], CHR, e, 64, 0)
        lathe('Lens', [(r * i / 12, -.045 + .03 * (i / 12) ** 2) for i in range(13)], m, e, 64, 0)
        lathe('Bowl', [(r * 1.1, .1), (r, .12), (0, .12)], GRN, e, 64, 0)
    lamp(1.10, 0, .74, .115, HEAD if front else TRIM)
    for y in (-.33, .33): lamp(.975, y, .80, .045, AMBER, math.degrees(math.atan2(y, .8)) * 1.4)
    for y in (-.5, .5): lamp(-1.315, y, .55, .06, TAIL, 180)
    for y in (-1, 1):
        tube('MirrorArm', [(.62, y * .6, 1.08), (.72, y * .74, 1.16)], .010, CHR, A)
        e = put('Mirror', None, A); e.location = (.72, y * .77, 1.19); e.rotation_euler = (0, 0, math.radians(90))
        lathe('MirrorBack', [(0, -.03), (.05, -.026), (.075, 0), (.078, .012), (0, .012)], TRIM, e, 48, 0)
    gm = ball(mat('Mari%d' % deg, '#F27A0C', .6)); gy = ball(mat('MariY%d' % deg, '#FFC02A', .6))
    for i in range(23):
        t = i / 22; y = -.55 + 1.1 * t; sag = .10 * abs(math.sin(t * math.pi * 3))
        o = put('Flower', gm if i % 3 else gy, A); o.location = (.80 - .10 * (2 * t - 1) ** 2, y, 1.535 - sag); o.scale = (.034, .034, .034)
AX, AY, AD = 4.35, 5.2, -116
auto((AX, AY, 0), AD, 2.55)
auto((-5.6, 17, 0), 88, 2.55, False)
l = bpy.data.lights.new('cab', 'POINT'); l.energy = 60; l.color = (1, .75, .45); l.shadow_soft_size = .3; put('cab', l).location = (AX, AY + .4, 3.6)
hd = Vector((math.cos(math.radians(AD)), math.sin(math.radians(AD)), 0)); hp = Vector((AX, AY, 1.88)) + hd * 3.1
l = bpy.data.lights.new('beam', 'SPOT'); l.energy = 900; l.color = (1, .88, .66); l.spot_size = math.radians(60); l.spot_blend = .9; l.shadow_soft_size = .15
o = put('beam', l); o.location = hp; o.rotation_euler = (hd + Vector((0, 0, -.35))).to_track_quat('-Z', 'Y').to_euler()

# ------------------------------------------------ city, poles, bulbs, light trails
random.seed(12)
FACADE = [mat('Facade%d' % i, c, .8) for i, c in enumerate(('#1B2A44', '#2A2440', '#153A46', '#33283A'))]
WIN = [emit('Win%d' % i, c, k * .7) for i, (c, k) in enumerate((('#FFB24A', 6), ('#FFD68A', 5), ('#FF7A3A', 5), ('#5AD2E0', 3.5), ('#FFE9C0', 6)))]
NEON = [emit('Neon%d' % i, c, 9) for i, c in enumerate(('#FF3A5E', '#2AD4C8', '#FFB300', '#FF6A1A', '#39D06A'))]
for sd in (-1, 1):
    y = 14
    while y < 95:
        d = random.uniform(7, 10); h = random.uniform(6.5, 11.2) + min(5, max(0, (y - 25) * .09)); x0 = sd * random.uniform(10.2, 11)
        x = sorted((x0, x0 + sd * 12)); box('Block', x, (y, y + d - .3), (0, h), random.choice(FACADE), None, 0)
        xf = x0 - sd * .05
        for fz in range(int((h - 4) // 2.1)):
            for fy in range(int(d // 1.8)):
                if random.random() < .5:
                    yy = y + .5 + fy * 1.8; zz = 4.2 + fz * 2.1
                    mesh('W', [(xf, yy, zz), (xf, yy + 1, zz), (xf, yy + 1, zz + 1.2), (xf, yy, zz + 1.2)], [(0, 1, 2, 3)], random.choice(WIN))
        mesh('Shop', [(xf, y + .4, .3), (xf, y + d - .8, .3), (xf, y + d - .8, 2.3), (xf, y + .4, 2.3)], [(0, 1, 2, 3)], random.choice(WIN[:3]))
        box('Sign', sorted((xf, xf - sd * .25)), (y + .6, y + d - 1), (2.7, 3.3), random.choice(NEON), None, 0)
        box('Awning', sorted((xf, xf - sd * 1.2)), (y + .3, y + d - .7), (2.4, 2.55), random.choice(FACADE), None, 0)
        y += d
POLE = mat('Pole', '#15191F', .4, .6)
BULB = [ball(emit('Bulb%d' % i, c, 10)) for i, c in enumerate(('#FFC766', '#FFB347', '#FFE0A0'))]
for y in (9, 16, 25, 36, 50, 66):
    for sd in (-1, 1):
        tube('LampPost', [(sd * 8.6, y, 0), (sd * 8.6, y, 8.4), (sd * 8.2, y, 8.9), (sd * 7.2, y, 9.0)], .09, POLE)
        o = put('Street', BULB[2]); o.location = (sd * 7.1, y, 8.9); o.scale = (.34, .22, .12)
    for i in range(27):
        t = i / 26; o = put('Fairy', random.choice(BULB)); o.location = (-8.6 + 17.2 * t, y + .5, 8.3 - 4.4 * t * (1 - t)); o.scale = (.07,) * 3
TR = [emit('TrailR', '#FF2412', 7), emit('TrailA', '#FFB23A', 6)]
def trail(x0, x1, z, m, r, bend):
    P_ = []
    for i in range(80):
        u = i / 79; y = -9 + 95 * u * u; P_.append((x0 + (x1 - x0) * u + bend * math.sin(math.pi * u), y, z + .04 * math.sin(i * .4)))
    tube('Trail', P_, r, m)
for k, (x, z, r) in enumerate(((-6.6, .75, .03), (-6.15, .78, .022), (-5.9, .62, .016), (-5.2, .95, .02), (-4.9, .9, .03), (-4.6, .6, .014))):
    trail(x, -1.2 + k * .12, z, TR[0] if k != 3 else TR[1], r, -1.1)

# ------------------------------------------------ light
i0 = SRC.index(M + 'light'); fn = SRC[i0:]; exec(fn[:fn.index('area((-9')])
area((-8, -8, 12), (0, 0, 5), 4, 2300, (.95, .97, 1))
area((9, -3, 8), (0, 0, 5), 1.4, 700, (1, .72, .42), 9)
area((-8, 1, 5), (0, 0, 4.8), .9, 560, (.35, .8, 1), 8)
area((0, -12, 14), (0, 0, 3), 6, 260, (1, 1, 1))
area((2, 8, 12), (0, 1, 6), 4, 900, (1, .6, .35))
area((7, -2, 7), (4.4, 5, 2.4), 2.5, 520, (1, .93, .82))
for o in list(C.objects):
    if o.type == 'LIGHT' and o.data.type == 'AREA': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; t = w.node_tree; n = t.nodes
co_ = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); rp = n.new('ShaderNodeValToRGB'); e = rp.color_ramp.elements
e[0].position = 0; e[0].color = lin('#FF9A52'); e[1].position = .34; e[1].color = lin('#0B2B4C')
for p_, c in ((.05, '#F0706A'), (.12, '#7C5590'), (.21, '#24507E')): k = e.new(p_); k.color = lin(c)
t.links.new(co_.outputs['Generated'], sp.inputs[0]); t.links.new(sp.outputs[2], rp.inputs[0]); t.links.new(rp.outputs[0], n['Background'].inputs[0])
n['Background'].inputs[1].default_value = .62
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .13').replace('max_bounces = 10', 'max_bounces = 12').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.72))').replace('focus_distance = 23.6', 'focus_distance = 22.95'))
