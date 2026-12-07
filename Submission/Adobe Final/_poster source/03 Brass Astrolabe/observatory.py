# Stone observatory at dusk: stepped gnomon, cusped arcades, quadrant, brass armillary, lanterns, inscribed plinth.
import numpy as np
TS = open('../02 Zari Hours/temple.py', encoding='utf8').read()
exec(TS[:TS.index('ZT = 9.3')])                # stone(), BRS, FLM, Bld
RED = stone('RedStone', '#6E3D2E', '#A66B50'); RED2 = stone('RedStone2', '#7C4A39', '#B98264'); FLR = stone('Terrace', '#4C2F27', '#7C5445', .3); CREAM = stone('CreamStone', '#8E6A4C', '#C9A27A')
def arcade(x0, x1, y, zb, n, h, m, dp=.7, name='Arcade'):
    b = Bld(); pw = (x1 - x0) / n; r = pw * .33; sp = h * .52; K = 48
    for i in range(n):
        cx = x0 + (i + .5) * pw; C_ = []
        for k in range(K + 1):
            t = math.pi * k / K; f = 1 + .075 * abs(math.sin(t * 4.5)); C_.append((cx - r * math.cos(t) * f, zb + sp + (r * 1.15) * math.sin(t) * f))
        pts = [(cx - r, zb)] + C_ + [(cx + r, zb)]
        for yy in (y, y + dp): pass
        v0 = len(b.V); N_ = len(pts)
        for yy in (y, y + dp): b.V += [(px, yy, pz) for px, pz in pts]
        for k in range(N_ - 1): b.F.append((v0 + k, v0 + k + 1, v0 + N_ + k + 1, v0 + N_ + k))          # reveal
        v1 = len(b.V); zt = zb + h
        for yy in (y, y + dp): b.V += [(min(max(px, cx - r), cx + r), yy, zt) for px, pz in pts]
        for s_ in (0, 1):
            for k in range(N_ - 1): b.F.append((v0 + s_ * N_ + k, v0 + s_ * N_ + k + 1, v1 + s_ * N_ + k + 1, v1 + s_ * N_ + k))
        b.bx(cx - pw / 2, cx - r, y, y + dp, zb, zt); b.bx(cx + r, cx + pw / 2, y, y + dp, zb, zt)
        # raised frame round each arch
        b.bx(cx - pw * .46, cx - pw * .42, y - .05, y, zb, zt - .25); b.bx(cx + pw * .42, cx + pw * .46, y - .05, y, zb, zt - .25); b.bx(cx - pw * .46, cx + pw * .46, y - .05, y, zt - .30, zt - .22)
    b.bx(x0 - .1, x1 + .1, y - .22, y + dp + .1, zb + h, zb + h + .16); b.bx(x0, x1, y - .1, y + dp, zb + h + .16, zb + h + .5)
    k = x0 + .2
    while k < x1 - .2:                          # pierced merlons
        v0 = len(b.V); q = [(k - .17, 0), (k + .17, 0), (k + .2, .22), (k + .12, .40), (k, .54), (k - .12, .40), (k - .2, .22)]
        for yy in (y - .02, y + .16): b.V += [(px, yy, zb + h + .5 + pz) for px, pz in q]
        b.F += [tuple(v0 + a for a in range(7)), tuple(v0 + 7 + a for a in range(7))[::-1]] + [(v0 + a, v0 + (a + 1) % 7, v0 + 7 + (a + 1) % 7, v0 + 7 + a) for a in range(7)]; k += .46
    return b.done(name, m, .015)
# arcades left and right, warm rooms behind them
arcade(-13, -3.2, 9.5, 0, 5, 3.6, RED2); arcade(3.4, 14, 11, 0, 5, 3.6, RED2)
arcade(-15, 15, 24, 0, 11, 4.6, RED)
for x0, x1, y in ((-13.5, -3, 12.5), (3.2, 14.5, 14), (-16, 16, 27)): mesh('Back', [(x0, y, 0), (x1, y, 0), (x1, y, 4.8), (x0, y, 4.8)], [(0, 1, 2, 3)], CREAM)
for x0, x1, y in ((-13.5, -3, 9.6), (3.2, 14.5, 11.1), (-16, 16, 24.1)): mesh('Roof', [(x0, y, 3.75 if y < 20 else 4.75), (x1, y, 3.75 if y < 20 else 4.75), (x1, y + 3, 3.75 if y < 20 else 4.75), (x0, y + 3, 3.75 if y < 20 else 4.75)], [(0, 1, 2, 3)], RED)
def pt(x, y, z, e, c=(1, .56, .22), r=.15): l = bpy.data.lights.new('p', 'POINT'); l.energy = e; l.color = c; l.shadow_soft_size = r; o = put('p', l); o.location = (x, y, z); o.visible_camera = False
for i in range(5): pt(-12 + i * 1.96, 11.2, 2.3, 70); pt(4.5 + i * 2.1, 12.7, 2.3, 70)
for i in range(11): pt(-13.6 + i * 2.72, 25.8, 2.6, 110)
# the great gnomon: stepped ramp with parapet, arches through its body, pavilion at the top
g0, g1, gy, gh, gw = -8.6, 5.9, 17.0, 13.0, 2.6; ns = 46; b = Bld()
for i in range(ns):
    xa = g0 + (g1 - g0) * i / ns; xb = g0 + (g1 - g0) * (i + 1) / ns; z = gh * (i + 1) / ns
    if not (2.6 < xa < 5.2): b.bx(xa, xb, gy + .42, gy + gw, 0, z)
    else: b.bx(xa, xb, gy + .42, gy + gw, 6.4, z)
zz = lambda x: gh * (x - g0) / (g1 - g0)
v0 = len(b.V)                                  # rear parapet, smooth slope above the steps
for yy in (gy + gw, gy + gw + .5): b.V += [(g0 - .6, yy, 0), (g1 + .1, yy, 0), (g1 + .1, yy, zz(g1) + 1.2), (g0 - .6, yy, 1.0)]
b.F += [(v0, v0 + 1, v0 + 2, v0 + 3), (v0 + 7, v0 + 6, v0 + 5, v0 + 4)] + [(v0 + a, v0 + (a + 1) % 4, v0 + 4 + (a + 1) % 4, v0 + 4 + a) for a in range(4)]
b.bx(g1, g1 + 2.6, gy + .2, gy + gw + .5, 0, gh); b.bx(g1 - .12, g1 + 2.75, gy + .05, gy + gw + .65, gh, gh + .25)
b.done('Gnomon', RED2, .02)
b = Bld(); v0 = len(b.V)                       # front cheek wall follows the slope a little below the steps, with a moulded edge
for yy in (gy, gy + .4): b.V += [(g0 - .8, yy, 0), (g1, yy, 0), (g1, yy, zz(g1) - .9), (g0 - .8, yy, .25)]
b.F += [(v0, v0 + 1, v0 + 2, v0 + 3), (v0 + 7, v0 + 6, v0 + 5, v0 + 4)] + [(v0 + a, v0 + (a + 1) % 4, v0 + 4 + (a + 1) % 4, v0 + 4 + a) for a in range(4)]
b.done('Cheek', RED, .02)
for x, w_, zt in ((4.7, 1.0, 5.4), (1.9, .8, 3.9), (-.6, .6, 2.6)):       # lit niches in the cheek wall
    P = [(x - w_, .0)] + [(x - w_ * math.cos(math.pi * k / 24) * (1 + .06 * abs(math.sin(math.pi * k / 24 * 4.5))), zt - w_ + w_ * 1.1 * math.sin(math.pi * k / 24)) for k in range(25)] + [(x + w_, 0)]
    nm = mat('Niche', '#5a2c18', .8); b_ = nm.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value = (1, .42, .12, 1); b_.inputs['Emission Strength'].default_value = .55
    mesh('Niche', [(px, gy - .012, pz) for px, pz in P], [tuple(range(len(P)))], nm, None, False)
    tube('NicheRim', [(px, gy - .02, pz) for px, pz in P], .09, RED2)
# chhatri
cx, cy, cz = g1 + 1.3, gy + 1.6, gh + .25; b = Bld(); b.stack(8, [(1.25, cz), (1.25, cz + .2)])
for k in range(8): a = math.pi / 8 + k * math.pi / 4; px, py = cx + 1.0 * math.cos(a), cy + 1.0 * math.sin(a); b.bx(px - .09, px + .09, py - .09, py + .09, cz + .2, cz + 1.75)
for q in range(16): b.V[q] = (b.V[q][0] + cx, b.V[q][1] + cy, b.V[q][2])
v0 = len(b.V); b.stack(8, [(1.2, cz + 1.75), (1.6, cz + 1.8), (1.6, cz + 1.88), (1.15, cz + 2.05)])
for q in range(v0, len(b.V)): b.V[q] = (b.V[q][0] + cx, b.V[q][1] + cy, b.V[q][2])
b.done('Chhatri', RED2, .015)
def vl(prof, x, y, z, m, s=1): o = lathe('L', prof, m, None, 96, .006); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); o.scale = (s, s, s); return o
vl([(1.1, 0), (1.18, .25), (1.12, .6), (.85, .98), (.45, 1.22), (.14, 1.36), (.1, 1.46), (.15, 1.52), (.07, 1.6), (.02, 1.95), (0, 1.98)], cx, cy, cz + 2.03, CREAM); pt(cx, cy, cz + 1.2, 40)
# marble-edged quadrant sweeping up on the left
V = []; F = []; n = 60
for k in range(n + 1):
    a = math.radians(180 + 84 * k / n) ; q = math.radians(-90 + 78 * k / n); X = -4.6 - 6.4 * math.sin(q + math.pi / 2); Z = 6.8 - 6.4 * math.cos(q + math.pi / 2)
    X2 = -4.6 - 7.0 * math.sin(q + math.pi / 2); Z2 = 6.8 - 7.0 * math.cos(q + math.pi / 2)
    V += [(X, 14.0, Z), (X, 16.4, Z), (X2, 16.4, max(Z2, -.2)), (X2, 14.0, max(Z2, -.2))]
for k in range(n):
    for r in range(4): F.append((k * 4 + r, k * 4 + (r + 1) % 4, k * 4 + 4 + (r + 1) % 4, k * 4 + 4 + r))
o = mesh('Quadrant', V, F, CREAM, None, False); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
# sky
sm = bpy.data.materials.new('Sky'); sm.use_nodes = True; t_ = sm.node_tree; t_.nodes.clear(); ti = t_.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(TD + '/sky.png'); e_ = t_.nodes.new('ShaderNodeEmission'); e_.inputs[1].default_value = 1.0; o_ = t_.nodes.new('ShaderNodeOutputMaterial'); t_.links.new(ti.outputs[0], e_.inputs[0]); t_.links.new(e_.outputs[0], o_.inputs[0])
o = mesh('Sky', [(-36, 70, -8), (36, 70, -8), (36, 70, 52), (-36, 70, 52)], [(0, 1, 2, 3)], sm); uv = o.data.uv_layers.new()
for lp in o.data.loops: uv.data[lp.index].uv = ((0, 0), (1, 0), (1, 1), (0, 1))[lp.vertex_index]
# terrace
b = Bld(); y = -14
while y < 30:
    x = -16 + random.uniform(-.4, 0)
    while x < 16: w_ = random.uniform(1.9, 2.8); b.bx(x + .015, x + w_ - .015, y + .015, y + 1.9 - .015, -.3, random.uniform(-.012, 0)); x += w_
    y += 1.9
b.done('Floor', FLR, .02); mesh('Grout', [(-40, -14, -.04), (40, -14, -.04), (40, 75, -.04), (-40, 75, -.04)], [(0, 1, 2, 3)], mat('Grout', '#160c09', .9))
# ------------------------------------------- plinth with the inscription
PX, PZ, PF, PB = 4.75, 2.10, -2.35, 2.6
b = Bld(); b.bx(-PX - .30, PX + .30, PF - .30, PB, 0, .20); b.bx(-PX - .14, PX + .14, PF - .14, PB, .20, .34); b.bx(-PX, PX, PF + .12, PB, .34, PZ - .16); b.bx(-PX - .16, PX + .16, PF - .16, PB + .1, PZ - .16, PZ); DARKS = stone('PlinthStone', '#2E1A16', '#5A352A', .55); b.done('Plinth', DARKS, .025)
hm = np.load(TD + '/carve.npy'); nx, nz = 2600, 440; x0, x1, z0, z1 = -PX, PX, .34, PZ - .16
gx, gz = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(z0, z1, nz))
iy = np.clip(((z1 - gz) / (z1 - z0) * hm.shape[0]).astype(int), 0, hm.shape[0] - 1); ix = np.clip(((gx - x0) / (x1 - x0) * hm.shape[1]).astype(int), 0, hm.shape[1] - 1)
co = np.stack([gx, PF + .075 * hm[iy, ix], gz], -1).reshape(-1, 3).astype('f4'); me = bpy.data.meshes.new('Ins'); id_ = np.arange(nx * nz).reshape(nz, nx)
fa = np.stack([id_[:-1, :-1], id_[:-1, 1:], id_[1:, 1:], id_[1:, :-1]], -1).reshape(-1, 4).astype('i4'); nf = len(fa)
me.vertices.add(len(co)); me.vertices.foreach_set('co', co.ravel()); me.loops.add(nf * 4); me.loops.foreach_set('vertex_index', fa.ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start', np.arange(0, nf * 4, 4, dtype='i4'))
ul = me.uv_layers.new(name='UV'); uv = np.stack([(gx - x0) / (x1 - x0), (gz - z0) / (z1 - z0)], -1).reshape(-1, 2).astype('f4'); ul.data.foreach_set('uv', uv[fa.ravel()].ravel()); me.update(calc_edges=True); me.validate(); me.shade_smooth()
INS = DARKS.copy(); t_ = INS.node_tree; B_ = t_.nodes['Principled BSDF']; im_ = t_.nodes.new('ShaderNodeTexImage'); im_.image = bpy.data.images.load(TD + '/carve.png'); im_.image.colorspace_settings.name = 'Non-Color'
g_ = t_.nodes.new('ShaderNodeBsdfPrincipled'); g_.inputs['Base Color'].default_value = (1, .60, .20, 1); g_.inputs['Metallic'].default_value = .9; g_.inputs['Roughness'].default_value = .36; g_.inputs['Emission Color'].default_value = (1, .55, .16, 1); g_.inputs['Emission Strength'].default_value = .16
mx = t_.nodes.new('ShaderNodeMixShader'); out_ = [n for n in t_.nodes if n.type == 'OUTPUT_MATERIAL'][0]; t_.links.new(im_.outputs[0], mx.inputs[0]); t_.links.new(B_.outputs[0], mx.inputs[1]); t_.links.new(g_.outputs[0], mx.inputs[2]); t_.links.new(mx.outputs[0], out_.inputs['Surface'])
me.materials.append(INS); put('Inscription', me)
# ------------------------------------------- brass armillary sphere on the left of the plinth
AX, AY, AR = -3.62, .35, 1.12; AZ = PZ + 2.35
vl([(0, 0), (.62, 0), (.64, .05), (.56, .10), (.50, .2), (.26, .34), (.14, .5), (.11, .62), (.2, .68), (.23, .76), (.15, .84), (.09, .92), (.09, 1.12), (.14, 1.16), (.06, 1.22), (0, 1.22)], AX, AY, PZ, BRS)
def ring3(r, rot, w=.07, th=.028):
    V = []; F = []; n = 128
    for k in range(n):
        a = 2 * math.pi * k / n
        for dr, dz in ((-th, -w), (th, -w), (th, w), (-th, w)): V.append(((r + dr) * math.cos(a), (r + dr) * math.sin(a), dz))
    for k in range(n):
        for q in range(4): F.append((k * 4 + q, k * 4 + (q + 1) % 4, ((k + 1) % n) * 4 + (q + 1) % 4, ((k + 1) % n) * 4 + q))
    o = mesh('Ring', V, F, BRS, None, False); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .012; bv.segments = 3; o.location = (AX, AY, AZ); o.rotation_euler = [math.radians(v) for v in rot]
    for pl in o.data.polygons: pl.use_smooth = True
    o.modifiers.new('wn', 'WEIGHTED_NORMAL')
ring3(AR, (90, 0, 24), .075); ring3(AR * .94, (90, 0, 114), .06); ring3(AR * .99, (23, 0, 10), .06); ring3(AR * .93, (23 + 23, 0, 10), .10, .02); ring3(AR * .62, (90, 20, 60), .04, .02)
tube('Axis', [(AX + math.sin(math.radians(23)) * q * 1.32 * .9, AY, AZ + q * 1.32 * math.cos(math.radians(23))) for q in (-1, 1)], .025, BRS)
bl = ball(BRS); o = put('Earth', bl); o.location = (AX, AY, AZ); o.scale = (.26,) * 3
for q in (-1, 1): o = put('Tip', bl); o.location = (AX + math.sin(math.radians(23)) * q * 1.19, AY, AZ + q * 1.32 * math.cos(math.radians(23))); o.scale = (.06,) * 3
# ------------------------------------------- lanterns
GLS = FLM.copy(); GLS.node_tree.nodes['Emission'].inputs[0].default_value = (1, .46, .12, 1); GLS.node_tree.nodes['Emission'].inputs[1].default_value = 3.2
def lantern(x, y, z, s, e):
    b = Bld(); b.stack(6, [(.42, 0), (.42, .07), (.36, .12)]); b.stack(6, [(.36, 1.02), (.46, 1.06), (.44, 1.12), (.24, 1.36), (.12, 1.44)])
    for k in range(6):
        a = math.pi / 6 + k * math.pi / 3; rr = .36 / math.cos(math.pi / 6); px, py = rr * math.cos(a), rr * math.sin(a); b.bx(px - .028, px + .028, py - .028, py + .028, .1, 1.04)
        a2 = a + math.pi / 3; qx, qy = rr * math.cos(a2), rr * math.sin(a2)
        for zc in (.40, .72): v0 = len(b.V); b.V += [(px, py, zc), (qx, qy, zc), (qx, qy, zc + .03), (px, py, zc + .03)]; b.F.append((v0, v0 + 1, v0 + 2, v0 + 3))
    o = b.done('Lantern', BRS, .008); o.location = (x, y, z); o.scale = (s, s, s); o.rotation_euler = (0, 0, .3)
    tube('Handle', [(x + s * .22 * math.cos(a), y, z + s * (1.46 + .26 * math.sin(a))) for a in [math.pi * k / 24 for k in range(25)]], .022 * s, BRS)
    vl([(0, .12), (.13, .12), (.13, .48), (.11, .52), (0, .52)], x, y, z, mat('Wax', '#F2DFB6', .5, 0, Subsurface_Weight=.4), s)
    V = []; F = []; n = 20
    for j in range(15):
        u = j / 14; r = .075 * s * math.sin(math.pi * u ** .62) + .001
        for i in range(n): a = 2 * math.pi * i / n; V.append((x + r * math.cos(a), y + r * math.sin(a), z + s * (.53 + .34 * u)))
    for j in range(14):
        for i in range(n): p = (i + 1) % n; F.append((j * n + i, j * n + p, (j + 1) * n + p, (j + 1) * n + i))
    mesh('Flame', V, F, GLS).visible_shadow = False; pt(x, y, z + .75 * s, e, (1, .52, .18), .1)
lantern(3.75, .2, PZ, 1.25, 34); lantern(4.55, -1.15, PZ, .8, 14)
# ------------------------------------------- light
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
area((-8, -9, 12), (0, 0, 6), 3.2, 1250, (1, .84, .66)); area((9, -5, 9), (0, 0, 6), 1.4, 900, (1, .70, .42), 9); area((-9, -1, 7), (0, 0, 6), 1.0, 520, (.62, .72, 1), 10); area((6, 7, 13), (0, 0, 7), 2.2, 900, (.55, .66, 1), 6)
area((0, -17, 2.2), (0, -2, 2.0), 9, 820, (1, .88, .72), 3.5); area((-5, -15, 9), (0, 0, 6), 6, 520, (1, .86, .70), 6); area((0, -12, 14), (0, 0, 6), 8, 200, (.86, .88, 1))
area((-16, 2, 16), (2, 17, 6), 5, 2600, (1, .60, .36)); area((14, 4, 18), (-2, 16, 5), 6, 900, (.5, .58, 1))
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.20, .24, .50, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .30
