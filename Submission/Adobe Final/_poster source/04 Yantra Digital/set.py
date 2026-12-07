"""Yantra Digital poster: sunlit sandstone court. Rectangular steel watch on a silicone strap."""
import sys, bpy, bmesh
PO = 'D:/Watch Face Design/Posters/'
SRC = open(PO + '01. Mehendi Lines/scene.py', encoding='utf8').read(); M = '# ---------------------------------------------------------------- '
T8 = open(PO + '08. Train Departure Board/set.py', encoding='utf8').read()
exec(SRC[:SRC.index(M + 'watch')]); TD = sys.argv[4]
exec(T8[T8.index('def tube'):T8.index('LBR =')])
def smooth(p, n=8):
    o = []; q = [p[0]] + list(p) + [p[-1]]
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        for k in range(n):
            t = k / n; o.append(tuple(.5 * (2 * y + (z - x) * t + (2 * x - 5 * y + 4 * z - w_) * t * t + (3 * y - x - 3 * z + w_) * t ** 3) for x, y, z, w_ in zip(a, b, c, e)))
    return o + [tuple(p[-1])]
W = bpy.data.objects.new('WATCH', None); C.objects.link(W)
for f in ('case.py', 'strap.py', 'court.py'): exec(open(f, encoding='utf8').read())
tail = SRC[SRC.index(M + 'camera + render'):]
for a, b in (('.aperture_fstop = .95', '.aperture_fstop = .6'), ('Vector((0, 0, 6.1))', 'Vector((0, 0, 5.95))'), ('cam.lens = 52', 'cam.lens = 48.5'), ('exposure = .15', 'exposure = -.15'), ('((-RS, RS), (RS, RS), (RS, -RS), (-RS, -RS))', '((-HX, HZ), (HX, HZ), (HX, -HZ), (-HX, -HZ))')):
    assert a in tail, a
    tail = tail.replace(a, b)
exec(tail)
