# Blue-hour penthouse: black marble plinth with rose-gold inlay, floor-to-ceiling window over a city at dusk,
# sheer curtain, crystal tumbler and a ceramic bowl. Z up, camera looks +y.
def marble(name, base, vein, rough=.12, sc=1.2, vein2=None):
    m = mat(name, base, rough, 0, Coat_Weight=1, Coat_Roughness=.035); t = m.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
    co = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (.4, .7, .9); L.new(co.outputs['Object'], mp.inputs[0])
    w = n.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = sc; w.inputs['Distortion'].default_value = 14; w.inputs['Detail'].default_value = 9; w.inputs['Detail Scale'].default_value = 1.6
    L.new(mp.outputs[0], w.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    e[0].color = lin(base); e[0].position = .0; e[1].color = lin(vein); e[1].position = 1; x = e.new(.93); x.color = lin(vein2 or base)
    L.new(w.outputs['Fac'], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color'])
    u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .04; u.inputs['Distance'].default_value = .01; L.new(w.outputs['Fac'], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
    return m
def vl(nm, prof, m, x, y, z=0, s=1, n=128, bw=.01):          # upright lathe, prof (r, height)
    o = lathe(nm, [(r, h) for r, h in prof], m, None, n, bw); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); o.scale = (s, s, s); return o
NERO = marble('NeroMarquina', '#08090C', '#3E424C', .09, .55, '#0D0E12')
FLOOR = marble('FloorStone', '#101218', '#2E323D', .14, .3)
RG = mat('RoseGoldInlay', '#D99B7C', .12, 1); RGB_ = bump(mat('RoseGoldSatin', '#C98668', .26, 1), 60, .05, .01)
BRZ = mat('Bronze', '#1C1A1A', .32, 1)
# ---- floor, ceiling
mesh('Floor', [(-40, -30, 0), (40, -30, 0), (40, 12, 0), (-40, 12, 0)], [(0, 1, 2, 3)], FLOOR)
mesh('Ceil', [(-40, -30, 19.5), (-40, 12, 19.5), (40, 12, 19.5), (40, -30, 19.5)], [(0, 1, 2, 3)], mat('Ceil', '#101218', .8))
# ---- window wall
WY = 12
for x in (-13.8, -4.6, 4.6, 13.8): box('Mullion', (.32, .6, 19.5), BRZ, (x, WY, 9.75), None, .03)
box('Head', (60, .8, 1.2), BRZ, (0, WY, 19.0), None, .03); box('SillTrack', (60, .7, .16), BRZ, (0, WY, .08), None, .02)
box('Transom', (60, .44, .2), BRZ, (0, WY, 15.2), None, .02)
WG = bpy.data.materials.new('WinGlass'); WG.use_nodes = True; t = WG.node_tree; t.nodes.clear(); no = t.nodes.new('ShaderNodeOutputMaterial'); mx = t.nodes.new('ShaderNodeMixShader'); tr = t.nodes.new('ShaderNodeBsdfTransparent'); gl = t.nodes.new('ShaderNodeBsdfGlossy'); fr = t.nodes.new('ShaderNodeFresnel'); gl.inputs['Roughness'].default_value = .02; fr.inputs[0].default_value = 1.2
for a, b in ((fr.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (gl.outputs[0], mx.inputs[2]), (mx.outputs[0], no.inputs[0])): t.links.new(a, b)
# (no pane: keeps the view clean of light reflections)
em = bpy.data.materials.new('City'); em.use_nodes = True; t = em.node_tree; t.nodes.clear(); tx = t.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(TD + '/city.png')
e = t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value = 1.15; ou = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(tx.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], ou.inputs[0])
grid('City', 2, 2, lambda u, v: (-30 + 60 * u, 44, -22 + 51 * v), em)
# ---- sheer curtain gathered at the right of the window
SH = mat('Sheer', '#D5D8E2', .75, Alpha=.5, Sheen_Weight=.4)
grid('Curtain', 120, 30, lambda u, v: (6.2 + 3.4 * u, WY - .9 + .32 * math.sin(u * 26) + .1 * math.sin(u * 61 + v * 3), 19.2 * v), SH)
# ---- plinth
PT = 1.40
box('PlinthFoot', (8.3, 7.4, .22), NERO, (0, .95, .11), None, .04)
box('Plinth', (7.7, 6.9, PT - .22), NERO, (0, .95, .22 + (PT - .22) / 2), None, .05)
for z in (.25,): box('Inlay', (7.73, 6.93, .03), RG, (0, .95, z), None, .008)
def letters(key, z, ext, bev, m):
    c = bpy.data.curves.new(key, 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = ext; c.bevel_depth = bev; c.bevel_resolution = 3; c.materials.append(m)
    for p in json.load(open(TD + '/text.json'))[key]:
        sp = c.splines.new('POLY'); sp.points.add(len(p) - 1); sp.use_cyclic_u = True
        for q, (x, y) in zip(sp.points, p): q.co = (x, y, 0, 1)
    o = put(key, c); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (0, -2.5 - ext, z)
letters('title', .78, .04, .01, RG); letters('tag', .37, .02, .003, RGB_)
# ---- props
CRY = mat('Crystal', '#FFFFFF', .0, 0, Transmission_Weight=1, IOR=1.5)
vl('Tumbler', [(0, .0), (.56, .0), (.58, .05), (.62, 1.05), (.57, 1.05), (.53, .26), (0, .24)], CRY, -2.75, 2.6, PT)
CER = mat('BowlCeramic', '#0A0B0E', .08, 0, Coat_Weight=1, Coat_Roughness=.02)
vl('Bowl', [(0, 0), (.45, 0), (.95, .22), (1.25, .5), (1.22, .52), (.9, .3), (0, .14)], CER, 2.7, 2.7, PT); bpy.ops.mesh.primitive_torus_add(major_radius=1.235, minor_radius=.025, major_segments=128, location=(2.7, 2.7, PT + .51)); bpy.context.object.data.materials.append(RG)
# ---- light
def area(loc, tgt, size, pw, col, sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = pw; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = put('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
area((0, 10.8, 9), (0, 0, 4), 16, 1500, (.55, .68, 1), 12)
area((-9, -7, 12), (0, 0, 5), 3.2, 2300, (1, .86, .70)); area((9, -3, 8), (0, 0, 5), 1.3, 900, (1, .78, .60), 9); area((-8, -1, 5), (0, 0, 5), .9, 380, (.80, .88, 1), 9)
area((0, -13, 13), (0, 0, 5), 8, 360, (.95, .97, 1)); area((0, -3, 14), (0, 1, 1.4), 3, 380, (1, .9, .8))
area((0, -12, 2), (0, -2.5, .7), 4, 320, (1, .92, .85))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.05, .07, .14, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .4
