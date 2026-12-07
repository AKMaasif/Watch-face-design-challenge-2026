# Bell-foundry casting yard at dusk: granite slab, brick wall with a glowing furnace mouth, a cast bronze temple bell hung from a timber beam,
# clay moulds, bronze ingots and filings, embers. Z up, camera looks +y. Slab top at PT.
PT = 1.0
def vl(nm, prof, m, x, y, z=0, s=1, n=128, bw=.01):
    o = lathe(nm, [(r, h) for r, h in prof], m, None, n, bw); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); o.scale = (s, s, s); return o
GRAN = bump(bump(mat('Granite', '#46443F', .55), 30, .25, .02, 4, colvar=('#34332F', '#5A5750', 1.2)), 140, .12, .005)
BRICK = bump(bump(mat('SootBrick', '#3A2A24', .9), 1.4, .4, .2, 5, colvar=('#241812', '#4E382E', .6)), 22, .3, .04)
BRZ = bump(mat('CastBronze', '#8E5A2C', .32, 1), 14, .15, .03, 5, rough=(.22, .5))
BRZ2 = bump(mat('CastBronze2', '#A06A36', .3, 1), 12, .12, .03, 5, rough=(.2, .46))
CLAY = bump(bump(mat('Terracotta', '#7A3E24', .85), 3, .3, .06, 5, colvar=('#5E2C18', '#93502E', 1.4)), 35, .3, .03)
TIM = wood('Timber', '#4A2E1A', '#26150B', 'X', 1, .75, .1)
TIMV = wood('TimberV', '#4A2E1A', '#26150B', 'Z', 1, .75, .1)
def glow(name, col, st):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(col) if isinstance(col, str) else col; e.inputs[1].default_value = st
    o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o.inputs[0]); return m
box('Slab', (40, 20, 1.0), GRAN, (0, 1, PT - .5), None, .04)
box('SlabLip', (40, .5, 1.6), GRAN, (0, -9, PT - .8), None, .05)
for k in range(5): box('Joint', (.02, 20, .02), mat('Joint', '#0B0A09', .9), (-12 + 6 * k, 1, PT + .001), None, 0)
box('Wall', (60, 1.0, 34), BRICK, (0, 12, 15), None, .02)
# furnace mouth: stone arch frame, glowing interior
FY = 11.3
mesh('Furnace', [(3.6, FY, PT + .3), (9.4, FY, PT + .3), (9.4, FY, PT + 5.6), (3.6, FY, PT + 5.6)], [(0, 1, 2, 3)], glow('Furn', (1, .3, .05, 1), 3.2))
box('ArchL', (.9, 1.0, 6.2), GRAN, (3.15, FY - .1, PT + 3.1), None, .05); box('ArchR', (.9, 1.0, 6.2), GRAN, (9.85, FY - .1, PT + 3.1), None, .05); box('ArchT', (7.6, 1.0, 1.0), GRAN, (6.5, FY - .1, PT + 6.1), None, .05)
# timber frame and the hung bell
box('Beam', (22, .9, .9), TIM, (0, 8.6, 15.2), None, .05)
for sx in (-1, 1): box('Post', (.9, .9, 15), TIMV, (sx * 10.5, 8.6, PT + 7.5), None, .05)
BELL = [(2.95, 0), (3.1, .1), (3.0, .25), (2.62, .7), (2.25, 1.6), (2.2, 1.7), (2.05, 1.8), (1.78, 3.2), (1.7, 3.3), (1.55, 3.4), (1.35, 4.8), (1.25, 4.9), (1.05, 5.4), (.85, 5.9), (.55, 6.1), (.3, 6.2), (0, 6.25)]
bx, bz = -6.4, 4.4
vl('Bell', smooth(BELL, 6), BRZ, bx, 8.6, bz, 1.0, 128, .02)
top_ = bz + 6.25; box('BellRope', (.2, .2, 15.2 - top_), mat('Rope', '#B79A6A', .8), (bx, 8.6, (top_ + 15.2) / 2), None, .02)
# clay moulds, bronze ingots and filings, embers. Z up, camera looks +y. Slab top at PT.
PT = 1.0
def vl(nm, prof, m, x, y, z=0, s=1, n=128, bw=.01):
    o = lathe(nm, [(r, h) for r, h in prof], m, None, n, bw); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); o.scale = (s, s, s); return o
GRAN = bump(bump(mat('Granite', '#46443F', .55), 30, .25, .02, 4, colvar=('#34332F', '#5A5750', 1.2)), 140, .12, .005)
BRICK = bump(bump(mat('SootBrick', '#3A2A24', .9), 1.4, .4, .2, 5, colvar=('#241812', '#4E382E', .6)), 22, .3, .04)
BRZ = bump(mat('CastBronze', '#8E5A2C', .32, 1), 14, .15, .03, 5, rough=(.22, .5))
BRZ2 = bump(mat('CastBronze2', '#A06A36', .3, 1), 12, .12, .03, 5, rough=(.2, .46))
CLAY = bump(bump(mat('Terracotta', '#7A3E24', .85), 3, .3, .06, 5, colvar=('#5E2C18', '#93502E', 1.4)), 35, .3, .03)
TIM = wood('Timber', '#4A2E1A', '#26150B', 'X', 1, .75, .1)
TIMV = wood('TimberV', '#4A2E1A', '#26150B', 'Z', 1, .75, .1)
def glow(name, col, st):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(col) if isinstance(col, str) else col; e.inputs[1].default_value = st
    o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o.inputs[0]); return m
box('Slab', (40, 20, 1.0), GRAN, (0, 1, PT - .5), None, .04)
box('SlabLip', (40, .5, 1.6), GRAN, (0, -9, PT - .8), None, .05)
for k in range(5): box('Joint', (.02, 20, .02), mat('Joint', '#0B0A09', .9), (-12 + 6 * k, 1, PT + .001), None, 0)
box('Wall', (60, 1.0, 34), BRICK, (0, 12, 15), None, .02)
# furnace mouth: stone arch frame, glowing interior
FY = 11.3
mesh('Furnace', [(3.6, FY, PT + .3), (9.4, FY, PT + .3), (9.4, FY, PT + 5.6), (3.6, FY, PT + 5.6)], [(0, 1, 2, 3)], glow('Furn', (1, .3, .05, 1), 3.2))
box('ArchL', (.9, 1.0, 6.2), GRAN, (3.15, FY - .1, PT + 3.1), None, .05); box('ArchR', (.9, 1.0, 6.2), GRAN, (9.85, FY - .1, PT + 3.1), None, .05); box('ArchT', (7.6, 1.0, 1.0), GRAN, (6.5, FY - .1, PT + 6.1), None, .05)
# timber frame and the hung bell
box('Beam', (22, .9, .9), TIM, (0, 8.6, 15.2), None, .05)
for sx in (-1, 1): box('Post', (.9, .9, 15), TIMV, (sx * 10.5, 8.6, PT + 7.5), None, .05)
BELL = [(2.95, 0), (3.1, .1), (3.0, .25), (2.62, .7), (2.25, 1.6), (2.2, 1.7), (2.05, 1.8), (1.78, 3.2), (1.7, 3.3), (1.55, 3.4), (1.35, 4.8), (1.25, 4.9), (1.05, 5.4), (.85, 5.9), (.55, 6.1), (.3, 6.2), (0, 6.25)]
bx, bz = -6.4, 4.4
vl('Bell', smooth(BELL, 6), BRZ, bx, 8.6, bz, 1.0, 128, .02)
for q in (-1, 1): box('BellRope', (.1, .1, 1.9), mat('Rope', '#B79A6A', .8), (bx + q * .1, 8.6, bz + 7.2), None, 0)
box('BellYoke', (.9, .45, .35), TIM, (bx, 8.6, bz + 6.4), None, .03)
for x_, y_ in ((bx - .8, 8.6), (bx + .8, 8.6)): tube('Chain', [(x_, y_, bz + 6.2), (bx + (x_ - bx) * .2, y_, 15.0)], .04, mat('Chain', '#2A2118', .5, 1))
# clay moulds
for x_, y_, s_ in ((5.0, 6.0, 1.15), (7.2, 4.4, .9), (-8.4, 5.2, 1.0)):
    vl('Mould', [(0, 0), (1.1, 0), (1.25, .15), (1.2, 1.1), (1.0, 2.0), (.8, 2.6), (.82, 2.75), (.55, 2.8), (.5, 2.4), (.2, 2.38), (0, 2.38)], CLAY, x_, y_, PT, s_, 96, .015)
# bronze ingots, front left
for k, (x_, y_, z_, a) in enumerate(((-4.8, -4.6, 0, 8), (-3.6, -4.9, 0, -6), (-4.2, -4.7, .55, 3), (-4.6, -3.4, 0, -15))):
    box('Ingot', (1.5, .75, .5), BRZ2, (x_, y_, PT + .25 + z_), None, .12, a)
# bronze filings and embers
bf = ball(BRZ2); em = ball(glow('Ember', (1, .35, .06, 1), 14)); random.seed(9)
for k in range(150):
    o = put('Fil', bf); o.location = (random.uniform(1.2, 6.2), random.uniform(-5.4, -2.4), PT + .03); r_ = random.uniform(.025, .06); o.scale = (r_, r_, r_ * .5)
for k in range(24):
    o = put('Ember', em); o.location = (random.uniform(3, 10), random.uniform(7.5, 10.8), PT + .05); r_ = random.uniform(.05, .13); o.scale = (r_, r_, r_)
# ladle with a long wooden handle
vl('LadleBowl', [(0, 0), (.55, .02), (.75, .3), (.78, .55), (.7, .55), (.66, .32), (.5, .14), (0, .1)], mat('IronDark', '#2A2724', .5, 1), 2.6, -3.2, PT + .02, 1, 64, .01)
box('LadleHandle', (.16, 4.8, .16), TIM, (2.6 + .75, -3.2 - 2.6, PT + .35), None, .04, -9)
# lights: furnace glow warm from the back right, teal fill left, soft top
def area(loc, tgt, size, pw, col, sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = pw; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = put('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
area((8, 8, 4), (0, 0, 4), 3.0, 2600, (1, .5, .18), 6)
area((-10, -6, 9), (0, 0, 4), 3.4, 1500, (.62, .85, .95)); area((0, -12, 14), (0, 0, 3), 9, 420, (1, .93, .85))
area((6, -13, 3), (0, -2, 1.5), 4, 380, (1, .75, .5))
l = bpy.data.lights.new('fur', 'POINT'); l.energy = 5000; l.color = (1, .45, .14); l.shadow_soft_size = 1.2; put('fur', l).location = (6.5, 9.5, 4.2)
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.12, .28, .33, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .35
