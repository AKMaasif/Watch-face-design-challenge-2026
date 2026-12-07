# Temple corridor: carved granite pillars, inscribed lintel, brass lamps, silk runner on a stone pedestal. Z up, camera looks +y.
def stone(name, c0, c1, rough=.72):
    m = bump(bump(bump(mat(name, c0, rough), .9, .3, .12, 6, colvar=(c0, c1, .55)), 11, .3, .05, 8), 60, .4, .02)
    t = m.node_tree; N = t.nodes; B = N['Principled BSDF']; src = B.inputs['Base Color'].links[0].from_socket
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = .55; ao.samples = 8
    g = N.new('ShaderNodeMath'); g.operation = 'POWER'; g.inputs[1].default_value = 1.9; t.links.new(ao.outputs['AO'], g.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = .68
    tc = N.new('ShaderNodeNewGeometry'); t.links.new(tc.outputs['Position'], nz.inputs['Vector'])
    k = N.new('ShaderNodeMapRange'); k.inputs[1].default_value = .32; k.inputs[2].default_value = .68; k.inputs[3].default_value = .42; k.inputs[4].default_value = 1.15; t.links.new(nz.outputs[0], k.inputs[0])
    q = N.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; t.links.new(g.outputs[0], q.inputs[0]); t.links.new(k.outputs[0], q.inputs[1])
    x = N.new('ShaderNodeVectorMath'); x.operation = 'SCALE'; t.links.new(src, x.inputs[0]); t.links.new(q.outputs[0], x.inputs['Scale']); t.links.new(x.outputs[0], B.inputs['Base Color'])
    return m
GRN = stone('Granite', '#4E3B2E', '#7C614B'); GRN2 = stone('Granite2', '#5E4838', '#9C7C62'); FLR = stone('FloorStone', '#33261E', '#5A4433', .26)
BRS = bump(mat('LampBrass', '#D9A44A', .2, 1), 14, .06, .02, 4, rough=(.14, .32))
FLM = bpy.data.materials.new('Flame'); FLM.use_nodes = True; t_ = FLM.node_tree; t_.nodes.clear(); e_ = t_.nodes.new('ShaderNodeEmission'); e_.inputs[0].default_value = (1, .40, .07, 1); e_.inputs[1].default_value = 4.5; o_ = t_.nodes.new('ShaderNodeOutputMaterial'); t_.links.new(e_.outputs[0], o_.inputs[0])
def ring_(n, r, z): q = r / math.cos(math.pi / n); return [(q * math.cos(2 * math.pi * (i + .5) / n), q * math.sin(2 * math.pi * (i + .5) / n), z) for i in range(n)]
class Bld:
    def __init__(s): s.V = []; s.F = []
    def stack(s, n, prof):                      # prof: (radius, z) list, n-sided
        b = len(s.V)
        for r, z in prof: s.V += ring_(n, r, z)
        for k in range(len(prof) - 1):
            for i in range(n): j = (i + 1) % n; s.F.append((b + k * n + i, b + k * n + j, b + (k + 1) * n + j, b + (k + 1) * n + i))
        s.F.append(tuple(b + i for i in range(n))[::-1]); s.F.append(tuple(b + (len(prof) - 1) * n + i for i in range(n)))
    def bx(s, x0, x1, y0, y1, z0, z1):
        b = len(s.V); s.V += [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        s.F += [tuple(b + i for i in f) for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
    def petals(s, n, r, z, w, h, d):            # upright lotus petals round a drum
        for i in range(n):
            a = 2 * math.pi * i / n; b = len(s.V); P = []
            for u, v in ((-.5, 0), (-.5, .45), (-.3, .8), (0, 1), (.3, .8), (.5, .45), (.5, 0)): P.append((u * w, v * h))
            for k, (u, v) in enumerate(P): q = r + d * (v / h) ** 1.5; s.V.append((q * math.cos(a) - u * math.sin(a), q * math.sin(a) + u * math.cos(a), z + v))
            q = r + d * .9 + .05; s.V.append((q * math.cos(a), q * math.sin(a), z + h * .42))
            s.F += [(b + k, b + k + 1, b + 7) for k in range(6)]
    def medal(s, cx, cy, cz, ax, r):            # lotus roundel on a block face; ax = outward normal (x,y)
        nx, ny = ax; tx, ty = -ny, nx
        for n, R, rr, hh in ((8, r, r * .3, .05), (8, r * .55, r * .2, .09)):
            for i in range(n):
                a = 2 * math.pi * i / n + (.39 if R < r else 0); b = len(s.V)
                for u, v, h in ((R * .25, 0, 0), (R * .62, rr, 0), (R, 0, 0), (R * .62, -rr, 0), (R * .62, 0, hh)):
                    p = u * math.cos(a) - v * math.sin(a); q = u * math.sin(a) + v * math.cos(a); s.V.append((cx + tx * p + nx * (h + .005), cy + ty * p + ny * (h + .005), cz + q))
                s.F += [(b, b + 1, b + 4), (b + 1, b + 2, b + 4), (b + 2, b + 3, b + 4), (b + 3, b, b + 4)]
    def done(s, name, m, bev=.03):
        o = mesh(name, s.V, s.F, m, None, False); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
        if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(25)
        return o
ZT = 9.3
def pillar():
    b = Bld(); w = .78
    b.stack(4, [(1.05, 0), (1.05, .35)]); b.stack(4, [(.95, .35), (.95, .55), (.82, .72)]); b.stack(4, [(w, .72), (w, 2.5)])
    b.petals(20, .70, 2.5, .26, .34, .10); b.stack(8, [(.66, 2.5), (.66, 3.75)]); b.stack(16, [(.74, 3.75), (.80, 3.85), (.74, 3.95)]); b.stack(16, [(.62, 3.95), (.62, 4.9)]); b.stack(16, [(.72, 4.9), (.80, 5.0), (.72, 5.1)])
    b.stack(4, [(w, 5.1), (w, 6.7)]); b.stack(8, [(.64, 6.7), (.64, 7.25)]); b.petals(16, .60, 7.2, .28, .34, .18); b.stack(16, [(.60, 7.25), (.80, 7.5), (.92, 7.72), (.80, 7.9), (.6, 7.98)]); b.stack(4, [(.98, 7.98), (1.0, 8.2)])
    # corbel arms with pendant buds
    for a in (0, 1):
        for sg in (-1, 1):
            for k in range(4):
                l0 = .6 + k * .32; z1 = 8.75; z0 = 8.2 + k * .12
                if a: b.bx(-.5, .5, *sorted((sg * (l0 - .35), sg * (l0 + .12))), z0, z1)
                else: b.bx(*sorted((sg * (l0 - .35), sg * (l0 + .12))), -.5, .5, z0, z1)
    b.bx(-.7, .7, -.7, .7, 8.2, 9.0)
    for zc in (1.6, 5.9):
        for ax in ((1, 0), (-1, 0), (0, 1), (0, -1)): b.medal(ax[0] * w, ax[1] * w, zc, ax, .62)
    o = b.done('Pillar', GRN2, .03); return o
P0 = pillar(); X = 4.75
P0.location = (-X - .55, 3.0, 0)
def pcopy(x, y):
    o = put('Pil', P0.data); o.location = (x, y, 0); m_ = o.modifiers.new('b', 'BEVEL'); m_.width = .03; m_.segments = 3; m_.limit_method = 'ANGLE'; m_.angle_limit = math.radians(25)
pcopy(X + .55, 3.0)
for y in (8.5, 14, 19.5, 25, 30.5):
    for sx in (-1, 1): pcopy(sx * X, y)
b = Bld()
for y in (8.5, 14, 19.5, 25, 30.5): b.bx(-9, 9, y - .7, y + .7, 9.0, 10.1); b.bx(-9, 9, y - .85, y + .85, 10.1, 10.4)
for sx in (-1, 1): b.bx(*sorted((sx * (X - .6), sx * (X + .6))), 3, 34, 9.0, 10.2)
b.bx(-12, 12, 2, 36, 10.4, 11.2); b.done('Beams', GRN, .05)
# outer wall on the left; the right side is open to the evening sun
mesh('WallL', [(-9.5, -6, 0), (-9.5, 36, 0), (-9.5, 36, 12), (-9.5, -6, 12)], [(0, 1, 2, 3)], GRN)
# far end: stepped shrine doorway
b = Bld(); b.bx(-10, -1.9, 35, 36, 0, 11); b.bx(1.9, 10, 35, 36, 0, 11); b.bx(-1.9, 1.9, 35, 36, 7.2, 11)
for k in range(4): b.bx(-1.9 - .25 * (4 - k), -1.9 - .25 * (3 - k), 34.4 + k * .15, 35, 0, 7.2 + .3 * (4 - k)); b.bx(1.9 + .25 * (3 - k), 1.9 + .25 * (4 - k), 34.4 + k * .15, 35, 0, 7.2 + .3 * (4 - k)); b.bx(-1.9 - .25 * (4 - k), 1.9 + .25 * (4 - k), 34.4 + k * .15, 35, 7.2 + .3 * (3 - k), 7.2 + .3 * (4 - k))
b.done('Door', GRN2, .04)
sk = FLM.copy(); sk.node_tree.nodes['Emission'].inputs[0].default_value = (1, .42, .16, 1); sk.node_tree.nodes['Emission'].inputs[1].default_value = .8
mesh('Dusk', [(9, 38, -4), (45, 38, -4), (45, 38, 20), (9, 38, 20)], [(0, 1, 2, 3)], sk)
gl_ = FLM.copy(); gl_.node_tree.nodes['Emission'].inputs[0].default_value = (1, .60, .25, 1); gl_.node_tree.nodes['Emission'].inputs[1].default_value = 5.5
mesh('Glow', [(-3, 37.5, 0), (3, 37.5, 0), (3, 37.5, 8), (-3, 37.5, 8)], [(0, 1, 2, 3)], gl_)
# floor slabs
b = Bld(); y = -14
while y < 36:
    x = -11 + random.uniform(-.4, 0); d_ = 2.2
    while x < 11: w_ = random.uniform(2.2, 3.2); b.bx(x + .015, x + w_ - .015, y + .015, y + d_ - .015, -.3, random.uniform(-.012, 0)); x += w_
    y += d_
b.done('Floor', FLR, .02); mesh('Grout', [(-20, -14, -.04), (20, -14, -.04), (20, 40, -.04), (-20, 40, -.04)], [(0, 1, 2, 3)], mat('Grout', '#140d09', .9))
# ---------------------------------------------- inscribed lintel
b = Bld(); b.bx(-9, 9, 1.74, 3.6, 9.75, 14.5); L_ = b.done('Lintel', GRN, 0)
b = Bld(); b.bx(-9, 9, 1.42, 1.7, 9.55, 9.85); b.bx(-9, 9, 1.5, 1.7, 13.0, 13.16)
for i in range(40):                            # hanging lotus-petal frieze
    x = -8.6 + i * .44
    v0 = len(b.V); b.V += [(x - .19, 1.5, 9.56), (x + .19, 1.5, 9.56), (x + .17, 1.5, 9.36), (x, 1.5, 9.16), (x - .17, 1.5, 9.36), (x, 1.36, 9.42)]
    b.F += [(v0 + a, v0 + (a + 1) % 5, v0 + 5) for a in range(5)]
b.done('Frieze', GRN2, .02)
FP = 'C:/Users/pc/AppData/Local/Temp/claude/d934f67eaa9a37de/43e5b68a-6153-4953-9ff9-1c86be1370a8/scratchpad/zh/fonts/'
def ttext(t, font, sz, z, m, dep, y, off=0, sp=1):
    c = bpy.data.curves.new('T', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FP + font); c.size = sz; c.align_x = 'CENTER'; c.extrude = dep; c.offset = off; c.space_character = sp; c.resolution_u = 16
    o = put('T', c); o.location = (.1, y, z); o.rotation_euler = (math.pi / 2, 0, 0)
    for q in bpy.context.selected_objects: q.select_set(False)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target='MESH'); o = bpy.context.object; o.data.materials.clear(); o.data.materials.append(m)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
INL = bump(mat('Inlay', '#F0C065', .25, 1), 30, .08, .01, 3, rough=(.2, .36))
import numpy as np
hm = np.load(TD + '/carve.npy'); nx, nz = 2200, 1045
gx, gz = np.meshgrid(np.linspace(-5, 5, nx), np.linspace(9.75, 14.5, nz))
iy = np.clip(((14.5 - gz) / 4.75 * hm.shape[0]).astype(int), 0, hm.shape[0] - 1); ix = np.clip(((gx + 5) / 10 * hm.shape[1]).astype(int), 0, hm.shape[1] - 1); hh = hm[iy, ix]
co = np.stack([gx, 1.6 + .085 * hh, gz], -1).reshape(-1, 3).astype('f4'); me = bpy.data.meshes.new('Ins'); id_ = np.arange(nx * nz).reshape(nz, nx)
fa = np.stack([id_[:-1, :-1], id_[:-1, 1:], id_[1:, 1:], id_[1:, :-1]], -1).reshape(-1, 4).astype('i4'); nf = len(fa)
me.vertices.add(len(co)); me.vertices.foreach_set('co', co.ravel()); me.loops.add(nf * 4); me.loops.foreach_set('vertex_index', fa.ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start', np.arange(0, nf * 4, 4, dtype='i4'))
ul = me.uv_layers.new(name='UV'); uv = np.stack([(gx + 5) / 10, (gz - 9.75) / 4.75], -1).reshape(-1, 2).astype('f4'); ul.data.foreach_set('uv', uv[fa.ravel()].ravel()); me.update(calc_edges=True); me.validate(); me.shade_smooth()
INS = GRN2.copy(); t_ = INS.node_tree; B_ = t_.nodes['Principled BSDF']; im_ = t_.nodes.new('ShaderNodeTexImage'); im_.image = bpy.data.images.load(TD + '/carve.png'); im_.image.colorspace_settings.name = 'Non-Color'
g_ = t_.nodes.new('ShaderNodeBsdfPrincipled'); g_.inputs['Base Color'].default_value = (.88, .55, .17, 1); g_.inputs['Metallic'].default_value = 1; g_.inputs['Roughness'].default_value = .3
mx = t_.nodes.new('ShaderNodeMixShader'); out_ = [n for n in t_.nodes if n.type == 'OUTPUT_MATERIAL'][0]; t_.links.new(im_.outputs[0], mx.inputs[0]); t_.links.new(B_.outputs[0], mx.inputs[1]); t_.links.new(g_.outputs[0], mx.inputs[2]); t_.links.new(mx.outputs[0], out_.inputs['Surface'])
me.materials.append(INS); put('Inscription', me)
for sg in (-1, 1): mesh('Side', [(sg * 5, 1.6, 9.75), (sg * 9, 1.6, 9.75), (sg * 9, 1.6, 14.5), (sg * 5, 1.6, 14.5)], [(0, 1, 2, 3)], GRN2)
# ---------------------------------------------- pedestal + silk runner
PT = 1.42; b = Bld(); b.bx(-3.9, 3.9, -2.5, 4.4, 0, .28); b.bx(-3.6, 3.6, -2.2, 4.1, .28, .46); b.bx(-3.3, 3.3, -1.9, 3.8, .46, 1.12); b.bx(-3.55, 3.55, -2.12, 4.02, 1.12, 1.40)
for i in range(16):                            # carved petals along the front and the neck
    x = -3.1 + i * 6.2 / 15; v0 = len(b.V)
    b.V += [(x - .19, -1.9, .48), (x + .19, -1.9, .48), (x + .18, -1.93, .8), (x, -1.98, 1.08), (x - .18, -1.93, .8), (x, -2.06, .72)]; b.F += [(v0 + a, v0 + (a + 1) % 5, v0 + 5) for a in range(5)]
b.done('Pedestal', GRN2, .03)
PW, PF, PB = 1.75, -2.14, 4.0
arc_ = [(PF + .12 - .12 * math.sin(a * math.pi / 24), PT - .12 + .12 * math.cos(a * math.pi / 24)) for a in range(13)]
line = [(PB + (PF + .12 - PB) * k / 60, PT) for k in range(60)] + arc_ + [(PF - .02, PT - .12 - (PT - .64) * k / 40) for k in range(1, 41)]
dl = [0]
for a, b_ in zip(line, line[1:]): dl.append(dl[-1] + math.dist(a, b_))
def drape(u, v):
    q = (1 - v) * dl[-1]; i = min(max(j for j in range(len(dl)) if dl[j] <= q), len(line) - 2); f = (q - dl[i]) / (dl[i + 1] - dl[i]); y = line[i][0] + (line[i + 1][0] - line[i][0]) * f; z = line[i][1] + (line[i + 1][1] - line[i][1]) * f
    x = -PW + 2 * PW * u; dr = max(0, (PT - z) / PT); y -= dr * (.30 + .10 * math.sin(x * 3.6 + .6) + .04 * math.sin(x * 8 + 2)); return (x * (1 + .03 * dr), y, z + .010 * noise.noise((x, y, 3)))
o = grid('Drape', 200, 220, drape, silk('SilkDrape', 'cloth')); s_ = o.data.uv_layers[0]
for lp in s_.data: lp.uv = ((lp.uv[0] - .5) * 2 * PW / 8 + .5, lp.uv[1] * dl[-1] / 9)
# ---------------------------------------------- lamps
def flame(x, y, z, s=1, pw=25):
    V = []; F = []; n = 16
    for j in range(13):
        u = j / 12; r = .085 * s * math.sin(math.pi * (u ** .62)) + .001
        for i in range(n): a = 2 * math.pi * i / n; V.append((x + r * math.cos(a) + .02 * s * u * u, y + r * math.sin(a), z + .42 * s * u))
    for j in range(12):
        for i in range(n): p = (i + 1) % n; F.append((j * n + i, j * n + p, (j + 1) * n + p, (j + 1) * n + i))
    mesh('Flame', V, F, FLM).visible_shadow = False
    l = bpy.data.lights.new('fl', 'POINT'); l.energy = pw; l.color = (1, .55, .2); l.shadow_soft_size = .12; put('fl', l).location = (x, y, z + .3 * s)
def vlathe(prof, x, y, s): o = lathe('Br', [(r, z) for r, z in prof], BRS, None, 96, .01); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, 0); o.scale = (s, s, s)
def lamp(x, y, s):
    pr = [(0, 0), (.78, 0), (.80, .06), (.70, .12), (.66, .2), (.48, .28), (.30, .40), (.20, .55), (.16, .7)]
    for z in (.9, 1.7, 2.5): pr += [(.11, z - .2), (.11, z - .08), (.2, z - .04), (.25, z + .04), (.2, z + .12), (.11, z + .16), (.10, z + .3)]
    pr += [(.12, 3.0), (.24, 3.1), (.40, 3.16), (.62, 3.3), (.66, 3.42), (.62, 3.42), (.5, 3.34), (.2, 3.28), (.14, 3.36), (.10, 3.5), (.2, 3.56), (.24, 3.66), (.16, 3.78), (.08, 3.86), (.10, 3.95), (.03, 4.15), (0, 4.2)]
    vlathe(pr, x, y, s)
    for k in range(5): a = -math.pi / 2 + (k - 2) * 1.1; flame(x + s * .56 * math.cos(a), y + s * .56 * math.sin(a), s * 3.42, .72 * s, 9)
lamp(-4.55, -.6, 1.05); lamp(4.75, .9, 1.0)
CLAY = mat('Oil', '#3A1D08', .1, 0, Coat_Weight=.8)
def diya(x, y, s=1):
    vlathe([(0, 0), (.2, 0), (.22, .04), (.14, .09), (.2, .14), (.38, .26), (.42, .34), (.39, .34), (.3, .28), (0, .27)], x, y, s); flame(x, y - .22 * s, .30 * s, .8 * s, 10)
for x, y in ((-2.9, -3.6), (-4.2, -3.0), (3.6, -3.5), (4.9, -2.6), (-5.6, -1.9)): diya(x, y, .9)
# jasmine strand at the foot of the pedestal, after the lamps
BUD = mat('Bud', '#FFFBEA', .45, Subsurface_Weight=.3, Subsurface_Scale=.1); bb = ball(BUD)
G = smooth([(-1.9, -3.9, .1), (-.9, -4.1, .1), (0, -3.6, .1), (1.0, -4.0, .1), (2.2, -3.8, .1)], 18)
for a, b_ in zip(G, G[1:]):
    p = Vector(a); d_ = (Vector(b_) - p).normalized()
    for k in range(3):
        q = random.random() * 2 * math.pi; s1 = d_.cross(Vector((0, 0, 1))); n_ = (s1 * math.cos(q) + Vector((0, 0, 1)) * math.sin(q) + d_ * random.uniform(-.3, .3)).normalized(); o = put('B', bb); o.location = p + n_ * .10; o.location.z = max(o.location.z, .05); o.rotation_euler = n_.to_track_quat('Z', 'Y').to_euler(); o.scale = (.045, .045, .1)
# ---------------------------------------------- light
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
area((11, 9, 9), (-3, 12, 2), 2.5, 7500, (1, .58, .28), 14); area((11, 24, 8), (-3, 24, 2), 3, 6500, (1, .55, .25), 14)   # evening sun through the open side
area((-8, -8, 12), (0, 0, 5), 3.2, 1500, (1, .88, .74)); area((9, -4, 8), (0, 0, 5), 1.4, 1100, (1, .74, .5), 9); area((-8, -1, 5), (0, 0, 5), 1.0, 420, (.85, .88, 1), 9)
area((0, -13, 13), (0, 0, 5), 8, 260, (1, .92, .84)); area((0, -9, 15), (0, 1.6, 11.3), 4, 520, (1, .88, .7), 1)
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .42, .36, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .16
