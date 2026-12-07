"""Monsoon Jaali poster: a carved sandstone window on the first rain. Watch head from the first poster, bespoke green jaali-tooled leather."""
import sys, bpy, bmesh
from mathutils import noise
SRC = open(r'D:\Watch Face Design\Posters\01. Mehendi Lines\scene.py', encoding='utf8').read()
M = '# ---------------------------------------------------------------- '
T8 = open(r'D:\Watch Face Design\Posters\08. Train Departure Board\set.py', encoding='utf8').read()
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#E9B08C', .07, 1"), ("'#C98668', .27, 1", "'#DDA07C', .24, 1"), ("'#1A0A05'", "'#08100E'")):
    assert a in watch, a
    watch = watch.replace(a, b)
exec(watch[:watch.index("path = bez((.62")])
OLD = open(r'D:\Watch Face Design\Posters\04. Chalk & Slate\set.py', encoding='utf8').read()
exec(OLD[OLD.index('def wood'):OLD.index('def chm')])
TD = sys.argv[4]
# ------------------------------------------------ bespoke strap: deep green calf, jaali tooled into the padding, tan saddle stitch, rose-gold end pieces
st = T8[T8.index('def tube'):T8.index('# ------------------------------------------------ helpers')]
for a, b in (("'#C9CED2', .25", "'#DDA47F', .24"), ("'#12275E'", "'#0E3B30'"), ("'#142C69'", "'#10463A'"), ("('#0E1F4E', '#1A3478', 1.6)", "('#0B3128', '#14493B', 1.2)"), ("('#10245A', '#1D3A86', 1.6)", "('#0D3C31', '#175444', 1.2)"),
             ("'#0A1330'", "'#3A1A0D'"), ("'#6F8FD6'", "'#D99A62'"), ('(.03, .026, .064)', '(.022, .02, .058)')):
    assert a in st, a
    st = st.replace(a, b)
def tool(m):
    t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']; b.inputs['Coat Weight'].default_value = .45; b.inputs['Coat Roughness'].default_value = .2
    uv = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); s = 1 / 1.0; mp.inputs['Scale'].default_value = (s, s / 1.7320508, 1); mp.inputs['Location'].default_value = (0, .2, 0); L.new(uv.outputs['UV'], mp.inputs[0])
    i = n.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(TD + '/tool.png'); i.image.colorspace_settings.name = 'Non-Color'; L.new(mp.outputs[0], i.inputs[0])
    u = n.new('ShaderNodeBump'); u.invert = True; u.inputs['Strength'].default_value = .9; u.inputs['Distance'].default_value = .035; L.new(i.outputs[0], u.inputs['Height'])
    p = b.inputs['Normal'].links[0].from_socket; L.new(p, u.inputs['Normal']); L.new(u.outputs[0], b.inputs['Normal'])
    src = b.inputs['Base Color'].links[0].from_socket; mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[7].default_value = lin('#04150F'); L.new(i.outputs[0], mx.inputs[0]); L.new(src, mx.inputs[6]); L.new(mx.outputs[2], b.inputs['Base Color'])
exec(st.replace("o = mesh('Strap'", "tool(LEA2)\no = mesh('Strap'", 1))
def smooth(p, n=8):
    o = []; q = [p[0]] + list(p) + [p[-1]]
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; o.append(tuple(.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w_) * t * t + (3 * y - x - 3 * z + w_) * t ** 3) for x, y, z, w_ in zip(a, b, c, e)))
    return o + [tuple(p[-1])]
# ------------------------------------------------ materials
def stone(name, c0, c1, wet=.3, sc=.5):
    m = bump(bump(mat(name, c0, .74, Specular_IOR_Level=.3, Coat_Weight=wet, Coat_Roughness=.3), 55, .55, .022), 7, .5, .07); t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    co = n.new('ShaderNodeTexCoord'); ge = n.new('ShaderNodeNewGeometry')
    def nz(scale, sx=(1, 1, 1), det=8):
        mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = sx; L.new(ge.outputs['Position'], mp.inputs[0]); q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = scale; q.inputs['Detail'].default_value = det; L.new(mp.outputs[0], q.inputs['Vector']); return q.outputs['Fac']
    def ramp(f, a, b_, c, d):
        q = n.new('ShaderNodeValToRGB'); e = q.color_ramp.elements; e[0].position = a; e[1].position = b_; e[0].color = lin(c); e[1].color = lin(d); L.new(f, q.inputs[0]); return q.outputs[0]
    def mul(x, y, f=1):
        q = n.new('ShaderNodeMix'); q.data_type = 'RGBA'; q.blend_type = 'MULTIPLY'; q.inputs[0].default_value = f; L.new(x, q.inputs[6]); L.new(y, q.inputs[7]); return q.outputs[2]
    base = ramp(nz(sc, (1, 1, 1.8)), .3, .7, c1, c0)                       # bedding variation
    base = mul(base, ramp(nz(1.1, (1.6, 1, .22)), .38, .62, '#8C7A74', '#FFFFFF'), .5)   # rain-dark streaks
    base = mul(base, ramp(nz(38, (1, 1, 1), 3), .35, .6, '#B49A90', '#FFFFFF'), .8)      # grain
    L.new(base, b.inputs['Base Color']); return m
SAND = stone('Sandstone', '#C68069', '#A05F4C', .04); SANDD = stone('SandDark', '#A0624F', '#7C4536', .06); FLOOR = stone('WetFloor', '#6E4236', '#492820', 1, .35)
FLOOR.node_tree.nodes['Principled BSDF'].inputs['Coat Roughness'].default_value = .06
BRASS = brushed('Brass', '#D9A247', .18, 6, 60, 6, .08)
WATER = mat('Water', '#0C2A2C', .02, Specular_IOR_Level=.8, Coat_Weight=1, Coat_Roughness=.02)
DROP = mat('Drop', '#E8FFFB', .02, Transmission_Weight=1, IOR=1.33)
# ------------------------------------------------ the storm outside
v = bpy.data.materials.new('View'); v.use_nodes = True; t = v.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Specular IOR Level'].default_value = 0; b.inputs['Emission Strength'].default_value = 1.0
i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(TD + '/view.png'); t.links.new(i.outputs[0], b.inputs['Emission Color'])
o = mesh('View', [(-24, 70, -20), (24, 70, -20), (24, 70, 22), (-24, 70, 22)], [(0, 1, 2, 3)], v, None, False); uv = o.data.uv_layers.new()
for k, p in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[k].uv = p
rm = bpy.data.materials.new('Rain'); rm.use_nodes = True; t = rm.node_tree; t.nodes.clear(); no = t.nodes.new('ShaderNodeOutputMaterial'); mx = t.nodes.new('ShaderNodeMixShader'); tr = t.nodes.new('ShaderNodeBsdfTransparent'); em = t.nodes.new('ShaderNodeEmission')
em.inputs[0].default_value = lin('#DDF6F0'); em.inputs[1].default_value = 1.1; mx.inputs[0].default_value = .42
for a, b in ((tr.outputs[0], mx.inputs[1]), (em.outputs[0], mx.inputs[2]), (mx.outputs[0], no.inputs[0])): t.links.new(a, b)
V = []; F = []
for _ in range(900):
    y = random.uniform(8, 34); k = (y + 24) / 29.4; x = random.uniform(-7, 7) * k; z = 7.2 + random.uniform(-8, 5) * k; l = random.uniform(.7, 2.0) * k; w_ = .010 * k * random.uniform(.6, 1.5); p = len(V)
    V += [(x, y, z), (x + w_, y, z), (x + w_ - l * .16, y, z - l), (x - l * .16, y, z - l)]; F.append((p, p + 1, p + 2, p + 3))
o = mesh('Rain', V, F, rm, None, False); o.visible_shadow = False
# ------------------------------------------------ carved screen: scalloped arch + petal lattice
YW, RX, SP_, RY, SILL = 5.4, 4.15, 5.9, 3.0, -.4
nodes = [(RX * math.cos(math.pi * (1 - k / 11)), SP_ + RY * math.sin(math.pi * (1 - k / 11))) for k in range(12)]
def arch(e):
    N = [(x + x / (math.hypot(x, z - SP_) or 1) * e, z + (z - SP_) / (math.hypot(x, z - SP_) or 1) * e) for x, z in nodes]
    P = [(-RX - e, SILL), (-RX - e, SP_)]
    for k in range(1, 12):
        (a, b), (x, z) = N[k - 1], N[k]; c = math.hypot(x - a, z - b)
        if k == 6: P += bez((a, b), (a + .0, b + .34), (-.2, b + .34), (0, b + .8), 16)[1:] + bez((0, b + .8), (.2, b + .34), (x, z + .34), (x, z), 16)[1:]
        else:
            r = c * .54; ux, uz = (x - a) / c, (z - b) / c; h = math.sqrt(r * r - c * c / 4); cx_, cz = (a + x) / 2 + uz * h, (b + z) / 2 - ux * h
            a0 = math.atan2(b - cz, a - cx_); a1 = math.atan2(z - cz, x - cx_)
            while a1 > a0: a1 -= 2 * math.pi
            P += [(cx_ + r * math.cos(a0 + (a1 - a0) * q / 16), cz + r * math.sin(a0 + (a1 - a0) * q / 16)) for q in range(1, 17)]
    return P + [(RX + e, SILL)]
def inside(x, z, m):
    if z < SP_: return abs(x) < RX + m
    return math.hypot(x / (RX + m + .3), (z - SP_) / (RY + m + .3)) < 1 or (abs(x) < .4 + m and z < SP_ + RY + 1 + m)
ALF = (4.95, 10.45)
holes = []; A = .45
def ok(x, z):
    if inside(x, z, .34): return False
    if abs(x) < ALF[0] - .22: return z < ALF[1] - .22 and z > SP_
    return abs(x) > ALF[0] + .3 and -.2 < z < ALF[1] - .22
for j in range(-3, 20):
    for q in range(-10, 11):
        x = q * 2 * A + (A if j % 2 else 0); z = -.4 + j * A * 1.7320508
        for k in range(6):
            a = (k + .5) * math.pi / 3; s, c = math.sin(a), math.cos(a); f = lambda t_, w_: (x + s * t_ - c * w_, z + c * t_ + s * w_)
            P = bez(f(A * .2, 0), f(A * .36, A * .27), f(A * .66, A * .27), f(A * .86, 0), 10)[:-1] + bez(f(A * .86, 0), f(A * .66, -A * .27), f(A * .36, -A * .27), f(A * .2, 0), 10)[:-1]
            if all(ok(*p) for p in P): holes.append(P)
        for v_ in (1, -1):
            X, Z = x + A, z + v_ * A * .577; P = [(X + A * .36 * math.sin(m_ * 2.0944 + (0 if v_ > 0 else math.pi)), Z + A * .36 * math.cos(m_ * 2.0944 + (0 if v_ > 0 else math.pi))) for m_ in range(3)]
            if all(ok(*p) for p in P): holes.append(P)
def curve(polys, ex, m, y, bev=.02, name='Wall'):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = ex; cu.bevel_depth = bev; cu.bevel_resolution = 2
    for P in polys:
        s = cu.splines.new('POLY'); s.points.add(len(P) - 1); s.use_cyclic_u = True
        for k, (x, z) in enumerate(P): s.points[k].co = (x, z, 0, 1)
    cu.materials.append(m); o = put(name, cu); o.location = (0, y, 0); o.rotation_euler = (math.pi / 2, 0, 0); return o
curve([[(-12, -1), (12, -1), (12, 17), (-12, 17)], arch(0)] + holes, .22, SAND, YW + .24)
curve([arch(.36), arch(0)], .16, SAND, YW - .06, .03, 'ArchOrder')
tube('ArchRoll', [(x, YW - .2, z) for x, z in arch(.36)], .075, SANDD)
for w0, w1 in ((4.95, 5.2),):
    curve([[(-w1, SILL), (-w1, ALF[1] + .25), (w1, ALF[1] + .25), (w1, SILL), (w0, SILL), (w0, ALF[1]), (-w0, ALF[1]), (-w0, SILL)]], .1, SANDD, YW - .04, .04, 'Alfiz')
# lintel: bead course + inlaid lettering
bd = ball(SANDD)
for k in range(-30, 31):
    for z in (10.98, 13.95):
        o = put('Bead', bd); o.location = (k * .3, YW - .02, z); o.scale = (.11,) * 3
tube('Fillet', [(-12, YW - .02, 11.2), (12, YW - .02, 11.2)], .05, SANDD); tube('Fillet', [(-12, YW - .02, 13.73), (12, YW - .02, 13.73)], .05, SANDD)
INL = mat('MarbleInlay', '#FBF3E4', .3, Coat_Weight=.5, Coat_Roughness=.1); t = INL.node_tree; b = t.nodes['Principled BSDF']; i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(TD + '/title.png')
t.links.new(i.outputs[1], b.inputs['Alpha']); b.inputs['Emission Color'].default_value = lin('#FBF3E4'); b.inputs['Emission Strength'].default_value = .10
SH = mat('InlayCut', '#2A0F08', .9); t = SH.node_tree; i2 = t.nodes.new('ShaderNodeTexImage'); i2.image = i.image; t.links.new(i2.outputs[1], t.nodes['Principled BSDF'].inputs['Alpha'])
def decal(m, dx, dz, y):
    w_, h = 9.9, 2.97; x0 = -w_ / 2 + dx; z0 = 10.80 + dz
    o = mesh('Title', [(x0, y, z0), (x0 + w_, y, z0), (x0 + w_, y, z0 + h), (x0, y, z0 + h)], [(0, 1, 2, 3)], m, None, False); uv = o.data.uv_layers.new(); o.visible_shadow = False
    for k, p in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[k].uv = p
decal(SH, -.02, .025, YW - .012); decal(INL, 0, 0, YW - .02)
# drops hanging from seven of the ten cusps, as on the face
for k, (x, z) in enumerate(nodes[1:11]):
    if k < 7:
        s = .34; prof = smooth([(0, 0), (.05, -.18), (.2, -.5), (.34, -.82), (.3, -1.08), (.15, -1.2), (0, -1.22)], 8)
        o = lathe('Drop', [(max(0, r), y) for r, y in prof], DROP, None, 64, 0); o.rotation_euler = (math.pi / 2, 0, 0); o.scale = (s, s, s); o.location = (x, YW - .1, z - .02)
# ------------------------------------------------ wet floor, puddle, plinth
def slab(name, x0, x1, y0, y1, z, m, amp):
    V = []; F = []; nx, ny = 160, 100
    for j in range(ny + 1):
        for q in range(nx + 1):
            x = x0 + (x1 - x0) * q / nx; y = y0 + (y1 - y0) * j / ny; V.append((x, y, z + amp * noise.noise((x * .35, y * .35, 2))))
    for j in range(ny):
        for q in range(nx): p = j * (nx + 1) + q; F.append((p, p + 1, p + nx + 2, p + nx + 1))
    return mesh(name, V, F, m)
slab('Floor', -14, 14, -12, 5.4, 0, FLOOR, .012)
mesh('Puddle', [(-14, -12, -.005), (14, -12, -.005), (14, 5.4, -.005), (-14, 5.4, -.005)], [(0, 1, 2, 3)], WATER)
box('Curb', (26, .9, .34), SANDD, (0, 5.0, .1), None, .06)
box('Plinth1', (6.9, 4.7, .42), SANDD, (0, .9, .21), None, .07); box('Plinth2', (6.2, 4.1, .62), SAND, (0, .9, .72), None, .05); box('Plinth3', (6.6, 4.4, .32), SANDD, (0, .9, 1.19), None, .07)
for k in range(-7, 8):  # lotus-petal course
    P = bez((-.17, 0), (-.22, .28), (-.1, .42), (0, .5), 10) + bez((0, .5), (.1, .42), (.22, .28), (.17, 0), 10)[1:]
    o = curve([P], .03, SANDD, 0, .02, 'Petal'); o.location = (k * .4, .9 - 2.07, .46)
# splash rings
for _ in range(120):
    x = random.uniform(-6, 6); y = random.uniform(-4.5, -1.6); s = random.uniform(.02, .06)
    if random.random() < .5: x = random.uniform(-3.1, 3.1); y = random.uniform(-1.2, -.5); z = 1.35
    else: z = .03
    o = put('Bead', ball(DROP) if _ == 0 else bpy.data.objects['Bead0'].data); o.name = 'Bead0' if _ == 0 else 'BeadW'; o.location = (x, y, z); o.scale = (s, s, s * .55)
# ------------------------------------------------ creeper, jasmine
LFM = []
for k, (c0, c1) in enumerate((('#2E9A3C', '#1B6A2C'), ('#58BE46', '#2F8A38'), ('#1F7A38', '#135226'))):
    m = bump(mat('Leaf%d' % k, c0, .3, Coat_Weight=.9, Coat_Roughness=.07, Transmission_Weight=0), 3, .1, .03, colvar=(c1, c0, 1.2)); LFM.append(m)
RIB = mat('Rib', '#A6DE7E', .4); STEM = bump(mat('Stem', '#3E7A34', .45), 20, .2, .02); BOAT = bump(mat('Paper', '#F4EFE2', .75), 30, .06, .01); JAS = mat('Jasmine', '#FFFDF2', .4, Subsurface_Weight=.2); JC = mat('JC', '#F2C94C', .5)
def leafmesh(m, sd):
    V = []; F = []; nt = 20; nw = 8
    for a in range(nt + 1):
        t = a / nt; w_ = .62 * (math.sin(math.pi * min(1, t ** .62)) ** .75 if 0 < t < 1 else 0) * (1 - .25 * t); back = -.16 * (1 - t) ** 6
        for q in range(nw + 1):
            s = q / nw * 2 - 1; x = s * w_; y = t * 1.5 + back * abs(s) * 1.2 * (1 if t < .4 else 0)
            V.append((x, y, .16 * abs(s) ** 1.3 * w_ / .6 - .34 * t * t + .025 * math.sin(9 * t + sd) * abs(s)))
    for a in range(nt):
        for q in range(nw): p = a * (nw + 1) + q; F.append((p, p + 1, p + nw + 2, p + nw + 1))
    me = bpy.data.meshes.new('Leaf'); me.from_pydata(V, [], F); me.shade_smooth(); me.materials.append(m); me.materials.append(RIB); return me
LV = [(leafmesh(m, k), k) for k, m in enumerate(LFM)]
def ribobj(par):
    tube('RibT', [(0, t * 1.5, -.34 * t * t + .012) for t in [q / 12 for q in range(13)]], .016, RIB, par, lambda u: 1 - .7 * u)
    for t0 in (.22, .42, .62):
        for s in (-1, 1): tube('RibS', [(0, t0 * 1.5, -.34 * t0 ** 2 + .012), (s * .2, t0 * 1.5 + .16, -.34 * (t0 + .1) ** 2 + .05), (s * .34 * (1.15 - t0), t0 * 1.5 + .3, -.34 * (t0 + .2) ** 2 + .09)], .009, RIB, par)
def leafat(p, d, nrm, s):
    o = put('Leaf', random.choice(LV)[0]); y = Vector(d).normalized(); z = (Vector(nrm) - y * Vector(nrm).dot(y)).normalized(); x = y.cross(z)
    from mathutils import Matrix
    mt = Matrix((x, y, z)).transposed().to_4x4(); mt.translation = Vector(p); o.matrix_world = mt @ Matrix.Scale(s, 4); ribobj(o); return o
PT = []
for a in range(11):
    t = a / 10; w_ = .2 * math.sin(math.pi * min(1, (t + .06) ** .8)) ** .7
    for s in (-1, 0, 1): PT.append((s * w_, t * .62, .1 * t - .12 * t * t + .05 * abs(s)))
pf = [(a * 3 + s, a * 3 + s + 1, a * 3 + s + 4, a * 3 + s + 3) for a in range(10) for s in range(2)]
def jas(p, s, tilt=(0, 0)):
    e = put('Jas', None); e.location = p; e.scale = (s,) * 3; e.rotation_euler = (math.radians(tilt[0]), math.radians(tilt[1]), random.random() * 6)
    for k in range(5): o = mesh('JP', PT, pf, JAS, e); o.rotation_euler = (math.radians(14), 0, k * 2 * math.pi / 5); md = o.modifiers.new('s', 'SUBSURF'); md.levels = md.render_levels = 1
    o = put('JC', JCb, e); o.location = (0, 0, .06); o.scale = (.07,) * 3
JCb = ball(JC)
def creep(ctrl, n, s0, s1, side=1, nrm=(0, -1, .25), up_=.25):
    P = smooth(ctrl, 14); tube('Creeper', P, .055, STEM, None, lambda u: 1 - .5 * u)
    for k in range(n):
        i_ = int((k + .6) / n * (len(P) - 2)); p = Vector(P[i_]); q = (Vector(P[i_ + 1]) - p).normalized(); nv = Vector(nrm); sd = q.cross(nv).normalized() * (1 if k % 2 else -1) * side
        d = sd + q * .45 + Vector((0, 0, -up_)) + nv * .25; b_ = p + sd * .22 + nv * .12; tube('Petiole', [tuple(p), tuple(p + sd * .12 + nv * .08), tuple(b_)], .022, STEM); leafat(b_, d, nv + Vector((random.uniform(-.3, .3), 0, random.uniform(-.1, .3))), s0 + (s1 - s0) * k / n)
creep([(6.5, 4.6, .2), (5.9, 4.9, 1.6), (5.2, 4.95, 3.0), (5.7, 4.98, 4.6), (5.15, 4.98, 6.2), (5.5, 4.98, 7.8), (4.9, 4.98, 9.0), (5.0, 4.98, 10.1)], 17, .95, .5)
creep([(-6.6, 4.6, .4), (-5.8, 4.9, 1.5), (-5.2, 4.95, 2.7), (-5.5, 4.98, 3.9), (-5.15, 4.98, 5.0)], 9, .95, .5)
creep([(6.6, 2.6, .5), (5.4, 1.2, .35), (4.4, -.6, .25), (4.0, -1.8, .2)], 7, 1.0, .65, 1, (0, -.45, 1), -.25)
for p, s, tl in (((5.35, 4.5, 3.9), .8, (70, 10)), ((5.6, 4.5, 6.9), .65, (75, -10)), ((-5.35, 4.5, 3.3), .75, (70, 10)), ((4.95, -1.0, .5), .7, (25, 10))): jas(p, s, tl)
# ------------------------------------------------ brass bowl of rainwater with jasmine; paper boat
e = put('Bowl', None); e.location = (3.55, -3.0, 0); e.scale = (1.02,) * 3
up(lathe('B', smooth([(0, .0), (.55, 0), (.6, .06), (.62, .12), (1.0, .3), (1.22, .58), (1.26, .72), (1.42, .78), (1.42, .83), (1.22, .82), (1.1, .6), (.8, .35), (0, .24)], 6), BRASS, e, 160, 0)); up(lathe('Wt', [(0, .7), (1.16, .7)], WATER, e, 128, 0))
for x, y, s in ((3.2, -3.35, .62), (3.95, -3.2, .72), (3.5, -2.6, .55), (4.2, -2.75, .4)): jas((x, y, .78), s, (-8, 6))
B = [(-1.55, 0, .86), (1.55, 0, .86), (-.82, 0, 0), (.82, 0, 0), (0, -.62, .56), (0, .62, .56), (-.72, 0, .42), (.72, 0, .42), (0, -.3, .42), (0, .3, .42), (0, 0, 1.36)]
o = mesh('Boat', B, [(0, 2, 4), (2, 3, 4), (3, 1, 4), (0, 5, 2), (2, 5, 3), (3, 5, 1), (6, 8, 10), (8, 7, 10), (7, 9, 10), (9, 6, 10), (0, 4, 6), (4, 1, 7), (4, 7, 8), (4, 8, 6), (0, 6, 5), (5, 7, 1), (5, 9, 7), (5, 6, 9)], BOAT, None, False)
o.location = (-3.05, -3.0, -.03); o.rotation_euler = (math.radians(3), math.radians(-3), math.radians(-24)); o.scale = (1.0,) * 3
sl = o.modifiers.new('s', 'SOLIDIFY'); sl.thickness = .018; bv = o.modifiers.new('b', 'BEVEL'); bv.width = .008; bv.segments = 2
# ------------------------------------------------ light: cool storm from the window, warm lamp indoors
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
area((-8, -8, 12), (0, 2, 6), 5, 1250, (1, .86, .70)); area((10, -4, 8), (0, 0, 5), 1.4, 420, (1, .78, .58), 9)
area((-8, -1, 5), (0, 0, 5), 1.0, 420, (.72, .95, .98), 9); area((0, -13, 13), (0, 0, 5), 9, 380, (1, .93, .86))
area((0, 9, 9), (0, 0, 4.5), 6, 900, (.70, .92, .95)); area((0, -9, 14), (0, 5.4, 12), 4, 260, (1, .88, .74), 1)
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.42, .55, .58, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .22
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .5').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))').replace('cam.lens = 52', 'cam.lens = 52; cam.clip_end = 2000').replace('exposure = .15', 'exposure = .3'))
