# Dawn doorstep: red-oxide floor with a fresh rice-flour pulli kolam, carved teak threshold step with a turmeric band
# and kumkum dots, teak door frame with brass studs, doors open on a warm room, mango-leaf and marigold thoranam,
# brass kuthu vilakku, marigolds. Low sunrise from the front left. Z up, camera looks +y.
def vl(nm, prof, m, x, y, z=0, s=1, n=128, bw=.01):          # upright lathe, prof (r, height)
    o = lathe(nm, [(r, h) for r, h in prof], m, None, n, bw); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x, y, z); o.scale = (s, s, s); return o
TEAK = wood('Teak', '#6A3518', '#3C1A0A', 'X', 1, .36, .5); TEAKV = wood('TeakV', '#6A3518', '#3C1A0A', 'Z', 1, .36, .5)
TURM = bump(mat('Turmeric', '#B86400', .8), 7, .25, .02, colvar=('#A35300', '#C97000', 2.5))
KUM = mat('Kumkum', '#8A040C', .6)
LIME = bump(bump(mat('Lime', '#E6D2AE', .88), 1.3, .3, .25, 5, colvar=('#D7BE93', '#EEDDBB', .3)), 26, .2, .03)
BRS = bump(mat('LampBrass', '#D9A44A', .2, 1), 14, .06, .02, 4, rough=(.14, .32))
# flames render in a green key colour; flames.py shades them
FLM = bpy.data.materials.new('Flame'); FLM.use_nodes = True; t_ = FLM.node_tree; t_.nodes.clear(); e_ = t_.nodes.new('ShaderNodeEmission'); e_.inputs[0].default_value = (0, 1, .25, 1); e_.inputs[1].default_value = 1.5; o_ = t_.nodes.new('ShaderNodeOutputMaterial'); t_.links.new(e_.outputs[0], o_.inputs[0])
# ---- red-oxide floor carrying the kolam
FL = mat('RedOxide', '#7A2116', .18, 0, Coat_Weight=.9, Coat_Roughness=.07); t = FL.node_tree; n = t.nodes; L = t.links; b = n['Principled BSDF']
co = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / 16, 1 / 10, 1); mp.inputs['Location'].default_value = (.5, .6, 0); L.new(co.outputs['Object'], mp.inputs[0])
im = n.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(TD + '/kolam.png'); im.image.colorspace_settings.name = 'Non-Color'; im.extension = 'CLIP'; L.new(mp.outputs[0], im.inputs[0])
nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .35; nz.inputs['Detail'].default_value = 6; L.new(co.outputs['Object'], nz.inputs['Vector'])
cr = n.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = lin('#561309'); e[1].color = lin('#7A2012'); e[0].position = .35; e[1].position = .65; L.new(nz.outputs[0], cr.inputs[0])
mx = n.new('ShaderNodeMixRGB'); mx.inputs[2].default_value = lin('#F4EFE4'); L.new(im.outputs[0], mx.inputs[0]); L.new(cr.outputs[0], mx.inputs[1]); L.new(mx.outputs[0], b.inputs['Base Color'])
for inp, lo, hi in (('Roughness', .18, .95), ('Coat Weight', .9, 0.)):
    r_ = n.new('ShaderNodeMapRange'); r_.inputs[3].default_value = lo; r_.inputs[4].default_value = hi; L.new(im.outputs[0], r_.inputs[0]); L.new(r_.outputs[0], b.inputs[inp])
u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = .5; u.inputs['Distance'].default_value = .012; L.new(im.outputs[0], u.inputs['Height']); L.new(u.outputs[0], b.inputs['Normal'])
mesh('Floor', [(-40, -30, 0), (40, -30, 0), (40, 30, 0), (-40, 30, 0)], [(0, 1, 2, 3)], FL)
# ---- carved teak threshold step
PT = 1.42; SF = -2.0; SB = 4.4
box('StepBody', (10.4, SB - SF, 1.2), TEAK, (0, (SF + SB) / 2, .6), None, .03)
box('StepTop', (10.7, SB - SF + .3, .22), TEAK, (0, (SF + SB) / 2 - .15, 1.31), None, .05)
box('Turmeric', (10.34, .03, 1.0), TURM, (0, SF - .012, .62), None, .006)
bk = ball(KUM)
for k in range(9): o = put('Kumkum', bk); o.location = (-4.6 + 1.15 * k, SF - .03, .64); o.scale = (.13, .025, .13)
box('Sill', (7.4, 1.1, PT), TEAK, (0, SB + .5, PT / 2), None, .02)
bt = ball(TEAK)
for k in range(38): o = put('Bead', bt); o.location = (-5.18 + .28 * k, SF - .3, 1.31); o.scale = (.11, .06, .085)
# ---- wall and door frame
WY = SB
box('WallL', (36, 1.0, 30), LIME, (-4.6 - 18, WY + .5, 15), None, .02); box('WallR', (36, 1.0, 30), LIME, (4.6 + 18, WY + .5, 15), None, .02)
box('WallT', (9.4, 1.0, 17), LIME, (0, WY + .5, 13.1 + 8.5), None, .02)
for sx in (-1, 1):
    box('Jamb', (.9, 1.3, 13.1 - PT), TEAKV, (sx * 4.15, WY + .45, PT + (13.1 - PT) / 2), None, .04)
    box('JambBead', (.22, .1, 12.1 - PT), TEAKV, (sx * 3.84, WY - .65, PT + (12.1 - PT) / 2), None, .03)
box('Lintel', (10.2, 1.5, 1.1), TEAK, (0, WY + .4, 12.6), None, .05); box('LintelCap', (10.6, 1.7, .22), TEAK, (0, WY + .4, 13.2), None, .04)
bb_ = ball(BRS)
for sx in (-1, 1):
    for k in range(12): o = put('Stud', bb_); o.location = (sx * 4.15, WY - .64, 2.1 + .87 * k); o.scale = (.07, .05, .07)
for k in range(15): o = put('Stud', bb_); o.location = (-4.2 + .6 * k, WY - .79, 12.25); o.scale = (.065, .05, .065)
b = Bld(); b.medal(0, WY - .76, 12.75, (0, -1), .38); b.done('Lotus', TEAK, .01)
# doors open inward on a warm room
for sx in (-1, 1):
    d_ = Vector((-sx * math.cos(math.radians(74)), math.sin(math.radians(74)), 0)); h = Vector((sx * 3.72, WY + 1.0, 0))
    lf = box('DoorLeaf', (3.6, .28, 10.5), TEAKV, tuple(h + d_ * 1.82 + Vector((0, 0, PT + 5.3))), None, .03, -sx * 74)
    for zc in (2.7, 7.3):
        box('Panel', (2.7, .05, 3.6), TEAKV, (0, -.13, zc - 5.3), lf, .02); box('Panel', (2.7, .05, 3.6), TEAKV, (0, .13, zc - 5.3), lf, .02)
    for k in range(5):
        for zc in (.5, 5.0, 9.6): o = put('Stud', bb_, lf); o.location = (-1.4 + .7 * k, -.17, zc - 5.3); o.scale = (.08, .06, .08)
mesh('RoomFloor', [(-9, WY + 1, PT - .02), (9, WY + 1, PT - .02), (9, 22, PT - .02), (-9, 22, PT - .02)], [(0, 1, 2, 3)], mat('RoomFloor', '#4A1A10', .25, Coat_Weight=.6))
RW = mat('RoomWall', '#8E6A48', .9)
mesh('RoomBack', [(-9, 20, 0), (-9, 20, 18), (9, 20, 18), (9, 20, 0)], [(0, 1, 2, 3)], RW)
for sx in (-1, 1): mesh('RoomSide', [(sx * 9, WY + 1, 0), (sx * 9, 20, 0), (sx * 9, 20, 18), (sx * 9, WY + 1, 18)], [(0, 1, 2, 3)], RW)
mesh('RoomCeil', [(-9, WY + 1, 14), (9, WY + 1, 14), (9, 20, 14), (-9, 20, 14)], [(0, 1, 2, 3)], RW)
# ---- marigolds and mango leaves
def mari_mesh(col, name):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1); o = bpy.context.object; me = o.data
    for v in me.vertices:
        p = v.co.copy(); q = noise.noise(p * 5.5) * .5 + noise.noise(p * 14) * .4 + noise.noise(p * 30) * .2; v.co = p * (1 + .2 * q); v.co.z *= .72
    me.shade_smooth(); me.materials.append(bump(mat(name, col, .7), 22, 1.0, .02, 2, 'VORO')); bpy.data.objects.remove(o); return me
MO, MY = mari_mesh('#D84300', 'MarigoldO'), mari_mesh('#EB8A00', 'MarigoldY')
def mari(p, s=.2, me=None, tilt=0):
    o = put('Mari', me or random.choice((MO, MO, MY))); o.location = p; o.scale = (s, s, s); o.rotation_euler = (random.uniform(-tilt, tilt), random.uniform(-tilt, tilt), random.random() * 6.3); return o
LEAF = mat('MangoLeaf', '#2A5418', .4, Coat_Weight=.15, Coat_Roughness=.3, Subsurface_Weight=.1)
V = []; F = []; nu, nv = 24, 6
for i in range(nu + 1):
    a = i / nu; hw = .17 * math.sin(math.pi * min(1, a * 1.08) ** .75) + .004
    for j in range(nv + 1): v = j / nv * 2 - 1; V.append((v * hw, -.05 * abs(v) * hw / .17 - .06 * a * a, -.9 * a))
for i in range(nu):
    for j in range(nv): F.append((i * (nv + 1) + j, i * (nv + 1) + j + 1, (i + 1) * (nv + 1) + j + 1, (i + 1) * (nv + 1) + j))
LM = mesh('LeafMesh', V, F, LEAF).data; bpy.data.objects.remove(bpy.data.objects['LeafMesh'])
TH = [(-4.7 + 9.4 * k / 60, WY - 1.0, 12.05 - .18 * math.sin(math.pi * k / 60)) for k in range(61)]
tube('Cord', TH, .02, mat('Cord', '#C9A46A', .7))
for k in range(0, 61, 4):
    p = Vector(TH[k]); o = put('Leaf', LM); o.location = p + Vector((0, -.05, -.05)); o.rotation_euler = (math.radians(random.uniform(-8, 8)), math.radians(random.uniform(-10, 10)), math.radians(random.uniform(-15, 15)))
for k in range(2, 61, 4):
    for q in range(3): mari(Vector(TH[k]) + Vector((0, -.08, -.18 - .3 * q)), .16, MO if q % 2 == 0 else MY)
for p, s in (((-5.7, -3.2, .1), .24), ((-5.0, -3.9, .1), .22), ((-6.3, -2.6, .1), .2), ((5.5, -3.5, .1), .24), ((6.2, -2.8, .1), .2), ((4.8, -4.1, .1), .2),
             ((3.4, -1.55, PT + .1), .21), ((4.2, -1.1, PT + .1), .2)):
    mari(p, s, tilt=.3)
# ---- brass kuthu vilakku and a brass plate of marigolds
def flame(x, y, z, s=1, pw=9):
    V = []; F = []; n = 16
    for j in range(13):
        u = j / 12; r = .085 * s * math.sin(math.pi * (u ** .62)) + .001
        for i in range(n): a = 2 * math.pi * i / n; V.append((x + r * math.cos(a) + .02 * s * u * u, y + r * math.sin(a), z + .42 * s * u))
    for j in range(12):
        for i in range(n): p = (i + 1) % n; F.append((j * n + i, j * n + p, (j + 1) * n + p, (j + 1) * n + i))
    fo = mesh('Flame', V, F, FLM); fo.visible_shadow = fo.visible_diffuse = fo.visible_glossy = fo.visible_transmission = False
    l = bpy.data.lights.new('fl', 'POINT'); l.energy = pw; l.color = (1, .55, .2); l.shadow_soft_size = .12; put('fl', l).location = (x, y, z + .3 * s)
def lamp(x, y, z0, s):
    pr = [(0, 0), (.78, 0), (.80, .06), (.70, .12), (.66, .2), (.48, .28), (.30, .40), (.20, .55), (.16, .7)]
    for z in (.9, 1.7, 2.5): pr += [(.11, z - .2), (.11, z - .08), (.2, z - .04), (.25, z + .04), (.2, z + .12), (.11, z + .16), (.10, z + .3)]
    pr += [(.12, 3.0), (.24, 3.1), (.40, 3.16), (.62, 3.3), (.66, 3.42), (.62, 3.42), (.5, 3.34), (.2, 3.28), (.14, 3.36), (.10, 3.5), (.2, 3.56), (.24, 3.66), (.16, 3.78), (.08, 3.86), (.10, 3.95), (.03, 4.15), (0, 4.2)]
    vl('Lamp', pr, BRS, x, y, z0, s, 96)
    for k in range(5): a = -math.pi / 2 + (k - 2) * 1.1; flame(x + s * .56 * math.cos(a), y + s * .56 * math.sin(a), z0 + s * 3.42, s, 12)
lamp(-4.05, 1.0, PT, 1.12)
vl('Plate', [(0, 0), (.6, 0), (.95, .08), (1.0, .14), (.97, .15), (.9, .1), (0, .06)], BRS, 4.2, 1.9, PT, 1)
for k, (dx, dy) in enumerate(((0, 0), (.42, .1), (-.38, .18), (.1, .45), (.15, -.4), (-.3, -.3))): mari((4.2 + dx, 1.9 + dy, PT + .2), .19, tilt=.2)
# ---- light: low sunrise from the front left, cool dawn sky, warm room
def area(loc, tgt, size, pw, col, sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = pw; l.color = col; l.size = size
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = put('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o
sl = bpy.data.lights.new('sun', 'SUN'); sl.energy = 9; sl.color = (1, .64, .36); sl.angle = math.radians(1.2)
so = put('sun', sl); so.rotation_euler = Vector((.78, .5, -.37)).to_track_quat('-Z', 'Y').to_euler()
area((-8, -8, 12), (0, 0, 5), 3.2, 600, (1, .86, .72)); area((9, -4, 8), (0, 0, 5), 1.3, 420, (.82, .86, 1), 9); area((-8, -1, 5), (0, 0, 5), .9, 200, (.8, .86, 1), 9)
area((0, -13, 13), (0, 0, 5), 8, 160, (.92, .94, 1)); area((0, -12, 2), (0, -2.5, .7), 4, 260, (1, .9, .82))
l = bpy.data.lights.new('room', 'POINT'); l.energy = 900; l.color = (1, .6, .3); l.shadow_soft_size = 2; put('room', l).location = (0, 14, 9)
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.55, .62, .85, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .22
