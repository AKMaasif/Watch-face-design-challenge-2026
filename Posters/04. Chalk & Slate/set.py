"""Chalk & Slate poster: sunlit classroom blackboard. Reuses the watch model from the first poster."""
import sys
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#E6C98A', .1, 1"), ("'#C98668', .27, 1", "'#CBA35C', .26, 1"), ("'#1A0A05'", "'#0A0907'"),
             ("'#4A1C0D', .5", "'#F0448F', .5"), ("('#3E1508', '#5E2612', 1.4)", "('#E23A82', '#F8559C', 1.4)"), ("'#F08A45', .7", "'#FFF6E6', .7"),
             ("30, .5, .03, 2, 'VORO'", "46, .28, .02, 2, 'VORO'")):
    assert a in watch, a
    watch = watch.replace(a, b)
exec(watch)
TEX = sys.argv[4]; TX, TZ = float(sys.argv[5]), float(sys.argv[6])
WALL = 5.6
def wood(name, c0, c1, axis='X', sc=1, rough=.42, coat=.25):
    m = mat(name, c0, rough, Coat_Weight=coat, Coat_Roughness=.25); t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    co = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping')
    s = [5.5 * sc] * 3; s['XYZ'.index(axis)] = .35 * sc; mp.inputs['Scale'].default_value = s
    inf = n.new('ShaderNodeObjectInfo'); L.new(co.outputs['Object'], mp.inputs[0])
    ad = n.new('ShaderNodeVectorMath'); ad.operation = 'ADD'; L.new(mp.outputs[0], ad.inputs[0])
    mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 37; L.new(inf.outputs['Random'], mu.inputs[0]); L.new(mu.outputs[0], ad.inputs[1])
    q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 1; q.inputs['Detail'].default_value = 8; q.inputs['Distortion'].default_value = 1.2; L.new(ad.outputs[0], q.inputs['Vector'])
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .36; e[1].position = .64; e[0].color = lin(c1); e[1].color = lin(c0)
    L.new(q.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])
    u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .25; u.inputs['Distance'].default_value = .02; L.new(q.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    return m
def box(name, size, m, loc=(0, 0, 0), par=None, bev=.03, rz=0):
    a, b, c = [s / 2 for s in size]
    v = [(x, y, z) for z in (-c, c) for x, y in ((-a, -b), (a, -b), (a, b), (-a, b))]
    o = mesh(name, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, par, bev > 0)
    o.location = loc; o.rotation_euler = (0, 0, math.radians(rz))
    if bev:
        q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 5; o.modifiers.new('w', 'WEIGHTED_NORMAL')
    return o
def chm(name, c): return bump(bump(mat(name, c, .92), 24, .35, .03), 5, .3, .04)
WHITE, PINK, MINT, YEL, BLUE = [chm(*a) for a in (('CW', '#F6F1E4'), ('CP', '#FF4F9E'), ('CM', '#79D9B4'), ('CY', '#FFCB3D'), ('CB', '#63B4F0'))]
def stick(m, L_, r, loc, d, worn=0):
    pr = [(0, 0), (r * .55, .0), (r * .80, .05), (r * .9, .16), (r * 1.12, L_ - .06), (r * 1.06, L_), (0, L_)]
    if worn: pr = [(0, 0), (r * .25, .02), (r * .6, .13), (r * .88, .34), (r * .93, .5), (r * 1.1, L_ - .06), (r * 1.04, L_), (0, L_)]
    o = lathe('Chalk', pr, m, None, 96, .025); o.location = loc
    o.rotation_euler = Vector(d).normalized().to_track_quat('Y', 'Z').to_euler(); return o

# ------------------------------------------------ blackboard and desk
bm_ = bpy.data.materials.new('Board'); bm_.use_nodes = True; t = bm_.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = .75
im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(TEX); t.links.new(im.outputs[0], b.inputs['Base Color'])
o = mesh('Board', [(-9, WALL, -1), (9, WALL, -1), (9, WALL, 17), (-9, WALL, 17)], [(0, 1, 2, 3)], bm_, None, False)
uv = o.data.uv_layers.new()
for i, p in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = p
bump(bm_, 60, .06, .01)
FR = wood('BoardWood', '#C48A4E', '#8E5A2B'); DESK = wood('Desk', '#D9A468', '#A86F3A', rough=.36, coat=.4)
box('BoardRail', (30, .5, .75), FR, (0, WALL - .1, 1.35)); box('Tray', (30, 1.1, .16), FR, (0, WALL - .55, 1.1)); box('TrayLip', (30, .12, .3), FR, (0, WALL - 1.1, 1.16))
for i in range(12):
    box('Plank', (34, 1.7, .3), DESK, (random.uniform(-3, 3), -13.6 + i * 1.72, -.15), None, .035)

# ------------------------------------------------ stacked slates
SW = [wood('SlateWood%d' % i, '#C98D50', '#955E2C', ax, 1.1) for i, ax in enumerate('XY')]
SL = bump(mat('SlateTop', '#1B2A23', .55), 40, .12, .02, colvar=('#16231D', '#283B32', .9)); peg = ball(mat('Brass', '#E0B860', .2, 1))
def slate(w, d, z, h, rz, x=0, y=1.1):
    e = put('Slate', None); e.location = (x, y, z); e.rotation_euler = (0, 0, math.radians(rz)); f = .42
    for s in (-1, 1):
        box('RailX', (w, f, h), SW[0], (0, s * (d - f) / 2, h / 2), e, .06); box('RailY', (f, d - 2 * f + .02, h * .98), SW[1], (s * (w - f) / 2, 0, h / 2), e, .05)
        for q in (-1, 1):
            o = put('Peg', peg, e); o.location = (s * (w / 2 - f / 2), q * (d / 2 - f / 2), h); o.scale = (.075, .075, .05)
    box('SlateIn', (w - 2 * f + .04, d - 2 * f + .04, h * .8), SL, (0, 0, h * .45), e, 0)
slate(6.5, 5.0, 0, .44, 4); slate(5.9, 4.5, .44, .42, -5, .1); slate(5.2, 3.9, .86, .42, 3)

# ------------------------------------------------ giant pink chalk drawing the next tally
tip = Vector((TX, WALL - .06, TZ)); D_ = Vector((.62, -.78, -.42)).normalized()
stick(PINK, 3.3, .36, tip, D_, 1)
pw = ball(PINK)
for _ in range(700):
    u = random.random() ** 1.6; o = put('Dust', pw); s = random.uniform(.006, .022)
    o.location = tip + Vector((random.gauss(0, .10 + .5 * u), -abs(random.gauss(0, .1 + .25 * u)), .1 - 2.4 * u)); o.scale = (s,) * 3
ww = ball(mat('Mote', '#FFF3DC', .9))
for _ in range(130):
    o = put('Mote', ww); s = random.uniform(.008, .022); o.location = (random.uniform(-6, 6), random.uniform(-5, 4), random.uniform(2, 9)); o.scale = (s,) * 3

# ------------------------------------------------ loose chalk, powder, duster, jar
def lie(m, L_, x, y, a, z=0, r=.27): stick(m, L_, r, (x, y, z + r * 1.1), (math.cos(math.radians(a)), math.sin(math.radians(a)), 0))
lie(WHITE, 1.7, -3.0, -2.45, 14, 0, .22); lie(MINT, 1.1, -1.0, -2.6, -20, 0, .2); lie(YEL, 1.5, 1.2, -2.5, 9, 0, .22)
lie(WHITE, 1.7, -4.6, WALL - .75, 3, 1.18, .2); lie(YEL, 1.3, 3.9, WALL - .75, -2, 1.18, .2)
def heap(m, x, y, n, sp, h):
    me = ball(m)
    for _ in range(n):
        a, b_ = random.gauss(0, 1), random.gauss(0, 1); k = math.exp(-(a * a + b_ * b_) * .5); s = random.uniform(.008, .03)
        o = put('Pow', me); o.location = (x + a * sp, y + b_ * sp * .7, random.random() * h * k + .01); o.scale = (s, s, s * .7); o.rotation_euler = (random.random(), random.random(), 0)
heap(PINK, 3.9, -1.9, 6000, .36, .5); heap(WHITE, -2.2, -2.6, 900, .5, .03)
e = put('Duster', None); e.location = (-4.1, -.5, 0); e.scale = (.8,) * 3; e.rotation_euler = (0, 0, math.radians(38))
FELT = [bump(mat('Felt%d' % i, c, 1, Sheen_Weight=.5), 50, .9, .04) for i, c in enumerate(('#2B2F33', '#4A3B52'))]
for i in range(9): box('FeltStrip', (.30, 1.35, .55), FELT[i % 2], (-1.28 + i * .32, 0, .30), e, .05)
box('DusterTop', (3.1, 1.42, .34), wood('DW', '#E0B075', '#B98148'), (0, 0, .74), e, .12)
JX, JY = 4.45, .9
GL = mat('JarGlass', '#FFFFFF', .0, 0, Transmission_Weight=1, IOR=1.15)
j = lathe('Jar', [(0, 0), (.95, 0), (1.06, .08), (1.06, 2.0), (1.0, 2.18), (1.04, 2.3), (.96, 2.3), (.92, 2.18), (.97, 1.96), (.97, .16), (0, .14)], GL, None, 128, 0)
j.rotation_euler = (math.pi / 2, 0, 0); j.location = (JX, JY, 0)
for i, (m, L_) in enumerate(((WHITE, 3.5), (MINT, 3.1), (YEL, 3.35), (BLUE, 2.8), (WHITE, 2.9), (PINK, 3.7), (YEL, 2.7))):
    a = i * 2 * math.pi / 6; R_ = .5 if i < 6 else 0
    stick(m, L_, .2, (JX + R_ * math.cos(a), JY + R_ * math.sin(a), .2), (.08 * math.cos(a), .08 * math.sin(a), 1))

# ------------------------------------------------ morning sun through a paned window
i0 = SRC.index(M + 'light'); fn = SRC[i0:]; exec(fn[:fn.index('area((-9')])
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 10; sun.angle = math.radians(1.1); sun.color = (1, .86, .62)
sd = Vector((.62, .66, -.42)).normalized(); o = put('sun', sun); o.rotation_euler = sd.to_track_quat('-Z', 'Y').to_euler()
gb = mat('Gobo', '#201008', 1); c0 = Vector((.3, 5.6, 6.6)) - sd * 22
qx = sd.cross(Vector((0, 0, 1))).normalized(); qz = qx.cross(sd).normalized()
def bar(x0, x1, z0, z1):
    o = mesh('gobo', [c0 + qx * x + qz * z for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], [(0, 1, 2, 3)], gb); o.visible_camera = False; o.visible_glossy = False; o.visible_diffuse = False
for x0, x1 in ((-40, -5.0), (-1.75, -1.35), (1.85, 2.25), (5.4, 40)): bar(x0, x1, -40, 40)
for z0, z1 in ((4.6, 40), (1.3, 1.65), (-2.3, -1.95), (-40, -9)): bar(-40, 40, z0, z1)
area((-8, -8, 12), (0, 0, 5), 4, 1500, (1, .96, .9))
area((9, -3, 8), (0, 0, 5), 1.4, 520, (1, .86, .72), 9)
area((-8, 0, 5), (0, 0, 4.8), .9, 420, (.85, .95, 1), 8)
area((0, -12, 14), (0, 0, 3), 7, 520, (.95, .98, 1))
for o in list(C.objects):
    if o.type == 'LIGHT' and o.data.type == 'AREA': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.36, .40, .42, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .35
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .5').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))'))
