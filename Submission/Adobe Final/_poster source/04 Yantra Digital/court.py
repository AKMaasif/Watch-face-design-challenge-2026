# Sunlit sandstone stepped court. The back wall repeats the face's stepped cartouche and marble sun scale.
import numpy as np
TS = open('../02 Zari Hours/temple.py', encoding='utf8').read(); exec(TS[:TS.index('ZT = 9.3')])
RED = stone('RedStone', '#8A3A26', '#B5603E'); RED2 = stone('RedStone2', '#97452F', '#C07049'); DK = stone('RedDeep', '#6E2A1C', '#98472F', .7); FLR = stone('Floor', '#7E3E2B', '#B0694B', .5)
MAR = bump(bump(mat('Marble', '#EEE6D6', .38, 0, Subsurface_Weight=.08, Subsurface_Scale=.1), 1.4, .05, .02, 9, colvar=('#D9CDB8', '#F6F0E4', .9)), 30, .06, .01)
INK = mat('EngraveDark', '#3A1C12', .8)
def blocks(b, x0, x1, y0, y1, z0, z1, h, wmin, wmax, jit=.02, g=.012):
    z = z0
    while z < z1 - .01:
        zt = min(z + h, z1); x = x0 - random.uniform(0, wmin * .5)
        while x < x1: w_ = random.uniform(wmin, wmax); a, c = max(x, x0), min(x + w_, x1); (c - a > .05) and b.bx(a + g, c - g, y0 + random.uniform(0, jit), y1, z + g, zt - g); x += w_
        z = zt
# ---- cartouche wall
WY = 6.4; TOPZ = 12.2; CW = 3.55; SN, SWX, SH = 5, .56, .60
b = Bld(); zt = TOPZ; row = 0; XE = CW + SWX * SN; zE = TOPZ - SH * SN
while zt > -.5:                                    # running bond, one course per step of the cartouche
    k = round((TOPZ - zt) / SH); hw = CW + SWX * k if k < SN + 1 else 16; hw = min(hw, XE) if k <= SN else 16; x = -hw; first = True
    while x < hw - .05:
        w_ = random.uniform(1.25, 1.75) * (.55 if first and row % 2 else 1); c = min(x + w_, hw)
        if hw - c < .5: c = hw
        b.bx(x + .010, c - .010, WY + random.uniform(0, .03), WY + 1, zt - SH + .010, zt - .010); x = c; first = False
    zt -= SH; row += 1
b.done('Wall', RED, .02); JT = mat('Joint', '#5A2A1C', .9)
mesh('WallBack', [(-15, WY + .05, 0), (15, WY + .05, 0), (15, WY + .05, zE - SH - .05), (-15, WY + .05, zE - SH - .05)], [(0, 1, 2, 3)], JT); mesh('WallBack2', [(-CW, WY + .05, 0), (CW, WY + .05, 0), (CW, WY + .05, TOPZ - .05), (-CW, WY + .05, TOPZ - .05)], [(0, 1, 2, 3)], JT)
for k in range(1, SN + 1): q = CW + SWX * k - .02; mesh('WB', [(-q, WY + .05, 0), (q, WY + .05, 0), (q, WY + .05, TOPZ - SH * k - .03), (-q, WY + .05, TOPZ - SH * k - .03)], [(0, 1, 2, 3)], JT)
OUTL = [(-CW, TOPZ)]
def outline(off, z0):                              # stepped line inset from the wall edge
    P = [(CW - off, TOPZ - off)]
    for k in range(SN): x = CW + SWX * k - off; z = TOPZ - SH * (k + 1) - off; P += [(x, z), (x + SWX, z)]
    P.append((XE - off, z0)); return P
def band(P, w_, y, m, name):
    b = Bld()
    for sx in (-1, 1):
        for (x0, za), (x1, zb) in zip(P, P[1:]):
            if abs(x1 - x0) < 1e-6: a, c = sorted((sx * x0 - w_ / 2, sx * x0 + w_ / 2)); b.bx(a, c, y, y + .2, min(za, zb) - w_ / 2, max(za, zb) + w_ / 2)
            else: a, c = sorted((sx * x0, sx * x1)); b.bx(a - w_ / 2, c + w_ / 2, y, y + .2, za - w_ / 2, za + w_ / 2)
    b.bx(-P[0][0], P[0][0], y, y + .2, P[0][1] - w_ / 2, P[0][1] + w_ / 2); b.done(name, m, .012)
band(outline(.16, 0), .20, WY - .05, MAR, 'MarbleEdge'); band(outline(.42, 0), .055, WY - .035, bump(mat('Brass', '#C9943F', .24, 1), 14, .05, .02, 4), 'BrassLine')
b = Bld(); b.bx(-CW - .12, CW + .12, WY - .18, WY + 1.1, TOPZ, TOPZ + .22)
for k in range(SN):
    for sx in (-1, 1): a, c = sorted((sx * (CW + SWX * k), sx * (CW + SWX * (k + 1) + .12))); b.bx(a, c, WY - .18, WY + 1.1, TOPZ - SH * (k + 1), TOPZ - SH * (k + 1) + .18)
for sx in (-1, 1): a, c = sorted((sx * XE, sx * 15)); b.bx(a, c, WY - .18, WY + 1.1, zE - SH, zE - SH + .2)
b.done('Coping', RED2, .03)
# ---- marble sun scale on the wall, engraved, with a brass gnomon
def scale(cx, cz, r0, r1, a0, a1, y):
    n = 160; V = []; F = []
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n)
        for r, yy in ((r0, WY), (r0, y), (r1, y), (r1, WY)): V.append((cx + r * math.sin(a), yy, cz + r * math.cos(a)))
    for k in range(n):
        for q in range(3): F.append((k * 4 + q, k * 4 + q + 1, k * 4 + 5 + q, k * 4 + 4 + q))
    F += [(0, 1, 2, 3), tuple(n * 4 + q for q in range(4))]
    o = mesh('Scale', V, F, MAR, None, False); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); bv = o.modifiers.new('b', 'BEVEL'); bv.width = .015; bv.segments = 3; bv.limit_method = 'ANGLE'
    for k in range(121):
        a = math.radians(a0 + 3 + (a1 - a0 - 6) * k / 120); L_ = .42 if k % 8 == 0 else .24 if k % 4 == 0 else .13; w_ = .022 if k % 8 == 0 else .012; s_, c_ = math.sin(a), math.cos(a); Q = []
        for r, t_ in ((r1 - .06, -w_), (r1 - .06, w_), (r1 - .06 - L_, w_), (r1 - .06 - L_, -w_)): Q.append((cx + r * s_ + t_ * c_, y - .004, cz + r * c_ - t_ * s_))
        mesh('Tick', Q, [(0, 1, 2, 3)], INK, None, False)
GX, GZ = 0, 5.9; BRA = bpy.data.materials['Brass']
scale(GX, GZ, 3.95, 4.62, -90, 90, WY - .06)
for r in (3.82, 4.76): tube('ScaleLine', [(GX + r * math.sin(math.radians(a)), WY - .03, GZ + r * math.cos(math.radians(a))) for a in range(-90, 91, 1)], .022, BRA)
# ---- flanking stairs that climb outward
for sx in (-1, 1):
    b = Bld(); bm_ = Bld()
    for k in range(9):
        xa = 4.15 + .52 * k; z = 2.3 + .52 * (k + 1); a, c = sorted((sx * xa, sx * 14)); b.bx(a, c, 2.6, WY, z - .52, z - .004); a, c = sorted((sx * (xa - .05), sx * (xa + .09))); bm_.bx(a, c, 2.57, WY, z - .11, z + .004)
    b.done('Stair', RED2, .02); bm_.done('Nosing', MAR, .012)
# ---- steps carrying the inscriptions
PZ, PF, Z1 = 2.30, -2.5, .70; L0 = -3.75
b = Bld(); x = -13
while x < 13: w_ = 2.6; b.bx(x + .01, x + w_ - .01, PF + .12, WY, 0, PZ - .14); x += w_
b.bx(-14, 14, PF + .06, PF + 1, .2, PZ - .14); b.bx(-14, 14, L0 + .06, PF + .5, -.3, Z1 - .12); b.done('Steps', DK, .015)
b = Bld(); y = PF + .42
while y < WY:
    x = -14 - random.uniform(0, 1.5)
    while x < 14: w_ = random.uniform(1.9, 2.7); b.bx(x + .012, x + w_ - .012, y + .012, y + 1.5, PZ - .15, PZ + random.uniform(-.008, 0)); x += w_
    y += 1.512
x = -14
while x < 14: b.bx(x + .012, x + 2.3, L0 + .36, PF + .3, Z1 - .13, Z1); x += 2.31
b.done('Treads', RED2, .018)
b = Bld(); x = -14
while x < 14: b.bx(x + .006, x + 3.1, PF - .14, PF + .42, PZ - .15, PZ + .004); b.bx(x + .9, x + 4.0, L0 - .12, L0 + .36, Z1 - .13, Z1 + .004); x += 3.106
b.done('NosingF', MAR, .03)
def inscription(nm, PX, z0, z1, yf, base, full):
    hm = np.load(TD + f'/{nm}.npy'); nx, nz = 3600, max(200, int(3600 * (z1 - z0) / (2 * PX)));
    gx_, gz_ = np.meshgrid(np.linspace(-PX, PX, nx), np.linspace(z0, z1, nz))
    iy = np.clip(((z1 - gz_) / (z1 - z0) * hm.shape[0]).astype(int), 0, hm.shape[0] - 1); ix = np.clip(((gx_ + PX) / (2 * PX) * hm.shape[1]).astype(int), 0, hm.shape[1] - 1)
    h = hm[iy, ix]; co = np.stack([gx_, yf + .03 * np.exp(-((h - .5) / .22) ** 2), gz_], -1).reshape(-1, 3).astype('f4'); me = bpy.data.meshes.new('Ins'); id_ = np.arange(nx * nz).reshape(nz, nx)
    fa = np.stack([id_[:-1, :-1], id_[:-1, 1:], id_[1:, 1:], id_[1:, :-1]], -1).reshape(-1, 4).astype('i4'); nf = len(fa)
    me.vertices.add(len(co)); me.vertices.foreach_set('co', co.ravel()); me.loops.add(nf * 4); me.loops.foreach_set('vertex_index', fa.ravel()); me.polygons.add(nf); me.polygons.foreach_set('loop_start', np.arange(0, nf * 4, 4, dtype='i4'))
    ul = me.uv_layers.new(name='UV'); uv = np.stack([(gx_ + PX) / (2 * PX), (gz_ - z0) / (z1 - z0)], -1).reshape(-1, 2).astype('f4'); ul.data.foreach_set('uv', uv[fa.ravel()].ravel()); me.update(calc_edges=True); me.validate(); me.shade_smooth()
    INS = base.copy(); t_ = INS.node_tree; B_ = t_.nodes['Principled BSDF']; im_ = t_.nodes.new('ShaderNodeTexImage'); im_.image = bpy.data.images.load(TD + f'/{nm}.png'); im_.image.colorspace_settings.name = 'Non-Color'
    g_ = t_.nodes.new('ShaderNodeBsdfPrincipled'); g_.inputs['Base Color'].default_value = lin('#F6EFE0'); g_.inputs['Roughness'].default_value = .4; g_.inputs['Emission Color'].default_value = lin('#FFF6E6'); g_.inputs['Emission Strength'].default_value = .22
    mx = t_.nodes.new('ShaderNodeMixShader'); out_ = [n for n in t_.nodes if n.type == 'OUTPUT_MATERIAL'][0]; t_.links.new(im_.outputs[0], mx.inputs[0]); t_.links.new(B_.outputs[0], mx.inputs[1]); t_.links.new(g_.outputs[0], mx.inputs[2]); t_.links.new(mx.outputs[0], out_.inputs['Surface'])
    me.materials.append(INS); put('Inscription', me)
inscription('t1', 7, Z1, PZ - .15, PF, DK, 1); inscription('t2', 7, .0, Z1 - .13, L0, DK, 1)
mesh('Ground', [(-40, -20, -.02), (40, -20, -.02), (40, L0 + .2, -.02), (-40, L0 + .2, -.02)], [(0, 1, 2, 3)], FLR)
# ---- small brass-and-marble sundial on the right, brass plumb weights on the left
def vl(prof, x, y, z, m, s=1): o = lathe('L', prof, m, None, 96, .006); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); o.scale = (s, s, s); return o
def pyramid(x, y, z, s, n, m):
    b = Bld()
    for k in range(n): r = s * (1 - k / n * .72); b.bx(x - r, x + r, y - r, y + r, z + s * .30 * k, z + s * .30 * (k + 1) - .004)
    b.done('StepStone', m, .018); return z + s * .30 * n
zt = pyramid(3.75, -.55, PZ, .92, 4, RED2)
vl([(0, 0), (.50, 0), (.52, .03), (.52, .09), (.49, .12), (0, .12)], 3.75, -.55, zt, MAR, 1.25); zt += .15
for k in range(24):
    a = math.radians(15 * k); r0, r1 = (.46, .58) if k % 3 else (.40, .58); tube('DT', [(3.75 + r0 * math.cos(a), -.55 + r0 * math.sin(a), zt + .004), (3.75 + r1 * math.cos(a), -.55 + r1 * math.sin(a), zt + .004)], .009, INK)
b = Bld(); b.V += [(3.75 + dx, -.55 + dy, zt + dz) for dx in (-.03, .03) for dy, dz in ((-.42, 0), (.42, 0), (.42, .95))]; b.F += [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]; o = b.done('DialG', BRA, .008)
for v in o.data.vertices: pass
o.rotation_euler = (0, 0, 0)
pl = [(0, 0), (.05, .12), (.22, .52), (.26, .66), (.24, .76), (.10, .84), (.08, .92), (.13, .98), (.10, 1.05), (0, 1.06)]
# lying brass hemisphere bowl (star bowl) on marble base, left
vl([(0, 0)] + smooth([(.34, 0), (.36, .04), (.30, .10), (.12, .18), (.10, .28), (.16, .36), (.40, .46), (.66, .70), (.80, 1.02), (.83, 1.08), (.79, 1.09), (.74, 1.0), (.60, .74), (.38, .54), (0.001, .46)], 10), -4.15, .15, PZ, BRA, 1.12)
# fallen bougainvillea bracts
def bract(m):
    V = []; F = []; nu, nv = 10, 8
    for i in range(nu + 1):
        u = i / nu
        for j in range(nv + 1): v = j / nv * 2 - 1; w_ = .5 * math.sin(math.pi * min(1, u * .93 + .07)) ** .8 * (1 - .25 * u); V.append((v * w_, u, .22 * u * u + .18 * v * v + .03 * math.sin(9 * u + 4 * v)))
    for i in range(nu):
        for j in range(nv): a = i * (nv + 1) + j; F.append((a, a + 1, a + nv + 2, a + nv + 1))
    me = bpy.data.meshes.new('br'); me.from_pydata(V, [], F); me.materials.append(m); me.shade_smooth(); return me
BM = [bract(mat('Br%d' % i, c, .55, Subsurface_Weight=.3, Subsurface_Scale=.1)) for i, c in enumerate(('#D8267C', '#C31A69', '#E8488F'))]
R_ = random.Random(4)
for x, y, n, sd, z in ((-3.4, -1.6, 9, .55, PZ), (2.5, -1.9, 4, .5, PZ), (-4.6, -3.1, 6, .5, Z1), (4.2, -3.1, 4, .4, Z1)):
    for _ in range(n):
        o = put('Bract', R_.choice(BM)); sc = R_.uniform(.2, .3); yy = y + R_.gauss(0, .25); yy = min(max(yy, (PF if z == PZ else L0) + .05), 2 if z == PZ else PF - .35)
        o.location = (x + R_.gauss(0, sd), yy, z + .02); o.rotation_euler = (R_.uniform(-.3, .3), R_.uniform(-.3, .3), R_.uniform(0, 6.3)); o.scale = (sc,) * 3
# ---- sky
sm = bpy.data.materials.new('Sky'); sm.use_nodes = True; t_ = sm.node_tree; t_.nodes.clear(); ti = t_.nodes.new('ShaderNodeTexImage'); ti.image = bpy.data.images.load(TD + '/sky.png'); e_ = t_.nodes.new('ShaderNodeEmission'); e_.inputs[1].default_value = 1.15; o_ = t_.nodes.new('ShaderNodeOutputMaterial'); t_.links.new(ti.outputs[0], e_.inputs[0]); t_.links.new(e_.outputs[0], o_.inputs[0])
o = mesh('Sky', [(-36, 70, -8), (36, 70, -8), (36, 70, 52), (-36, 70, 52)], [(0, 1, 2, 3)], sm); uv = o.data.uv_layers.new()
for lp in o.data.loops: uv.data[lp.index].uv = ((0, 0), (1, 0), (1, 1), (0, 1))[lp.vertex_index]
o.visible_shadow = False
# ---- light: one hard late-morning sun through leaves, blue sky fill
fn = SRC[SRC.index(M + 'light'):]; exec(fn[:fn.index('area((-9')])
sl = bpy.data.lights.new('Sun', 'SUN'); sl.energy = 6.2; sl.angle = math.radians(.55); sl.color = (1, .87, .70); so = put('Sun', sl); SD = Vector((.62, .88, -.80)).normalized(); so.rotation_euler = SD.to_track_quat('-Z', 'Y').to_euler()
LFM = mat('Gobo', '#203010', .9); RG = random.Random(11); V = []; F = []
def leafat(c, sc):
    d = Vector((RG.gauss(0, 1), RG.gauss(0, 1), RG.gauss(0, 1))).normalized(); s_ = d.cross(SD).normalized(); b_ = len(V)
    for u, w_ in ((0, 0), (.35, .2), (1, 0), (.35, -.2)): V.append(c + d * u * sc + s_ * w_ * sc)
    F.append((b_, b_ + 1, b_ + 2, b_ + 3))
for tx, tz, n, sp in ((-4.6, 9.8, 70, .9), (-5.6, 7.6, 55, .8), (4.9, 8.3, 45, .8)):
    c0 = Vector((tx, WY, tz)) - SD * 10
    for _ in range(n): leafat(c0 + Vector((RG.gauss(0, sp), RG.gauss(0, sp * .4), RG.gauss(0, sp * .8))), RG.uniform(.5, .9))
o = mesh('Leaves', V, F, LFM, None, False); o.visible_camera = False; o.visible_glossy = False
area((9, -6, 9), (0, 0, 6.2), 1.6, 650, (1, .92, .82), 9); area((-9, -2, 8), (0, 0, 6), 1.4, 420, (.85, .92, 1), 10); area((0, -18, 3), (0, -2, 1.6), 9, 420, (1, .93, .85), 3.5); area((5, -9, 12), (0, 0, 6), 3, 350, (1, .97, .92))
for o in list(C.objects):
    if o.type == 'LIGHT': o.visible_camera = False
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.50, .64, .92, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .40
