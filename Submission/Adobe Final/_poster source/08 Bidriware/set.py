"""Bidriware poster: a Bidri artisan's workbench. Steel chronograph with a black ceramic bezel and a grooved navy rubber strap
lies tilted on a walnut bench beside an inlay tray, hammer and chisels; inlaid Bidri vessels and a warm bulb blur behind."""
import sys, bpy, bmesh, json
from mathutils import noise, Matrix
PO = 'D:/Watch Face Design/Posters/'
SRC = open(PO + '01. Mehendi Lines/scene.py', encoding='utf8').read(); M = '# ---------------------------------------------------------------- '
T8 = open(PO + '08. Train Departure Board/set.py', encoding='utf8').read()
watch = SRC[:SRC.index(M + 'set')]
watch = watch.replace("(2.0, .95), (2.16, .85), (2.33, .6), (2.36, .25), (2.36, -.02), (2.30, -.10), (2.22, -.10)", "(1.7, .95), (1.95, .90), (2.13, .80), (2.25, .66), (2.33, .48), (2.36, .28), (2.36, .10), (2.335, -.06), (2.28, -.14), (2.22, -.14)")
watch = watch.replace("[(2.30, -.06), (2.34, -.12), (2.27, -.25), (2.17, -.30), (2.10, -.27), (2.085, -.18)]", "[(2.30, -.10), (2.315, -.15), (2.27, -.215), (2.20, -.255), (2.12, -.25), (2.085, -.18)]")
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
exec(open('bench.py', encoding='utf8').read())
exec(open('strap8.py', encoding='utf8').read())
# ---- pose: tilt back so the face looks up at the camera; the case's lower edge and the loop's rear both touch the bench
def zmin(prefixes):
    bpy.context.view_layer.update(); z = 1e9
    for o in W.children_recursive:
        if o.type == 'MESH' and any(o.name.startswith(p) for p in prefixes):
            for v in o.data.vertices: z = min(z, (o.matrix_world @ v.co).z)
    return z
best = None
for t in range(6, 60):
    W.rotation_euler = (-math.radians(t), 0, math.radians(YAW)); W.location = (0, 0, 0)
    d = abs(zmin(('Case', 'Lug', 'Guard')) - zmin(('StrapTop', 'StrapBot', 'Keeper')))
    if best is None or d < best[0]: best = (d, t)
import os
TILT = float(os.environ.get('TILT', 8))
W.rotation_euler = (-math.radians(TILT), 0, math.radians(YAW)); W.location = (-.4, -.6, 0)
W.location.z = PT + .02 - zmin(('Case', 'Lug', 'Guard', 'StrapTop', 'StrapBot', 'Keeper', 'Frame'))
bpy.context.view_layer.update()
lz = zmin(('Lug',)); gap = lz - PT
if .05 < gap < .6:
    pts = [o.matrix_world @ v.co for o in W.children_recursive if o.type == 'MESH' and o.name.startswith('Lug') for v in o.data.vertices]
    pts = [p for p in pts if p.z < lz + .02]; cx = sum(p.x for p in pts) / len(pts); cy = sum(p.y for p in pts) / len(pts)
    box('Offcut', (3.8, 2.4, gap + .05), WAL, (cx, cy, PT + gap / 2 - .025), None, .06, YAW)
print('TILT', TILT, best, gap)
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .5').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.6))').replace('cam.lens = 52', 'cam.lens = 48.5').replace('exposure = .15', 'exposure = .0'))
