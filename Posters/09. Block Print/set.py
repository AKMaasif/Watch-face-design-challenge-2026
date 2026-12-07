"""Block Print poster: printer's courtyard, cotton drying in the sun. Watch head from the first poster, bespoke oxblood embossed leather."""
import sys, re, bpy
from mathutils import noise
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
T8 = open(r'D:\Watch Face Design\Posters\08. Train Departure Board\set.py', encoding='utf8').read()
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#E9B08C', .07, 1"), ("'#C98668', .27, 1", "'#DDA07C', .24, 1"), ("'#1A0A05'", "'#0B0712'")):
    assert a in watch, a
    watch = watch.replace(a, b)
exec(watch[:watch.index("path = bez((.62")])
OLD = open(r'D:\Watch Face Design\Posters\04. Chalk & Slate\set.py', encoding='utf8').read()
exec(OLD[OLD.index('def wood'):OLD.index('def chm')])
import bmesh
TD = sys.argv[4]
# ------------------------------------------------ bespoke strap: padded oxblood-madder leather, large-scale emboss, fine tonal stitch, rose-gold end pieces
st8 = T8[T8.index('def tube'):T8.index('# ------------------------------------------------ helpers')]
for a, b in (("'#C9CED2', .25", "'#DDA47F', .24"), ("'#12275E'", "'#6E1712'"), ("'#142C69'", "'#7A1A14'"), ("('#0E1F4E', '#1A3478', 1.6)", "('#5A110D', '#84201A', 1.2)"), ("('#10245A', '#1D3A86', 1.6)", "('#641310', '#8E241C', 1.2)"),
             ("'#0A1330'", "'#2A0705'"), ("'#6F8FD6'", "'#C98B68'"), ("1), 50, .8, .022, 2, 'VORO')", "1), 50, .8, .022, 2, 'VORO')")):
    assert a in st8 or a == b or '50' in a, a
    st8 = st8.replace(a, b)
st8 = st8.replace("o = mesh('Strap'", "emboss(LEA2)\no = mesh('Strap'", 1)
def emboss(m):
    t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']; b.inputs['Coat Weight'].default_value = .6; b.inputs['Coat Roughness'].default_value = .16
    for l in list(b.inputs['Normal'].links): L.remove(l)
    uv = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.35, 2.3, 1); L.new(uv.outputs['UV'], mp.inputs[0])
    v = n.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 1.15; v.inputs['Randomness'].default_value = .42; v.voronoi_dimensions = '2D'; L.new(mp.outputs[0], v.inputs['Vector'])
    r = n.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = 0; r.inputs[2].default_value = .16; L.new(v.outputs['Distance'], r.inputs[0])
    u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .55; u.inputs['Distance'].default_value = .04; L.new(r.outputs[0], u.inputs['Height'])
    q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 30; L.new(uv.outputs['UV'], q.inputs['Vector']); u2 = n.new('ShaderNodeBump'); u2.inputs['Strength'].default_value = .06; u2.inputs['Distance'].default_value = .02; L.new(q.outputs[0], u2.inputs['Height']); L.new(u.outputs[0], u2.inputs['Normal']); L.new(u2.outputs[0], b.inputs['Normal'])
    src = b.inputs['Base Color'].links[0].from_socket; mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = lin('#330806'); L.new(r.outputs[0], mx.inputs[0]); L.new(src, mx.inputs[7]); L.new(mx.outputs[2], b.inputs['Base Color'])
st8 = st8.replace('(.03, .026, .064)', '(.02, .018, .056)')
exec(st8)
# ------------------------------------------------ helpers
def img(name, f, rough=.85, box=0, bumpy=True, trans=0):
    m = mat(name, '#FFFFFF', rough, Sheen_Weight=.04, Specular_IOR_Level=.2); t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    i = n.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(TD + '/' + f); L.new(i.outputs[0], b.inputs['Base Color'])
    c = n.new('ShaderNodeTexCoord')
    if box:
        mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (box,) * 3; mp.inputs['Location'].default_value = (.13, .2, .31); L.new(c.outputs['Object'], mp.inputs[0]); i.projection = 'BOX'; i.projection_blend = .15; L.new(mp.outputs[0], i.inputs[0])
    if bumpy:
        prev = None
        for ax in (0, 1):
            w = n.new('ShaderNodeTexWave'); w.bands_direction = 'XZ'[ax]; w.inputs['Scale'].default_value = 16; w.inputs['Distortion'].default_value = 1.2; L.new(c.outputs['Object'], w.inputs['Vector'])
            u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .10; u.inputs['Distance'].default_value = .012; L.new(w.outputs['Fac'], u.inputs['Height'])
            if prev: L.new(prev.outputs[0], u.inputs['Normal'])
            prev = u
        L.new(prev.outputs[0], b.inputs['Normal'])
    return m
def sheet(name, x0, x1, z0, z1, y, m, amp, k, nx=160, nz=90, rep=None, seed=0, flat=None):
    V = []; F = []; U = []
    for j in range(nz + 1):
        for i in range(nx + 1):
            u = i / nx; v = j / nz; g = amp * (.55 + .45 * (1 - v)) * (flat(v) if flat else 1)
            a = u * k * 6.283 + seed
            V.append((x0 + (x1 - x0) * u + g * .25 * math.cos(a), y + g * math.sin(a + .5 * math.sin(2.2 * v + seed)) + g * .7 * noise.noise((u * 4 + seed, v * 1.6, seed)), z0 + (z1 - z0) * v + .02 * math.sin(a))); U.append((u * (rep[0] if rep else 1), v * (rep[1] if rep else 1)))
    for j in range(nz):
        for i in range(nx):
            p = j * (nx + 1) + i; F.append((p, p + 1, p + nx + 2, p + nx + 1))
    o = mesh(name, V, F, m); uv = o.data.uv_layers.new()
    for l in o.data.loops: uv.data[l.index].uv = U[l.vertex_index]
    return o
WOOD = wood('Teak', '#9C5E2E', '#5E3216', rough=.38, coat=.35); WOODD = wood('TeakD', '#7A4522', '#43220E', rough=.42, coat=.3)
BRASS = brushed('Brass', '#D9A247', .18, 6, 60, 6, .08); BRP = mat('BrassP', '#E3B358', .08, 1)
INK = mat('IndigoInk', '#101F66', .18, Coat_Weight=.8, Coat_Roughness=.08); INKM = mat('MadderInk', '#A3210F', .18, Coat_Weight=.8, Coat_Roughness=.08)

# ------------------------------------------------ courtyard: sunlit sky, haveli wall, drying cloths
sky = bpy.data.materials.new('SkyM'); sky.use_nodes = True; b = sky.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Color'].default_value = lin('#63B7D8'); b.inputs['Emission Strength'].default_value = .9
mesh('Sky', [(-300, 260, -60), (300, 260, -60), (300, 260, 200), (-300, 260, 200)], [(0, 1, 2, 3)], sky)
HV = bump(mat('Haveli', '#E8A06A', .9), .5, .3, .5, colvar=('#D98A55', '#F2B784', .05)); HD = mat('HaveliD', '#8A3F22', .9)
box('HaveliWall', (260, 4, 52), HV, (0, 150, 4), None, 0)
for i in range(-9, 10):
    x = i * 11
    box('Arch', (5.4, 4.4, 13), HD, (x, 149.8, 8), None, 0)
    o = lathe('ArchTop', [(0, 0), (2.7, 0), (2.7, 4.4), (0, 4.4)], HD, None, 48, 0); o.location = (x, 147.6, 14.5)
    box('Cornice', (11, 5, 1.0), HV, (x, 149.4, 21), None, .1)
CL = [img('CI', 'indigo.png', .9, 0, False), img('CM', 'madder.png', .9, 0, False), img('CY', 'mustard.png', .9, 0, False), img('CC', 'cream.png', .9, 0, False)]
ROPE = mat('Rope', '#B9935F', .9)
for y, z, its in ((34, 20, ((-17, -9.5, 2, 0), (9.2, 17, 0, 1))), (58, 24, ((-24, -15, 0, 2), (-14, -8, 1, 3), (13, 22, 2, 4))), (92, 27, ((-36, -24, 1, 5), (-22, -12, 3, 6), (18, 27, 1, 7), (28, 40, 3, 8)))):
    tube('Line', [(-60, y, z), (60, y, z)], .12, ROPE)
    for x0, x1, c, sd in its: sheet('Dry', x0, x1, -4 if y > 40 else -2, z, y, CL[c], .9, 4, 90, 40, (3, 8), sd)
GRD = bump(mat('Ground', '#D9A877', .95), .6, .3, .3); mesh('Ground', [(-200, 12, -6), (200, 12, -6), (200, 150, -6), (-200, 150, -6)], [(0, 1, 2, 3)], GRD)

# ------------------------------------------------ the title panel on a bamboo rod
PAN = img('Panel', 'panel.png', .85)
sheet('TitlePanel', -5.0, 5.0, -.35, 13.65, 5.4, PAN, .20, 5.5, 260, 120, None, 1.3, lambda v: 1 - .55 * min(1, max(0, (v - .55) / .2)))
BAM = bump(mat('Bamboo', '#C99A4E', .4, Coat_Weight=.3), 6, .1, .02, colvar=('#B98840', '#DDB468', 1.2))
tube('Rod', [(-6.6, 5.4, 13.72), (6.6, 5.4, 13.72)], .15, BAM)
for x in (-5.9, -2.1, 2.6, 5.7): tube('Node', [(x - .05, 5.4, 13.72), (x + .05, 5.4, 13.72)], .175, BAM)
PEG = wood('Peg', '#D7A871', '#A97A45')
for x in (-4.75, -2.4, 0, 2.4, 4.75):
    for s in (-.055, .055): box('Peg', (.1, .1, .75), PEG, (x, 5.12 + s * 1.2, 13.52), None, .02)
    box('PegS', (.13, .22, .07), BRP, (x, 5.12, 13.5), None, .01)

# ------------------------------------------------ printing table: padded cotton, a row being printed
TAB = img('TableCloth', 'cream.png', .9); t = TAB.node_tree; t.links.remove(t.nodes['Principled BSDF'].inputs['Base Color'].links[0]); t.nodes['Principled BSDF'].inputs['Base Color'].default_value = lin('#E6D2AC')
V = []; F = []
for j in range(101):
    for i in range(141):
        x = -14 + 28 * i / 140; y = -11 + 16 * j / 100
        V.append((x, y, -.04 + .05 * noise.noise((x * .5, y * .7, 3)) * (1 if y > -1 else .35)))
for j in range(100):
    for i in range(140): p = j * 141 + i; F.append((p, p + 1, p + 142, p + 141))
mesh('Table', V, F, TAB)
RW = img('Row', 'row.png', .85, 0, False); t = RW.node_tree; i_ = [n for n in t.nodes if n.type == 'TEX_IMAGE'][0]; t.links.new(i_.outputs[1], t.nodes['Principled BSDF'].inputs['Alpha'])
def decal(x0, y0, w, h, z=.012):
    o = mesh('Row', [(x0, y0, z), (x0 + w, y0, z), (x0 + w, y0 + h, z), (x0, y0 + h, z)], [(0, 1, 2, 3)], RW, None, False); uv = o.data.uv_layers.new()
    for k, p in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[k].uv = p
decal(-1.45, -3.25, 6.9, 1.5)

# ------------------------------------------------ folded yardage the watch stands on
def fold(name, w, dp, h, z, m, sd, rz):
    V = []; F = []; nx = 90; r = h / 2; sec = []
    for k in range(13): a = -math.pi / 2 - math.pi * k / 12; sec.append((-dp / 2 + r + r * 1.15 * math.cos(a), r + r * math.sin(a)))
    for k in range(1, 12): sec.append((-dp / 2 + r + (dp - 2 * r) * k / 12, h))
    for k in range(13): a = math.pi / 2 - math.pi * k / 12; sec.append((dp / 2 - r + r * math.cos(a), r + r * math.sin(a)))
    for k in range(11, 0, -1): sec.append((-dp / 2 + r + (dp - 2 * r) * k / 12, 0))
    R_ = len(sec)
    for i in range(nx + 1):
        u = i / nx; x = (u - .5) * w; e = min(1, min(u, 1 - u) * 18) ** .5
        for y, zz in sec:
            V.append((x + .05 * noise.noise((y, zz * 3, sd)), y + .07 * noise.noise((x * .8, zz * 2, sd + 5)), z + r + (zz - r) * (.8 + .2 * e) + .022 * noise.noise((x * 1.3, y * 1.1, sd + 9))))
    for i in range(nx):
        for q in range(R_): p = (q + 1) % R_; F.append((i * R_ + q, (i + 1) * R_ + q, (i + 1) * R_ + p, i * R_ + p))
    F.append(tuple(range(R_))); F.append(tuple(nx * R_ + q for q in range(R_))[::-1])
    o = mesh(name, V, F, m); o.location = (0, .9, 0); o.rotation_euler = (0, 0, math.radians(rz)); return o
B_ = {k: img('F' + k, k + '.png', .88, .62) for k in ('indigo', 'madder', 'cream', 'mustard')}
z = 0
for i, (k, n, w, dp, rz) in enumerate((('indigo', 2, 6.6, 4.4, 1.5), ('mustard', 1, 6.3, 4.2, -2.5), ('cream', 1, 6.2, 4.15, 1), ('madder', 2, 5.9, 4.0, -1))):
    for q in range(n): fold('Fold', w - .06 * q, dp - .05 * q, .27, z, B_[k], i * 7 + q * 3.1, rz + q * .5); z += .258

def smooth(p, n=10):
    o = []; q = [p[0]] + list(p) + [p[-1]]
    for a, b, c, d_ in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; o.append(tuple(max(0, .5 * (2 * y + (z_ - x) * t + (2 * x - 5 * y + 4 * z_ - w_) * t * t + (3 * y - x - 3 * z_ + w_) * t ** 3)) if i == 0 else .5 * (2 * y + (z_ - x) * t + (2 * x - 5 * y + 4 * z_ - w_) * t * t + (3 * y - x - 3 * z_ + w_) * t ** 3) for i, (x, y, z_, w_) in enumerate(zip(a, b, c, d_))))
    return o + [p[-1]]
# ------------------------------------------------ carved blocks
def flat(d):
    tk_ = re.findall(r'[MCQLVHZ]|-?[\d.]+', d); i = 0; P = []; x = y = 0; c = 'M'
    num = lambda k: [float(tk_[i + j]) for j in range(k)]
    while i < len(tk_):
        if tk_[i].isalpha(): c = tk_[i]; i += 1
        if c == 'Z': continue
        if c in 'ML': x, y = num(2); i += 2; P.append((x, y))
        elif c == 'V': y = num(1)[0]; i += 1; P.append((x, y))
        elif c == 'H': x = num(1)[0]; i += 1; P.append((x, y))
        elif c == 'C':
            a = num(6); i += 6; P += bez((x, y), a[:2], a[2:4], a[4:], 14)[1:]; x, y = a[4:]
        elif c == 'Q':
            a = num(4); i += 4; c1 = (x + 2 / 3 * (a[0] - x), y + 2 / 3 * (a[1] - y)); c2 = (a[2] + 2 / 3 * (a[0] - a[2]), a[3] + 2 / 3 * (a[1] - a[3])); P += bez((x, y), c1, c2, a[2:], 14)[1:]; x, y = a[2:]
    return P
def relief(par, polys, s, h, m, loc, off=0):
    cu = bpy.data.curves.new('Relief', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = h; cu.bevel_depth = .012; cu.bevel_resolution = 2; cu.offset = -.012
    for P in polys:
        if math.dist(P[0], P[-1]) < 1e-3: P = P[:-1]
        sp = cu.splines.new('POLY'); sp.points.add(len(P) - 1); sp.use_cyclic_u = True
        for k, (x, y) in enumerate(P): sp.points[k].co = (x * s, -y * s, 0, 1)
    cu.materials.append(m); o = put('Relief', cu, par); o.location = loc; return o
LO = json.load(open(TD + '/lotus.json'))
circ = lambda x, y, r, n=32: [(x + r * math.cos(6.2832 * k / n), y + r * math.sin(6.2832 * k / n)) for k in range(n)]
e = put('CarvedBlock', None); e.location = (3.94, -1.0, 1.40); e.rotation_euler = (math.radians(80), math.radians(0), math.radians(-17)); e.rotation_euler.rotate_axis('Z', math.radians(-4)); e.scale = (.84,) * 3
box('CB', (3.05, 3.05, .95), WOOD, (0, 0, -.5), e, .09)
box('CBr', (2.72, 2.72, .03), WOODD, (0, 0, -.03), e, .0)
polys = [flat(d) for r, d in LO if r != 'n']; res = [flat(d) for r, d in LO if r == 'n']
relief(e, polys, .0215, .09, INK, (0, -.02, .06)); relief(e, res, .0215, .02, WOODD, (0, -.02, .155))
relief(e, [circ(0, 0, 1.35, 4 * 1) and [(-1.38, -1.38), (1.38, -1.38), (1.38, 1.38), (-1.38, 1.38)], [(-1.28, -1.28), (1.28, -1.28), (1.28, 1.28), (-1.28, 1.28)]], 1, .09, INK, (0, 0, .06))
relief(e, [circ(sx * 1.02, sy * 1.02, q) for sx in (-1, 1) for sy in (-1, 1) for q in (.13,)] + [circ(sx * 1.02 + a * .26, sy * 1.02 + b_ * .26, .05) for sx in (-1, 1) for sy in (-1, 1) for a, b_ in ((-sx, 0), (0, -sy))], 1, .09, INK, (0, 0, .06))
# block mid-print on the left
e = put('PrintBlock', None); e.location = (-2.8, -2.45, .0); e.rotation_euler = (math.radians(0), math.radians(-5), math.radians(12)); e.scale = (.92,) * 3
box('PB', (2.0, 2.0, .8), WOOD, (0, 0, .62), e, .08); box('PBf', (1.8, 1.8, .22), INK, (0, 0, .13), e, .03)
box('PBg', (2.03, 2.03, .07), WOODD, (0, 0, .42), e, .02)
def up(o, loc=(0, 0, 0), sc=1): o.rotation_euler = (math.pi / 2, 0, 0); o.location = loc; o.scale = (sc,) * 3; return o
up(lathe('PBk', smooth([(.62, 1.0), (.60, 1.08), (.36, 1.2), (.26, 1.4), (.30, 1.6), (.5, 1.82), (.62, 2.08), (.58, 2.36), (.36, 2.55), (0, 2.6)]), WOOD, e, 128, 0))
up(lathe('PBr', [(.63, 1.0), (.66, 1.03), (.66, 1.09), (.6, 1.12)], BRP, e, 128, .005))

# ------------------------------------------------ dye bowls, pomegranate
def bowl(x, y, s, dye, body):
    e = put('Bowl', None); e.location = (x, y, 0); e.scale = (s,) * 3
    up(lathe('B', smooth([(0, 0), (.55, 0), (.58, .08), (.8, .2), (1.12, .6), (1.22, .95), (1.28, 1.0), (1.26, 1.05), (1.16, 1.02), (1.06, .7), (.7, .3), (0, .22)], 6), body, e, 160, 0))
    up(lathe('Dye', [(0, .86), (1.10, .86), (1.13, .88)], dye, e, 128, 0)); return e
bowl(-4.45, .1, 1.1, mat('DyeM', '#A11A0C', .05, Coat_Weight=1), BRASS)
bowl(2.6, -3.0, .6, mat('DyeI', '#0D1C70', .05, Coat_Weight=1), BRASS)
e = put('Anar', None); e.scale = (.78,) * 3; e.location = (-4.25, -2.4, .49); e.rotation_euler = (math.radians(-12), math.radians(24), 0)
AN = bump(mat('AnarM', '#A8211C', .35, Coat_Weight=.4), 22, .1, .02, colvar=('#8E1715', '#D0492A', 1.1))
up(lathe('A', smooth([(0, -.64), (.3, -.6), (.58, -.36), (.68, 0), (.6, .34), (.36, .56), (.2, .62), (.2, .72), (.3, .9)]), AN, e, 96, 0))
for k in range(6):
    a = k * 1.047; o = mesh('Cr', [(.2 * math.cos(a - .5), .2 * math.sin(a - .5), .66), (.2 * math.cos(a + .5), .2 * math.sin(a + .5), .66), (.38 * math.cos(a), .38 * math.sin(a), 1.02)], [(0, 1, 2)], AN, e)

# ------------------------------------------------ light: hard desert sun through neem leaves
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 5.2; sun.angle = math.radians(1.4); sun.color = (1, .87, .68)
sd = Vector((.60, .62, -.56)).normalized(); o = put('sun', sun); o.rotation_euler = sd.to_track_quat('-Z', 'Y').to_euler()
gb = mat('Gobo', '#203010', 1); c0 = Vector((0, 5.4, 6.2)) - sd * 9; qx = sd.cross(Vector((0, 0, 1))).normalized(); qz = qx.cross(sd).normalized()
def lf(x, z, L_, a):
    d_ = Vector((math.cos(a), math.sin(a))); p = Vector((-d_.y, d_.x)) * L_ * .16; c = Vector((x, z)); pts = [c, c + d_ * L_ * .4 + p, c + d_ * L_, c + d_ * L_ * .4 - p]
    o = mesh('gobo', [c0 + qx * v.x + qz * v.y for v in pts], [(0, 1, 2, 3)], gb, None, False); o.visible_camera = False; o.visible_glossy = False; o.visible_diffuse = False
for bx, bz, ba in ((-7.4, 3.5, -.35), (-7.2, 1.0, -.1), (7.6, 2.6, 3.5), (7.2, -1.5, 2.9), (-6.8, -2.8, .2)):
    for k in range(9):
        x = bx + .42 * k * math.cos(ba); zz = bz + .42 * k * math.sin(ba)
        for s in (-1, 1): lf(x, zz, 1.15 * (1 - .05 * k), ba + s * .95)
area((-9, -6, 11), (0, 0, 4.5), 3, 420, (1, .93, .82)); area((9.5, -3, 8), (0, 0, 4.8), 1.5, 480, (1, .86, .70), 9)
area((-8, -2, 5), (0, 0, 4.8), 1.0, 420, (.85, .94, 1), 9); area((0, -12, 13), (0, 0, 4), 7, 240, (.96, .97, 1))
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.52, .62, .72, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .24
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .36').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))').replace('cam.lens = 52', 'cam.lens = 52; cam.clip_end = 2000'))
