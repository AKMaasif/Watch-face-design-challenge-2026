"""Silk Weave poster: a Kanchipuram silk on display, with zari reels, a weaver's shuttle and jasmine. Gold watch on an aubergine croc-grain strap."""
import sys, bpy, bmesh
from mathutils import noise
PO = 'D:/Watch Face Design/Posters/'
SRC = open(PO + '01. Mehendi Lines/scene.py', encoding='utf8').read(); M = '# ---------------------------------------------------------------- '
T8 = open(PO + '08. Train Departure Board/set.py', encoding='utf8').read()
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#EDC06A', .07, 1"), ("'#C98668', .27, 1", "'#DDAE5A', .23, 1"), ("'#1A0A05'", "'#140410'")):
    assert a in watch, a
    watch = watch.replace(a, b)
exec(watch[:watch.index("path = bez((.62")])
OLD = open(PO + '04. Chalk & Slate/set.py', encoding='utf8').read(); exec(OLD[OLD.index('def wood'):OLD.index('def chm')])
TD = sys.argv[4]
st = T8[T8.index('def tube'):T8.index('# ------------------------------------------------ helpers')]
for a, b in (("'#C9CED2', .25", "'#E2B45E', .22"), ("'#12275E'", "'#3A0C33'"), ("'#142C69'", "'#360B30'"), ("('#0E1F4E', '#1A3478', 1.6)", "('#320A2C', '#48113F', 1.2)"), ("('#10245A', '#1D3A86', 1.6)", "('#2C0827', '#430F3B', 1.2)"),
             ("'#0A1330'", "'#1C0517'"), ("'#6F8FD6'", "'#E0B056'"), ('(.03, .026, .064)', '(.022, .02, .056)')):
    assert a in st, a
    st = st.replace(a, b)
# croc: smooth glazed leather instead of pebble
st = st.replace("50, .8, .022, 2, 'VORO'", "90, .12, .006, 2, 'VORO'").replace("44, .85, .026, 2, 'VORO'", "90, .1, .006, 2, 'VORO'")
def tool(m):
    t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']; b.inputs['Coat Weight'].default_value = .8; b.inputs['Coat Roughness'].default_value = .14; b.inputs['Roughness'].default_value = .34
    uv = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.25, .25, 1); mp.inputs['Location'].default_value = (.5, 0, 0); L.new(uv.outputs['UV'], mp.inputs[0])
    i = n.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(TD + '/tool.png'); i.image.colorspace_settings.name = 'Non-Color'; L.new(mp.outputs[0], i.inputs[0])
    u = n.new('ShaderNodeBump'); u.invert = True; u.inputs['Strength'].default_value = 1; u.inputs['Distance'].default_value = .03; L.new(i.outputs[0], u.inputs['Height'])
    p = b.inputs['Normal'].links[0].from_socket; L.new(p, u.inputs['Normal']); L.new(u.outputs[0], b.inputs['Normal']); L.new(u.outputs[0], b.inputs['Coat Normal'])
    src = b.inputs['Base Color'].links[0].from_socket; mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[7].default_value = lin('#12030F'); L.new(i.outputs[0], mx.inputs[0]); L.new(src, mx.inputs[6]); L.new(mx.outputs[2], b.inputs['Base Color'])
exec(st.replace("o = mesh('Strap'", "tool(LEA2)\no = mesh('Strap'", 1))
def smooth(p, n=8):
    o = []; q = [p[0]] + list(p) + [p[-1]]
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; o.append(tuple(.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w_) * t * t + (3 * y - x - 3 * z + w_) * t ** 3) for x, y, z, w_ in zip(a, b, c, e)))
    return o + [tuple(p[-1])]
def silk(name, tex, sc=1):
    m = mat(name, '#5E0F2E', .4, Sheen_Weight=.35, Sheen_Roughness=.3, Specular_IOR_Level=.4); m.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value = lin('#FF8FB5')
    t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    c = n.new('ShaderNodeTexImage'); c.image = bpy.data.images.load(f'{TD}/{tex}_c.png'); k = n.new('ShaderNodeTexImage'); k.image = bpy.data.images.load(f'{TD}/{tex}_m.png'); k.image.colorspace_settings.name = 'Non-Color'
    L.new(c.outputs[0], b.inputs['Base Color'])
    mr = n.new('ShaderNodeMapRange'); mr.inputs[4].default_value = .78; L.new(k.outputs[0], mr.inputs[0]); L.new(mr.outputs[0], b.inputs['Metallic'])
    rr = n.new('ShaderNodeMapRange'); rr.inputs[3].default_value = .42; rr.inputs[4].default_value = .34; L.new(k.outputs[0], rr.inputs[0]); L.new(rr.outputs[0], b.inputs['Roughness'])
    uv = n.new('ShaderNodeTexCoord'); prev = None
    for sx, sy in ((sc * 60, sc * 900), (sc * 900, sc * 60)):
        mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (sx, sy, 1); L.new(uv.outputs['UV'], mp.inputs[0]); q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 1; q.inputs['Detail'].default_value = 2; L.new(mp.outputs[0], q.inputs['Vector'])
        u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .3; u.inputs['Distance'].default_value = .012; L.new(q.outputs[0], u.inputs['Height'])
        if prev: L.new(prev, u.inputs['Normal'])
        prev = u.outputs[0]
    L.new(prev, b.inputs['Normal']); return m
def grid(name, nu, nv, f, m):
    V = [f(i / nu, j / nv) for j in range(nv + 1) for i in range(nu + 1)]; F = [(j * (nu + 1) + i, j * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i + 1, (j + 1) * (nu + 1) + i) for j in range(nv) for i in range(nu)]
    o = mesh(name, V, F, m); uv = o.data.uv_layers.new()
    for lp in o.data.loops: uv.data[lp.index].uv = ((lp.vertex_index % (nu + 1)) / nu, (lp.vertex_index // (nu + 1)) / nv)
    return o
# ------------------------------------------------ hanging silk
def hang(u, v):
    x = -10 + 20 * u; z = -1 + 17 * v; calm = .35 + .65 * min(1, abs(x) / 6.5) if z > 10.3 else .55 + .45 * min(1, abs(x) / 6)
    y = 5.1 - calm * (.26 * math.sin(x * 1.75 + .5 + .04 * z) + .10 * math.sin(x * 3.9 + 1.3 + .06 * z) + .06 * math.sin(x * 7.3 + z * .1))
    return (x, y, z)
grid('Hang', 500, 120, hang, silk('SilkWall', 'wall'))
# ------------------------------------------------ rosewood table
ROSE = brushed('Rosewood', '#2E0D10', .3, 2, 40, 2, .05); b = ROSE.node_tree.nodes['Principled BSDF']; b.inputs['Metallic'].default_value = 0; b.inputs['Coat Weight'].default_value = .7; b.inputs['Coat Roughness'].default_value = .12
mesh('Table', [(-14, -14, 0), (14, -14, 0), (14, 6, 0), (-14, 6, 0)], [(0, 1, 2, 3)], ROSE)
# ------------------------------------------------ plinth draped in silk
PW, PT, PF, PB = 3.35, 1.42, -2.0, 4.0
prof = [(PB, PT)]
pl = [(PB, PT), (PF + .2, PT)] ; arc_ = [(PF + .2 - .2 * math.sin(a * math.pi / 24), PT - .2 + .2 * math.cos(a * math.pi / 24)) for a in range(13)]
line = [(PB + (PF + .2 - PB) * k / 60, PT) for k in range(60)] + arc_ + [(PF - .0, PT - .2 - (PT - .22) * k / 40) for k in range(1, 41)]
dl = [0]
for a, b_ in zip(line, line[1:]): dl.append(dl[-1] + math.dist(a, b_))
def drape(u, v):
    q = (1 - v) * dl[-1]; i = min(max(j for j in range(len(dl)) if dl[j] <= q), len(line) - 2); f = (q - dl[i]) / (dl[i + 1] - dl[i]); y = line[i][0] + (line[i + 1][0] - line[i][0]) * f; z = line[i][1] + (line[i + 1][1] - line[i][1]) * f
    x = -PW + 2 * PW * u; dr = max(0, (PT - z) / PT)
    y -= dr * (.10 + .13 * math.sin(x * 3.1 + .6) + .06 * math.sin(x * 6.7 + 2)) ; x *= 1 + .02 * dr
    z += .012 * noise.noise((x * .9, y * .9, 3)) * (1 - dr)
    return (x, y, z)
SC = silk('SilkDrape', 'cloth'); o = grid('Drape', 260, 220, drape, SC)
s_ = o.data.uv_layers[0]
for lp in s_.data: lp.uv = ((lp.uv[0] - .5) * 2 * PW / 8 + .5 - .0375 * 0, lp.uv[1] * dl[-1] / 9)
box('PlinthCore', (2 * PW - .12, PB - PF - .1, PT - .04), ROSE, (0, (PB + PF) / 2 + .04, (PT - .04) / 2), None, .06)
# ------------------------------------------------ zari reels
ZARI = mat('Zari', '#EFC163', .26, 1); t = ZARI.node_tree; n = t.nodes; tc = n.new('ShaderNodeTexCoord'); wv = n.new('ShaderNodeTexWave'); wv.bands_direction = 'Z'; wv.inputs['Scale'].default_value = 9; wv.inputs['Distortion'].default_value = .4; t.links.new(tc.outputs['Object'], wv.inputs[0])
ub = n.new('ShaderNodeBump'); ub.inputs['Strength'].default_value = .9; ub.inputs['Distance'].default_value = .03; t.links.new(wv.outputs[0], ub.inputs['Height']); t.links.new(ub.outputs[0], n['Principled BSDF'].inputs['Normal'])
WOOD = brushed('Reel', '#471B10', .3, 3, 3, 26, .1); WOOD.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0; WOOD.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .5
CRIM = mat('SilkThread', '#B0133F', .35, Sheen_Weight=.6);
def reel(x, y, z, s, m, rot=None):
    e = put('Reel', None); e.location = (x, y, z); e.scale = (s,) * 3
    if rot: e.rotation_euler = rot
    for P_, mm in (([(0, 0), (.62, 0), (.66, .04), (.66, .12), (.6, .18), (.42, .22), (.3, .24)], WOOD), ([(.3, 2.26), (.42, 2.28), (.6, 2.32), (.66, 2.38), (.66, 2.46), (.62, 2.5), (.16, 2.5), (.13, 2.3)], WOOD)):
        o = lathe('F', P_, mm, e, 128, .01); o.rotation_euler = (0, 0, 0); o.matrix_local = __import__('mathutils').Matrix.Rotation(math.pi / 2, 4, 'X')
    pr = [(.3, .2)] + [(.46 + .10 * math.sin(math.pi * k / 40) ** .6 + .006 * (k % 2), .24 + 2.0 * k / 40) for k in range(41)] + [(.3, 2.3)]
    o = lathe('Th', pr, m, e, 128, .002); o.matrix_local = __import__('mathutils').Matrix.Rotation(math.pi / 2, 4, 'X')
ZTH = mat('ZariWound', '#EFC163', .25, 1)
def wound(m):
    t = m.node_tree; n = t.nodes; tc = n.new('ShaderNodeTexCoord'); wv = n.new('ShaderNodeTexWave'); wv.bands_direction = 'Y'; wv.inputs['Scale'].default_value = 8; wv.inputs['Distortion'].default_value = .25; t.links.new(tc.outputs['Object'], wv.inputs[0]); ub = n.new('ShaderNodeBump'); ub.inputs['Strength'].default_value = 1; ub.inputs['Distance'].default_value = .03; t.links.new(wv.outputs[0], ub.inputs['Height']); t.links.new(ub.outputs[0], n['Principled BSDF'].inputs['Normal'])
wound(ZTH); wound(CRIM)
reel(-4.75, 1.6, 0, 1.35, ZTH); reel(-5.9, .2, 0, 1.05, CRIM); reel(-4.5, -1.2, 0, .95, ZTH)
reel(5.1, 2.0, 0, 1.15, CRIM); reel(6.1, .8, 0, .9, ZTH)
# loose zari thread across the table to the shuttle
tube('ZThread', smooth([(-4.1, -1.5, .9), (-3.4, -1.9, .4), (-2.8, -3.2, .03), (-1.6, -4.0, .03), (-.4, -3.3, .03), (.6, -3.5, .03), (1.6, -3.9, .05), (2.6, -3.35, .28)], 16), .022, ZTH)
# ------------------------------------------------ weaver's shuttle
e = put('Shuttle', None); e.location = (3.5, -3.1, .34); e.rotation_euler = (0, math.radians(2), math.radians(16)); e.scale = (1.0,) * 3
V = []; F = []; nu, nv = 90, 28
for i in range(nu + 1):
    a = i / nu * 2 - 1; r = .36 * max(0, 1 - abs(a) ** 2.2) ** .75
    for k in range(nv): q = 2 * math.pi * k / nv; V.append((a * 2.2, r * 1.15 * math.cos(q), r * .85 * math.sin(q)))
for i in range(nu):
    for k in range(nv): p = (k + 1) % nv; F.append((i * nv + k, i * nv + p, (i + 1) * nv + p, (i + 1) * nv + k))
SHW = brushed('ShuttleWood', '#54210F', .3, 3, 30, 30, .1); SHW.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0; SHW.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .8
o = mesh('ShB', V, F, SHW, e); o.data.materials.append(COPPER)
for p in o.data.polygons: p.material_index = 1 if abs(p.center.x) > 1.66 else 0
DK = mat('ShIn', '#1A0608', .6)
o = put('Slot', ball(DK), e); o.scale = (1.02, .24, .13); o.location = (0, 0, .185)
o = put('Pirn', ball(ZTH), e); o.scale = (.86, .15, .12); o.location = (0, 0, .23)
tube('Rim', [(1.04 * math.cos(q * math.pi / 40), .26 * math.sin(q * math.pi / 40), .29 - .10 * abs(math.cos(q * math.pi / 40)) ** 3 + .0) for q in range(81)], .022, COPPER, e)
# ------------------------------------------------ jasmine garland
BUD = mat('Bud', '#FFFBEA', .45, Subsurface_Weight=.3, Subsurface_Scale=.1); STM = mat('BudStem', '#9DBB6A', .5); bb = ball(BUD); bs = ball(STM)
G = smooth([(-6.4, -1.9, .16), (-5.5, -2.6, .16), (-4.6, -2.3, .16), (-3.8, -2.5, .16), (-3.3, -3.2, .16), (-3.8, -3.8, .16), (-4.6, -3.6, .16)], 14); ln = 0
for a, b_ in zip(G, G[1:]):
    p = Vector(a); d_ = (Vector(b_) - p); d_.normalize()
    for k in range(4):
        q = random.random() * 2 * math.pi; s1 = d_.cross(Vector((0, 0, 1))); nrm = (s1 * math.cos(q) + Vector((0, 0, 1)) * math.sin(q) + d_ * random.uniform(-.3, .3)).normalized()
        sz = random.uniform(.8, 1.15); o = put('B', bb); o.location = p + nrm * .16 + d_ * random.uniform(-.06, .06); o.rotation_euler = nrm.to_track_quat('Z', 'Y').to_euler(); o.scale = (.07 * sz, .07 * sz, .15 * sz); o.location.z = max(o.location.z, .08)
        o = put('Bs', bs); o.location = p + nrm * .05; o.rotation_euler = nrm.to_track_quat('Z', 'Y').to_euler(); o.scale = (.03, .03, .09); o.location.z = max(o.location.z, .05)
# ------------------------------------------------ light
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
area((-8, -8, 13), (0, 2, 6), 3.6, 2500, (1, .88, .74)); area((10, -4, 8), (0, 0, 5), 1.4, 620, (1, .80, .6), 9)
area((-8, -1, 5), (0, 0, 5), 1.0, 420, (1, .72, .80), 9); area((0, -13, 13), (0, 0, 5), 8, 420, (1, .94, .9)); area((0, -9, 15), (0, 5.2, 12), 4, 420, (1, .9, .76), 1)
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .38, .42, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .25
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .5').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))').replace('cam.lens = 52', 'cam.lens = 48.5').replace('exposure = .15', 'exposure = .2'))
