"""Pulli Kolam poster: a Tamil doorstep at sunrise. Cream lug-free watch with a black bezel and a wave-ribbed cream silicone strap
standing on a carved teak threshold, a fresh rice-flour pulli kolam on the red-oxide floor, brass lamp, marigold thoranam."""
import sys, bpy, bmesh, json
from mathutils import noise, Matrix
PO = 'D:/Watch Face Design/Posters/'
SRC = open(PO + '01. Mehendi Lines/scene.py', encoding='utf8').read(); M = '# ---------------------------------------------------------------- '
T8 = open(PO + '08. Train Departure Board/set.py', encoding='utf8').read()
T2 = open('../02 Zari Hours/temple.py', encoding='utf8').read()
watch = SRC[:SRC.index(M + 'set')]
watch = watch.replace("(2.0, .95), (2.16, .85), (2.33, .6), (2.36, .25), (2.36, -.02), (2.30, -.10), (2.22, -.10)", "(1.7, .95), (1.95, .90), (2.13, .80), (2.25, .66), (2.33, .48), (2.36, .28), (2.36, .10), (2.335, -.06), (2.28, -.14), (2.22, -.14)")
watch = watch.replace("[(2.30, -.06), (2.34, -.12), (2.27, -.25), (2.17, -.30), (2.10, -.27), (2.085, -.18)]", "[(2.30, -.10), (2.315, -.15), (2.27, -.215), (2.20, -.255), (2.12, -.25), (2.085, -.18)]")
exec(watch[:watch.index("for ang, rr, ln, nm in")])
OLD = open(PO + '04. Chalk & Slate/set.py', encoding='utf8').read(); exec(OLD[OLD.index('def wood'):OLD.index('def chm')])
TD = sys.argv[4]
exec(T8[T8.index('def tube'):T8.index('LBR =')])
exec(T2[T2.index('def ring_'):T2.index('ZT = 9.3')])
def smooth(p, n=8):
    o = []; q = [p[0]] + list(p) + [p[-1]]
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; o.append(tuple(.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w_) * t * t + (3 * y - x - 3 * z + w_) * t ** 3) for x, y, z, w_ in zip(a, b, c, e)))
    return o + [tuple(p[-1])]
CREAM = bump(mat('CreamAlu', '#E2D6BC', .3, .8), 60, .04, .005, 3, rough=(.24, .36))
BEZ = mat('BlackBezel', '#09090A', .14, 0, Coat_Weight=1, Coat_Roughness=.04)
bpy.data.objects['Case'].data.materials[0] = CREAM; bpy.data.objects['CasePolish'].data.materials[0] = BEZ
exec(open('doorstep.py', encoding='utf8').read())
exec(open('strap7.py', encoding='utf8').read())
import os
for o in C.objects:
    if any(o.name.startswith(k) for k in os.environ.get('HIDE', '').split(',') if k): o.hide_render = True
exec(SRC[SRC.index(M + 'camera + render'):].replace('.aperture_fstop = .95', '.aperture_fstop = .5').replace('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.85))').replace('cam.lens = 52', 'cam.lens = 48.5').replace('exposure = .15', 'exposure = .0'))
