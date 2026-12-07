# Palace window at midday: white marble sill, a carved ivory diamond-lattice jaali screen behind throwing sun-dapple on the marble,
# brass diya, lapis bowl, jasmine blossoms, a fluted marble column. Z up, camera looks +y. Marble surface at PT.
PT = 1.0
MAR = bump(mat('WhiteMarble', '#EEE9DF', .14), 0.8, .02, .02, 4, colvar=('#DDD7CA', '#F8F5EE', .5))
IVO = bump(mat('CarvedIvory', '#E8DFCB', .5), 30, .05, .01, 3, colvar=('#D8CDB4', '#F1EAD9', 1.2))
BRS = mat('Brass', '#CFA24C', .2, 1); LAP = mat('Lapis', '#1E3FA6', .1, 0, Coat_Weight=1, Coat_Roughness=.04)
INL = mat('InlayLapis', '#233F96', .3); GLD = mat('InlayGold', '#C9A24A', .25, 1)
box('Floor', (50, 30, 1.0), MAR, (0, 2, PT - .5), None, .03)
for k, (y, m_, w_) in enumerate(((-4.6, INL, .32), (-5.1, GLD, .1), (-4.1, GLD, .1))): box('Inlay', (50, w_, .02), m_, (0, y, PT + .005), None, 0)
# lattice screen at y = 9: two families of diagonal bars, clipped to a rectangle, in an ivory frame
X0, X1, Z0, Z1, LY = -16, 16, PT, 24, 9.0
P = 2.0; BW = .42; BD = .85
def clip(p, d):
    t0, t1 = -1e9, 1e9
    for k, (lo, hi) in enumerate(((X0, X1), (Z0, Z1))):
        if abs(d[k]) < 1e-9:
            if not lo <= p[k] <= hi: return None
        else:
            a, b = (lo - p[k]) / d[k], (hi - p[k]) / d[k]; t0 = max(t0, min(a, b)); t1 = min(t1, max(a, b))
    return (t0, t1) if t0 < t1 else None
s2 = math.sqrt(.5)
for fam in (1, -1):
    d = (s2, fam * s2)
    for i in range(-40, 41):
        c = i * P
        p = (c * s2 if fam == 1 else c * s2, 0)
        # line: points where (x + fam*... ) constant; param by offset along the normal n = (-d1, d0)
        n = (-d[1], d[0]); q = (n[0] * c, (Z0 + Z1) / 2 + n[1] * c)
        r = clip(q, d)
        if not r: continue
        t0, t1 = r; mx = q[0] + d[0] * (t0 + t1) / 2; mz = q[1] + d[1] * (t0 + t1) / 2
        b_ = box('Bar', (t1 - t0, BD, BW), IVO, (mx, LY, mz), None, .03, 0); b_.rotation_euler = (0, -math.atan2(d[1], d[0]), 0)
for nm, sz, loc in (('FrL', (.9, 1.3, Z1 - Z0), (X0, LY, (Z0 + Z1) / 2)), ('FrR', (.9, 1.3, Z1 - Z0), (X1, LY, (Z0 + Z1) / 2)),
                    ('FrT', (X1 - X0, 1.3, .9), (0, LY, Z1)), ('FrB', (X1 - X0, 1.3, 1.1), (0, LY, Z0 + .55))): box(nm, sz, IVO, loc, None, .05)
# bright sky behind the screen
sky = bpy.data.materials.new('Sky'); sky.use_nodes = True; st_ = sky.node_tree; st_.nodes.clear(); em = st_.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .93, .78, 1); em.inputs[1].default_value = 5.5
oo = st_.nodes.new('ShaderNodeOutputMaterial'); st_.links.new(em.outputs[0], oo.inputs[0])
_sk = box('Sky', (80, .2, 60), sky, (0, 14, 14), None, 0); _sk.visible_shadow = False
def vl(nm, prof, m, x, y, z=0, s=1, n=96, bw=.01):
    o = lathe(nm, [(r, h) for r, h in prof], m, None, n, bw); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); o.scale = (s, s, s); return o
# column, far right
vl('Column', [(0, 0), (1.5, 0), (1.5, .5), (1.1, .7), (1.0, 1.0), (.9, 3), (.9, 12), (1.0, 12.2), (1.25, 12.6), (1.7, 13.0), (1.7, 13.6), (0, 13.6)], MAR, 8.4, 6.2, PT, 1, 96)
# brass urn, far left
vl('Urn', [(0, 0), (.8, 0), (1.1, .5), (1.25, 1.5), (1.0, 2.5), (.55, 3.0), (.5, 3.6), (.8, 3.95), (.75, 4.05), (.45, 3.85), (0, 3.8)], BRS, -7.6, 5.2, PT, 1.05, 96)
# brass diya on the sill, flame lit
vl('Diya', [(0, 0), (.5, 0), (.85, .1), (1.2, .38), (1.3, .62), (1.0, .52), (.75, .42), (0, .4)], BRS, -6.0, -1.6, PT, .8, 96)
fl = bpy.data.materials.new('Flame'); fl.use_nodes = True; ft_ = fl.node_tree; ft_.nodes.clear(); e2 = ft_.nodes.new('ShaderNodeEmission'); e2.inputs[0].default_value = (1, .6, .2, 1); e2.inputs[1].default_value = 60
o2 = ft_.nodes.new('ShaderNodeOutputMaterial'); ft_.links.new(e2.outputs[0], o2.inputs[0])
fb_ = put('Flame', ball(fl)); fb_.location = (-6.0, -1.6, PT + .62); fb_.scale = (.1, .1, .22)
l = bpy.data.lights.new('diya', 'POINT'); l.energy = 120; l.color = (1, .65, .3); l.shadow_soft_size = .15; put('diya', l).location = (-6.0, -1.7, PT + .8)
# lapis bowl
vl('LapisBowl', [(0, 0), (.6, 0), (.9, .15), (1.5, .7), (1.7, 1.05), (1.6, 1.05), (1.4, .75), (.8, .3), (0, .25)], LAP, 6.0, -1.4, PT, .85, 96)
# jasmine blossoms
JAS = mat('Jasmine', '#F6F1E4', .5)
import random; random.seed(10)
for k in range(34):
    x = random.uniform(-9, 9); y = random.uniform(-6.5, 2.5)
    if abs(x) < 3.4 and -1.5 < y < 3.5: continue
    b_ = put('Jasmine', ball(JAS)); b_.location = (x, y, PT + .06); s = random.uniform(.1, .18); b_.scale = (s, s * .9, s * .5)
# light: strong low-angle sun through the lattice, soft fills
def area(loc, tgt, size, pw, col, sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = pw; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = put('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 11; sun.color = (1, .88, .66); sun.angle = math.radians(1.2)
so = put('sun', sun); so.rotation_euler = (math.radians(56), 0, math.radians(200))
area((-8, -14, 12), (0, 0, 4), 9, 550, (1, .96, .9), 9); area((10, -10, 4), (0, 0, 3), 6, 300, (.8, .9, 1))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.85, .88, .95, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .22
