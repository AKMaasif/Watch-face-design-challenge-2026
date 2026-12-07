# Rectangular matte-steel case after the reference: raised thin frame, black glass, faceted right rail with flush key, corner lugs.
HX, HZ, RC = 1.75, 1.75 * 450 / 390, .70          # lit screen
STEEL = brushed('SteelMatte', '#B4B0A8', .33, 40, 40, 2, .035); STPOL = mat('SteelPol', '#D6D6D3', .11, 1); BLACK = mat('GlassBorder', '#020202', .25, 0, Specular_IOR_Level=.1)
def rr(d, y, n=20):
    hx, hz, r = HX + d, HZ + d, max(.05, RC + d); P = []
    for sx, sz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for k in range(n + 1): a = math.radians(a0 + 90 * k / n); P.append((sx * (hx - r) + r * math.cos(a), y, sz * (hz - r) + r * math.sin(a)))
    return P
def loft(name, prof, m, cap0=False, cap1=False, bw=.02, ang=20):
    V = []; F = []
    for d, y in prof: V += rr(d, y)
    N = len(V) // len(prof)
    for i in range(len(prof) - 1):
        for q in range(N): p = (q + 1) % N; F.append((i * N + q, i * N + p, i * N + N + p, i * N + N + q))
    if cap0: F.append(tuple(range(N)))
    if cap1: F.append(tuple((len(prof) - 1) * N + q for q in range(N)))
    o = mesh(name, V, F, m, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
    if bw: b = o.modifiers.new('b', 'BEVEL'); b.width = bw; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(ang); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
    return o
loft('Frame', [(.155, -.16), (.165, -.235), (.215, -.245), (.30, -.16)], STPOL)
loft('Body', [(.30, -.16), (.335, -.10), (.335, .42), (.29, .62), (.06, .84), (-.25, .93)], STEEL, False, True)
loft('Border', [(.17, -.185), (.06, -.195), (0, -.195), (-.3, -.172)], BLACK, bw=0)
loft('Screen', [(.0, -.17), (-.05, -.17)], mat('Screen', '#000000', .5), False, True, 0)
gm = bpy.data.materials.new('Glass'); gm.use_nodes = True; t = gm.node_tree; t.nodes.clear()
no = t.nodes.new('ShaderNodeOutputMaterial'); mx = t.nodes.new('ShaderNodeMixShader'); tr = t.nodes.new('ShaderNodeBsdfTransparent'); gl = t.nodes.new('ShaderNodeBsdfGlossy'); fz = t.nodes.new('ShaderNodeFresnel')
gl.inputs['Roughness'].default_value = .02; fz.inputs[0].default_value = 1.18
for a, b in ((fz.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (gl.outputs[0], mx.inputs[2]), (mx.outputs[0], no.inputs[0])): t.links.new(a, b)
loft('Glass', [(.165, -.20), (.12, -.235), (.06, -.25), (-.02, -.257), (-.25, -.262), (-.7, -.265)], gm, False, True, 0)
def bar(name, K, m, sx=1, bw=.03):                # sections along z: (x in, x out, y0, y1, z)
    V = []; F = []
    for a, b_, y0, y1, z in K:
        c = (b_ - a) * .55; h = y1 - y0; V += [(sx * a, y0, z), (sx * (b_ - c), y0, z), (sx * b_, y0 + h * .34, z), (sx * b_, y0 + h * .72, z), (sx * (b_ - c * .8), y1, z), (sx * a, y1, z)]
    for i in range(len(K) - 1):
        for q in range(6): p = (q + 1) % 6; F.append((i * 6 + q, i * 6 + p, i * 6 + 6 + p, i * 6 + 6 + q))
    F += [tuple(range(6)), tuple((len(K) - 1) * 6 + q for q in range(6))]
    o = mesh(name, V, F, m, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
    b = o.modifiers.new('b', 'BEVEL'); b.width = bw; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(14); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
X0 = HX + .25; e = X0 + .09
def rail(z): u = min(1, abs(z) / 1.72); return e + .015 + .15 * (1 - u * u) ** 1.1
def ry(z): u = min(1, abs(z) / 1.72); return .02 + .20 * u ** 2, .60 - .16 * u ** 2
def zs(a, b, n=9): return [a + (b - a) * k / n for k in range(n + 1)]
for a, b in ((-1.72, -.03), (.03, 1.72)): bar('Rail', [(X0, rail(z), *ry(z), z) for z in zs(a, b, 14)], STEEL)
bar('RailSlot', [(X0, rail(0) - .03, .06, .56, z) for z in (-.04, .04)], mat('Slot', '#0b0b0b', .5), 1, .002)
bar('Key', [(X0 + .05, rail(z) + .022, .19, .41, z) for z in zs(-.62, -.10, 6)], STPOL, 1, .04)
bar('RailL', [(X0, e + .02, .14, .46, z) for z in zs(-1.5, 1.5, 10)], STEEL, -1)
for sx in (-1, 1):                                # corner lugs hugging the strap
    for sz in (-1, 1):
        K = [(1.20, 1.66, .04, .80, 1.75), (1.24, 1.66, .07, .80, 2.15), (1.30, 1.64, .12, .76, 2.32), (1.33, 1.60, .22, .72, 2.39), (1.35, 1.55, .34, .66, 2.43)]
        bar('Lug', [(a, b, c, d, sz * z) for a, b, c, d, z in K], STEEL, sx, .035)
