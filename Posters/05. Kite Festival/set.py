"""Kite Festival poster: terrace at sunset, watch standing on a giant charkhi. Reuses the watch model from the first poster."""
import sys
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#EBCB86', .09, 1"), ("'#C98668', .27, 1", "'#CFA75C', .25, 1"), ("'#1A0A05'", "'#050A1C'"),
             ("'#4A1C0D', .5", "'#12307E', .5"), ("('#3E1508', '#5E2612', 1.4)", "('#0E2768', '#1A3F9C', 1.4)"), ("'#F08A45', .7", "'#FFC83A', .6"),
             ("30, .5, .03, 2, 'VORO'", "46, .28, .02, 2, 'VORO'")):
    assert a in watch, a
    watch = watch.replace(a, b)
exec(watch)
OLD = open(r'D:\Watch Face Design\Posters\04. Chalk & Slate\set.py', encoding='utf8').read()
exec(OLD[OLD.index('def wood'):OLD.index('def chm')])
TD = sys.argv[4]
def tube(name, pts, r, m, par=None):
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 4; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts) - 1)
    for i, p in enumerate(pts): s.points[i].co = (*p, 1)
    c.materials.append(m); return put(name, c, par)
def up(o, loc, sc=1):
    o.rotation_euler = (math.pi / 2, 0, 0); o.location = loc; o.scale = (sc,) * 3; return o

# ------------------------------------------------ sky
sk = bpy.data.materials.new('Sky'); sk.use_nodes = True; t = sk.node_tree; t.nodes.clear()
no = t.nodes.new('ShaderNodeOutputMaterial'); em = t.nodes.new('ShaderNodeEmission'); im = t.nodes.new('ShaderNodeTexImage')
im.image = bpy.data.images.load(TD + '/sky.png'); em.inputs[1].default_value = 1.25; t.links.new(im.outputs[0], em.inputs[0]); t.links.new(em.outputs[0], no.inputs[0])
o = mesh('Sky', [(-48, 100, -22), (48, 100, -22), (48, 100, 54), (-48, 100, 54)], [(0, 1, 2, 3)], sk, None, False)
uv = o.data.uv_layers.new()
for i, p in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = p
o.visible_shadow = False; o.visible_diffuse = False

# ------------------------------------------------ paper kites
def paper(i):
    m = mat('Paper%d' % i, '#FFFFFF', .6); t = m.node_tree; L = t.links; b = t.nodes['Principled BSDF']
    q = t.nodes.new('ShaderNodeTexImage'); q.image = bpy.data.images.load('%s/kt%d.png' % (TD, i)); L.new(q.outputs[0], b.inputs['Base Color'])
    tr = t.nodes.new('ShaderNodeBsdfTranslucent'); L.new(q.outputs[0], tr.inputs[0]); mx = t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .4
    L.new(b.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], t.nodes['Material Output'].inputs[0])
    L.new(q.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .2
    return m
PAP = [paper(i) for i in range(5)]; TF = [mat('Tuft%d' % i, c, .7, Emission_Color=lin(c), Emission_Strength=.12) for i, c in enumerate(('#FF8A1E', '#FF2E88', '#FFD23F', '#FF2E88', '#FFD23F'))]
CANE = mat('Cane', '#8A5A26', .5); SPOT = mat('KString', '#FFF3E0', .6)
def kite(i, loc, sc, roll, pitch=-8, yaw=0, curl=.16, face=True):
    """diamond in XZ, half diagonal 1 (z) x .95 (x), front -y"""
    e = put('KITE', None); e.location = loc; e.scale = (sc,) * 3; e.rotation_euler = (math.radians(pitch), math.radians(roll), math.radians(yaw))
    n = 24; V = []; UV = []
    def pos(a, b): x = (a - b) * .95; z = (a + b - 1); return (x, curl * x * x - .03 * math.sin(a * 9) * math.sin(b * 7) * .4, z)
    for r in range(n + 1):
        for c in range(n + 1): V.append(pos(c / n, r / n)); UV.append((c / n, r / n))
    F = [(r * (n + 1) + c, r * (n + 1) + c + 1, (r + 1) * (n + 1) + c + 1, (r + 1) * (n + 1) + c) for r in range(n) for c in range(n)]
    o = mesh('KitePaper', V, F, PAP[i], e); u = o.data.uv_layers.new()
    for lp in o.data.loops: u.data[lp.index].uv = UV[lp.vertex_index]
    tube('Spine', [(0, -.012, -1.0 + k / 10 * 2.02) for k in range(11)], .016, CANE, e)
    tube('Bow', [(x, curl * x * x - .02, .02 + .52 * (1 - (x / .95) ** 2)) for x in [(-.95 + 1.9 * k / 40) for k in range(41)]], .014, CANE, e)
    for k in range(9):
        s = (k - 4) / 4
        mesh('Tuft', [(-.02 + .02 * s, 0, -.93), (.02 + .02 * s, 0, -.93), (.24 * s + .03, .02 * k % .05, -1.36 + .05 * s * s), (.24 * s - .05, 0, -1.38 + .06 * s * s)], [(0, 1, 2, 3)], TF[i], e, False)
    return e
HK = Vector((3.72, 1.2, 9.15)); kite(0, HK, 1.42, 20, -10, -14)
for i, x, y, z, s, r in ((1, -4.6, 9, 10.6, .95, -24), (2, -9.2, 24, 9.2, 1.1, 18), (3, 3.2, 26, 9.4, .85, -14), (4, 12.0, 30, 11.2, .95, -20),
                         (0, -4.4, 42, 10.2, .9, 24), (3, 5.6, 44, 12.6, .95, 12), (4, -16, 50, 15, 1.2, -12), (3, -14, 58, 10, 1.1, 15)):
    kite(i, (x, y, z), s, r, -8, random.uniform(-20, 20))

# ------------------------------------------------ terrace
def tile():
    m = mat('Tile', '#C9683F', .42, Coat_Weight=.25, Coat_Roughness=.2); return bump(m, 12, .18, .02, colvar=('#B4552F', '#D8805A', 1.1))
TILE = tile(); GROUT = mat('Grout', '#8C5A48', .9)
mesh('Grout', [(-30, -30, -.06), (30, -30, -.06), (30, 8, -.06), (-30, 8, -.06)], [(0, 1, 2, 3)], GROUT)
for i in range(16):
    for j in range(13): box('T', (1.56, 1.56, .2), TILE, (-12 + i * 1.6, -13 + j * 1.6, -.1 + random.uniform(-.006, .006)), None, .03, random.uniform(-.2, .2))
LIME = bump(bump(mat('Lime', '#F3D9B8', .85), 1.5, .3, .2, 5, colvar=('#E9C49C', '#F8E4C8', .5)), 24, .2, .03)
TEAL = bump(mat('Cap', '#2A7FA8', .6), 10, .25, .03, colvar=('#22708F', '#3B93B8', .8))
box('Parapet', (34, .7, 1.7), LIME, (0, 7.0, .85), None, .06); box('ParapetCap', (34, 1.0, .2), TEAL, (0, 7.0, 1.8), None, .06)

# ------------------------------------------------ old-city rooftops
def hz(c, y):
    k = min(.72, max(0, (y - 8) / 62)); a = [int(c[i:i + 2], 16) for i in (1, 3, 5)]; b = (0xF2, 0xA0, 0x86)
    return '#%02X%02X%02X' % tuple(int(p * (1 - k) + q * k) for p, q in zip(a, b))
WCOL = ('#D9825B', '#4E6FB0', '#E0B36A', '#A85C7C', '#5FA39A', '#C76B4A', '#8B6FB0')
def house(x, y, w, h, i):
    c = WCOL[i % 7]; m = bump(mat('H', hz(c, y), .9), 2, .2, .1); dk = mat('Hd', hz('#33284A', y), .8); tr = mat('Ht', hz('#F3E0C4', y), .85)
    box('H', (w, 5, h + 30), m, (x, y, h / 2 - 15), None, .03); box('HP', (w + .25, 5.2, .22), tr, (x, y, h), None, .03); box('HP2', (w, .18, .7), m, (x, y - 2.45, h + .35), None, .03)
    box('HP3', (w + .15, .3, .12), tr, (x, y - 2.45, h + .74), None, .02)
    k = max(1, int(w / 1.5))
    for r in range(3):
        for q in range(k):
            wx = x - w / 2 + (q + .5) * w / k; wz = h - 1.3 - r * 2
            on = random.random() < .3
            box('Wf', (.86, .2, 1.22), tr, (wx, y - 2.5, wz), None, .02)
            box('Wn', (.66, .1, 1.02), mat('Wl', '#FFC061', .5, Emission_Color=lin('#FFB347'), Emission_Strength=2.0) if on else dk, (wx, y - 2.6, wz), None, 0)
    s = random.random()
    if s < .55:
        tx = x + random.uniform(-.3, .3) * w
        for a in (-.4, .4):
            for b_ in (-.4, .4): box('Leg', (.08, .08, 1.0), dk, (tx + a, y - .6 + b_, h + .5), None, 0)
        up(lathe('Tank', [(0, 1.15), (.3, 1.12), (.36, 1.0), (.62, .88), (.66, .8), (.66, .05), (.62, 0), (0, 0)], mat('Tk', hz('#1D2233', y), .5), None, 48, 0), (tx, y - .6, h + 1.0))
    elif s < .85:
        box('Stair', (1.7, 1.8, 1.8), m, (x + .2 * w, y + .4, h + .9), None, .03); box('StairR', (2.0, 2.1, .14), tr, (x + .2 * w, y + .4, h + 1.8), None, .02)
    if random.random() < .5:
        ax = x - .35 * w; box('Ant', (.05, .05, 2.0), dk, (ax, y - 1, h + 1.0), None, 0)
        for q in range(4): box('AntB', (.9 - .15 * q, .04, .04), dk, (ax, y - 1, h + 1.3 + .22 * q), None, 0)
i = 0
for y, sp, lo, hi in ((15, 13, 1.7, 3.0), (25, 18, 2.2, 4.1), (38, 24, 3.2, 5.2), (54, 32, 3.6, 6.1), (74, 40, 4.2, 6.9)):
    x = -sp
    while x < sp:
        w_ = random.uniform(3.4, 5.6); house(x + w_ / 2, y, w_, random.uniform(lo, hi), i); x += w_ + random.uniform(.05, .5); i += 1

# ------------------------------------------------ giant charkhi pedestal
WD = wood('Reel', '#D79A56', '#9A602C', 'X', 1.2, .3, .6); WDD = wood('ReelD', '#B5713A', '#7C481F', 'X', 1.2, .3, .6)
PT = {k: mat(k, c, .28, Coat_Weight=.8, Coat_Roughness=.08) for k, c in (('PY', '#FFB400'), ('PP', '#E80078'), ('PB', '#1746B8'))}
def thread(name, c): return bump(mat(name, c, .5, Sheen_Weight=.4, Coat_Weight=.15), 90, .25, .01)
MANJA = thread('Manja', '#E80078'); GREEN = thread('MGreen', '#00A862')
PX, PY_ = 0, 1.1
up(lathe('F0', [(0, .34), (3.35, .34), (3.42, .27), (3.42, .05), (3.36, 0), (0, 0)], WD, bw=.03), (PX, PY_, 0))
def wind(r, z0, z1, n, amp):
    pr = []
    for k in range(n):
        rr = r * (1 + .012 * math.sin(k * 1.9) + .01 * math.sin(k * .7))
        for q in range(6): a = math.pi * q / 6; pr.append((rr + amp * math.sin(a), z0 + (z1 - z0) * (k + (1 - math.cos(a)) / 2) / n))
    return pr
up(lathe('Wind', wind(2.72, .32, 1.1, 17, .03), MANJA, bw=0), (PX, PY_, 0))
for k in range(26):
    a0 = random.uniform(0, 6.28); z0 = random.uniform(.4, 1.0); z1 = min(1.05, max(.36, z0 + random.uniform(-.35, .35)))
    tube('Loose', [(PX + 2.79 * math.cos(a0 + 2.2 * u / 30), PY_ + 2.79 * math.sin(a0 + 2.2 * u / 30), z0 + (z1 - z0) * u / 30) for u in range(31)], .02, MANJA)
up(lathe('F1', [(0, 1.4), (3.1, 1.4), (3.17, 1.33), (3.17, 1.13), (3.1, 1.08), (0, 1.08)], WD, bw=.03), (PX, PY_, 0))
for nm, r, z, m, d_ in (('B', 3.18, 1.17, 'PY', .12), ('B', 3.43, .11, 'PB', .12)):
    up(lathe('Band', [(r - .02, 0), (r, .0), (r, d_), (r - .02, d_)], PT[m], bw=0), (PX, PY_, z))
for r0, r1, m in ((2.78, 2.95, 'PP'), (2.55, 2.68, 'PY')):
    up(lathe('Ring', [(r1, 1.403), (r0, 1.403)], PT[m], bw=0), (PX, PY_, 0))
# thread leaves the reel and climbs the right side to the kite
a = bez((2.1, -.72, .62), (4.6, -1.6, .3), (5.5, .6, 4.6), tuple(HK + Vector((.1, -.15, -.1))), 90)
tube('ManjaLine', a, .034, MANJA)

# ------------------------------------------------ small charkhi with handles, kite stack, laddoos
def charkhi(loc, rz, sc, th):
    e = put('CH', None); e.location = loc; e.scale = (sc,) * 3; e.rotation_euler = (0, 0, math.radians(rz))
    lathe('Rod', [(0, -2.1), (.12, -2.1), (.17, -2.0), (.15, -1.5), (.11, -1.2), (.15, -.75), (.15, .75), (.11, 1.2), (.15, 1.5), (.17, 2.0), (.12, 2.1), (0, 2.1)], WDD, e, 64)
    for s in (-1, 1):
        lathe('Fl', [(0, .70 * s), (.74, .70 * s), (.78, .75 * s), (.78, .83 * s), (.74, .88 * s), (0, .88 * s)], WD, e, 96)
        lathe('FlB', [(.782, .75 * s), (.786, .79 * s), (.782, .83 * s)], PT['PY'], e, 96, 0); lathe('FlR', [(.45, .885 * s), (.60, .885 * s)], PT['PP'], e, 96, 0)
    pr = [(r, y) for r, y in wind(.56, -.69, .69, 34, .016)]; lathe('Wn', [(r * (1 + .10 * (1 - (y / .7) ** 2)), y) for r, y in pr], th, e, 96, 0)
charkhi((-3.5, -2.1, .72), 58, .9, GREEN)
kite(1, (-4.75, 5.6, 1.62), 1.5, -14, -20, 8, .05); kite(4, (4.7, 5.5, 1.62), 1.5, 12, -20, -8, .05); kite(2, (-2.9, 6.1, 1.4), 1.25, 10, -14, 0, .05)
BR = bump(mat('Brass', '#E3B558', .18, 1), 30, .04, .01); LAD = bump(bump(mat('Til', '#D9A05A', .55, Coat_Weight=.4, Coat_Roughness=.25, Subsurface_Weight=.2, Subsurface_Scale=.1), 13, 1, .12, 2, 'VORO'), 40, .4, .02)
LX, LY = 3.75, -2.1
up(lathe('Thali', [(0, .06), (1.15, .06), (1.3, .2), (1.42, .24), (1.42, .2), (1.28, .12), (1.16, 0), (0, 0)], BR, None, 128, .01), (LX, LY, 0))
lm = ball(LAD); sd = ball(mat('Seed', '#F8E6BE', .5))
for x, y, z in [(.62 * math.cos(q * math.pi / 3), .62 * math.sin(q * math.pi / 3), .38) for q in range(6)] + [(0, 0, .38)] + [(.34 * math.cos(q * 2.094 + .5), .34 * math.sin(q * 2.094 + .5), .86) for q in range(3)]:
    o = put('Laddoo', lm); o.location = (LX + x, LY + y, z); o.scale = (.315,) * 3; o.rotation_euler = (random.random() * 6, random.random() * 6, 0)
    for _ in range(110):
        v = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized(); s_ = put('Seed', sd); s_.location = Vector((LX + x, LY + y, z)) + v * .312; s_.scale = (.018, .018, .034); s_.rotation_euler = (random.random() * 6, random.random() * 6, 0)
CF = [mat('Cf%d' % k, c, .6) for k, c in enumerate(('#FF2E88', '#FFC21A', '#FFFFFF', '#FF8A1E'))]
for _ in range(46):
    x, y = random.uniform(-5.5, 5.5), random.uniform(-5.5, 4)
    if math.hypot(x, y - 1.1) < 3.6: continue
    o = mesh('Conf', [(-.09, -.05, 0), (.09, -.05, .02), (.09, .05, 0), (-.09, .05, .015)], [(0, 1, 2, 3)], random.choice(CF)); o.location = (x, y, .012); o.rotation_euler = (0, 0, random.random() * 6)

# ------------------------------------------------ light
i0 = SRC.index(M + 'light'); fn = SRC[i0:]; exec(fn[:fn.index('area((-9')])
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 5.5; sun.angle = math.radians(1.5); sun.color = (1, .74, .46)
o = put('sun', sun); o.rotation_euler = Vector((.8, .3, -.42)).to_track_quat('-Z', 'Y').to_euler()
rim = bpy.data.lights.new('rim', 'SUN'); rim.energy = 2.2; rim.angle = math.radians(4); rim.color = (1, .6, .4)
o = put('rim', rim); o.rotation_euler = Vector((.35, -.85, -.35)).to_track_quat('-Z', 'Y').to_euler()
area((-8, -8, 12), (0, 0, 5), 4, 900, (1, .92, .84)); area((9, -3, 8), (0, 0, 5), 1.4, 520, (.75, .7, 1), 9)
area((-8, 0, 5), (0, 0, 4.8), .9, 420, (1, .8, .6), 8); area((0, -12, 14), (0, 0, 3), 7, 520, (.95, .92, 1))
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.62, .46, .56, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .5
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .42').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))'))
