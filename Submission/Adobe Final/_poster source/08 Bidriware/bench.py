# Bidri artisan workbench: dark walnut bench top, plaster back wall with a shelf of inlaid vessels, an inlay tray, hammer, chisels, silver wire.
# Z up, camera looks +y. Bench surface at PT.
PT = 1.0
def vl(nm, prof, m, x, y, z=0, s=1, n=128, bw=.01):
    o = lathe(nm, [(r, h) for r, h in prof], m, None, n, bw); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); o.scale = (s, s, s); return o
def bidri(name, img, H, rep, planar=0, size=1):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    co = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'], sp.inputs[0])
    if planar:
        mu = n.new('ShaderNodeCombineXYZ')
        for k, sk in ((0, 'X'), (1, 'Y')):
            ma = n.new('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = 1 / size; ma.inputs[2].default_value = .5; L.new(sp.outputs[sk], ma.inputs[0]); L.new(ma.outputs[0], mu.inputs[k])
        uv = mu.outputs[0]
    else:
        at = n.new('ShaderNodeMath'); at.operation = 'ARCTAN2'; L.new(sp.outputs['Z'], at.inputs[0]); L.new(sp.outputs['X'], at.inputs[1])
        u = n.new('ShaderNodeMath'); u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = rep / (2 * math.pi); u.inputs[2].default_value = .5; L.new(at.outputs[0], u.inputs[0])
        v = n.new('ShaderNodeMath'); v.operation = 'MULTIPLY'; v.inputs[1].default_value = 1 / H; L.new(sp.outputs['Y'], v.inputs[0])
        cm = n.new('ShaderNodeCombineXYZ'); L.new(u.outputs[0], cm.inputs[0]); L.new(v.outputs[0], cm.inputs[1]); uv = cm.outputs[0]
    im = n.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(TD + '/' + img); im.image.colorspace_settings.name = 'Non-Color'; im.extension = 'REPEAT'; L.new(uv, im.inputs[0])
    nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9; nz.inputs['Detail'].default_value = 8; L.new(co.outputs['Object'], nz.inputs['Vector'])
    cr = n.new('ShaderNodeMix'); cr.data_type = 'RGBA'; cr.inputs['B'].default_value = lin('#D9DCDF'); L.new(im.outputs[0], cr.inputs['Factor'])
    g = n.new('ShaderNodeValToRGB'); e = g.color_ramp.elements; e[0].color = lin('#15171A'); e[1].color = lin('#262A2F'); L.new(nz.outputs[0], g.inputs[0]); L.new(g.outputs[0], cr.inputs['A'])
    L.new(cr.outputs['Result'], b.inputs['Base Color'])
    for inp, lo, hi in (('Metallic', .55, 1.), ('Roughness', .42, .17)):
        r_ = n.new('ShaderNodeMapRange'); r_.inputs[3].default_value = lo; r_.inputs[4].default_value = hi; L.new(im.outputs[0], r_.inputs[0]); L.new(r_.outputs[0], b.inputs[inp])
    u_ = n.new('ShaderNodeBump'); u_.inputs['Strength'].default_value = .3; u_.inputs['Distance'].default_value = .01; L.new(im.outputs[0], u_.inputs['Height']); L.new(u_.outputs[0], b.inputs['Normal'])
    return m
WAL = wood('Walnut', '#3E2112', '#1E0E06', 'X', 1, .38, .4)
WALP = wood('WalnutP', '#4A2815', '#24110A', 'Z', 1, .45, .3)
PLS = bump(bump(mat('DarkPlaster', '#35383C', .88), 1.1, .35, .25, 5, colvar=('#2A2D31', '#41454A', .3)), 24, .2, .03)
STL = brushed('ToolSteel', '#9EA4AA', .3, 70, 3, 3, .2)
# bench top and wall
box('Bench', (40, 20, 1.0), WAL, (0, 1, PT - .5), None, .04)
box('BenchLip', (40, .5, 1.6), WALP, (0, -9, PT - .8), None, .05)
for k in range(5): box('Seam', (.02, 20, .02), mat('Seam', '#0C0604', .9), (-12 + 6 * k, 1, PT + .001), None, 0)
box('Wall', (60, 1.0, 30), PLS, (0, 11, 14), None, .02)
box('Shelf', (22, 2.2, .35), WALP, (0, 9.5, 8.5), None, .04)
box('ShelfBr', (.5, 1.8, 1.4), WALP, (-8, 9.9, 7.65), None, .03); box('ShelfBr', (.5, 1.8, 1.4), WALP, (8, 9.9, 7.65), None, .03)
# Bidri vessels on the bench and shelf
VM = bidri('BidriVessel', 'vessel.png', 4.0, 2)
VESSEL = [(0, 0), (1.0, 0), (1.22, .1), (1.5, .9), (1.62, 1.7), (1.4, 2.45), (.85, 2.95), (.52, 3.15), (.52, 3.55), (.74, 3.75), (.8, 3.9), (.55, 3.9)]
for x, y, z, s in ((-6.2, 5.2, PT, 1.35), (6.0, 6.2, PT, 1.1), (-3.3, 8.8, 8.675, .8), (3.8, 9.0, 8.675, .72), (8.2, 9.0, 8.675, .64)):
    vl('Vessel', VESSEL, VM, x, y, z, s, 128, .01)
# the lamp: a naked warm bulb on a cord, big soft bokeh behind
bulb = bpy.data.materials.new('Bulb'); bulb.use_nodes = True; bt = bulb.node_tree; bt.nodes.clear(); em = bt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .62, .26, 1); em.inputs[1].default_value = 90
oo = bt.nodes.new('ShaderNodeOutputMaterial'); bt.links.new(em.outputs[0], oo.inputs[0])
bo = ball(bulb); b_ = put('Bulb', bo); b_.location = (-5.2, 4.0, 13.0); b_.scale = (.16, .16, .16)
tube('Cord', [(-5.2, 4.0, 13.3), (-5.2, 4.0, 30)], .03, mat('CordM', '#101010', .6))
# inlay tray on the bench, front left
TRAY = bidri('BidriTray', 'tray.png', 1, 1, 1, 4.4)
tr = box('Tray', (4.4, 4.4, .16), TRAY, (-4.4, -4.6, PT + .08), None, .03, 16)
# hammer
box('HamHandle', (.34, 3.4, .34), WALP, (4.8, -5.0, PT + .17), None, .09, 24)
hh = lathe('HamHead', [(0, -.8), (.36, -.8), (.36, .8), (0, .8)], STL, None, 48, .05); hh.rotation_euler = (0, 0, math.radians(114)); hh.location = (4.1, -3.45, PT + .36)
# chisels
for k, (x, y, a) in enumerate(((3.0, -3.4, 8), (3.6, -3.7, -4), (2.4, -3.2, 14))):
    box('Chisel', (.14, 2.6, .14), STL, (x, y, PT + .09), None, .03, a); box('ChiselH', (.3, 1.0, .3), WALP, (x + .7 * math.sin(math.radians(a)), y - 1.8, PT + .18), None, .06, a)
# silver wire coils
for k, (x, y) in enumerate(((1.8, -5.4), (2.8, -5.8))):
    pts = [(x + (.75 - .05 * j / 100) * math.cos(j * .17), y + (.75 - .05 * j / 100) * math.sin(j * .17), PT + .03 + .04 * (j % 3 // 2) + .02 * j / 4 * 0.2) for j in range(260)]
    tube('Wire', pts, .03, mat('SilverWire', '#E6E8EA', .12, 1))
# light
def area(loc, tgt, size, pw, col, sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = pw; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = put('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
area((-9, -5, 14), (0, 0, 4), 3.2, 1400, (1, .72, .45)); area((9, 4, 9), (0, 0, 4), 1.4, 900, (.55, .7, 1), 9)
area((0, -12, 15), (0, 0, 3), 9, 400, (.95, .95, 1)); area((-2, -14, 2.5), (0, -2, 1), 5, 380, (1, .85, .7))
l = bpy.data.lights.new('lamp', 'POINT'); l.energy = 2200; l.color = (1, .6, .28); l.shadow_soft_size = .8; put('lamp', l).location = (-5.2, 3.0, 12.4)
l = bpy.data.lights.new('rim', 'SPOT'); l.energy = 3500; l.color = (.6, .75, 1); l.spot_size = math.radians(40); l.shadow_soft_size = .5
o = put('rim', l); o.location = (6, 12, 10); o.rotation_euler = (Vector((0, 0, 3)) - Vector((6, 12, 10))).to_track_quat('-Z', 'Y').to_euler()
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.35, .42, .6, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .12
