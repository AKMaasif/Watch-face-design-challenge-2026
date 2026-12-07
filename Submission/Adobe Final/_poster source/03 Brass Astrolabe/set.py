"""Brass Astrolabe poster: stone observatory at dusk. Leather strap watch on an inscribed plinth."""
import sys, bpy, bmesh
from mathutils import noise
PO = 'D:/Watch Face Design/Posters/'
SRC = open(PO + '01. Mehendi Lines/scene.py', encoding='utf8').read(); M = '# ---------------------------------------------------------------- '
T8 = open(PO + '08. Train Departure Board/set.py', encoding='utf8').read()
watch = SRC[:SRC.index(M + 'set')]
for a, b in (("'#D99B7C', .1, 1", "'#EDC06A', .07, 1"), ("'#C98668', .27, 1", "'#DDAE5A', .23, 1"), ("'#1A0A05'", "'#05060F'")):
    assert a in watch, a
    watch = watch.replace(a, b)
watch = watch.replace("COPBR = bump(mat('CopperBrushed', '#DDAE5A', .23, 1)", "COPBR = bump(mat('SteelBr', '#C9CDD3', .2, 1)")
watch = watch.replace("(2.30, -.06), (2.34, -.12), (2.27, -.25), (2.17, -.30), (2.10, -.27), (2.085, -.18)", "(2.30, -.05), (2.335, -.09), (2.335, -.13), (2.29, -.21), (2.20, -.27), (2.13, -.265), (2.085, -.18)")
exec(watch[:watch.index("for ang, rr, ln, nm in")])
OLD = open(PO + '04. Chalk & Slate/set.py', encoding='utf8').read(); exec(OLD[OLD.index('def wood'):OLD.index('def chm')])
TD = sys.argv[4]
exec(T8[T8.index('def tube'):T8.index('LBR =')])
def smooth(p, n=8):
    o = []; q = [p[0]] + list(p) + [p[-1]]
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; o.append(tuple(.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w_) * t * t + (3 * y - x - 3 * z + w_) * t ** 3) for x, y, z, w_ in zip(a, b, c, e)))
    return o + [tuple(p[-1])]
exec(open('strap.py', encoding='utf8').read())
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
exec(open('observatory.py', encoding='utf8').read())
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .5').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))').replace('cam.lens = 52', 'cam.lens = 48.5').replace('exposure = .15', 'exposure = .2'))
