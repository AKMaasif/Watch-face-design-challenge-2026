# builds set.py / tex.py / run.sh of this poster from the Silk Weave ones, and tunes the watch to the two-tone reference
P = '../01 Silk Weave/'
s = open(P + 'set.py', encoding='utf8').read()
def r(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)
r("'#140410'", "'#120308'")
i = s.index('watch = watch.replace("(2.0'); j = s.index('exec(watch[:watch.index')
s = s[:i] + '''watch = watch.replace("COPBR = bump(mat('CopperBrushed', '#DDAE5A', .23, 1)", "COPBR = bump(mat('SteelBr', '#C9CDD3', .2, 1)")
watch = watch.replace("(2.30, -.06), (2.34, -.12), (2.27, -.25), (2.17, -.30), (2.10, -.27), (2.085, -.18)", "(2.30, -.05), (2.335, -.09), (2.335, -.13), (2.29, -.21), (2.20, -.27), (2.13, -.265), (2.085, -.18)")\n''' + s[j:]
r("exec(open('strap.py', encoding='utf8').read())", "exec(open('bracelet.py', encoding='utf8').read())")
i = s.index('# ------------------------------------------------ hanging silk'); j = s.index("exec(SRC[SRC.index(M + 'camera + render')")
s = s[:i] + "exec(open('temple.py', encoding='utf8').read())\n" + s[j:]
open('set.py', 'w', encoding='utf8').write(s)
t = open(P + 'tex.py', encoding='utf8').read()
open('tex.py', 'w', encoding='utf8').write(t[:t.index('# croc')].replace("(('wall', wall), ('cloth', cloth))", "(('cloth', cloth),)"))
q = open(P + 'run.sh').read().replace('01 Silk Weave', '02 Zari Hours').replace('/swp', '/zhp').replace('"$S/sw"', '"$S/sw"').replace('$S/sw/aiout', '$S/zh/aiout')
q = q.replace('"$J/comp.py"', 'comp.py')
q = q.replace('python tex.py', 'python carve.py "$S/zhp" "$S/zh/fonts"; python tex.py')
open('run.sh', 'w', newline='\n').write(q)
b = open('bracelet.py', encoding='utf8').read()
i = b.find('for sx in (-1, 1):\n    for sz in (-1, 1):\n        sweep'); j = b.index('path = path + [(4.65')
if i > 0:
    b = b[:i] + '''def lug(sx, sz):     # flows out of the case side and wraps the bracelet
    K = [(1.66, .34, 1.15, .80, .78), (1.60, .32, 1.6, .74, .72), (1.47, .36, 2.0, .60, .60), (1.36, .46, 2.35, .50, .46), (1.30, .68, 2.66, .44, .34), (1.28, .80, 2.76, .36, .22)]
    K = smooth(K, 8); V = []; F = []; m = 40
    for i, (x, y, z, w, th) in enumerate(K):
        a = K[max(i - 1, 0)]; b_ = K[min(i + 1, len(K) - 1)]; t = Vector((0, b_[1] - a[1], b_[2] - a[2])).normalized(); n = Vector((0, t.z, -t.y))
        for q in range(m):
            g = 2 * math.pi * q / m; cx = math.copysign(abs(math.cos(g)) ** .5, math.cos(g)) * w / 2; cy = math.copysign(abs(math.sin(g)) ** .5, math.sin(g)) * th / 2
            p = Vector((x + cx, y, z)) + n * cy; V.append((sx * p.x, p.y, sz * p.z))
    for i in range(len(K) - 1):
        for q in range(m): p = (q + 1) % m; F.append((i * m + q, i * m + p, (i + 1) * m + p, (i + 1) * m + q))
    F.append(tuple(range(m))); F.append(tuple((len(K) - 1) * m + q for q in range(m)))
    o = mesh('Lug', V, F, STEEL, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
for sx in (-1, 1):
    for sz in (-1, 1): lug(sx, sz)
path = bez((.55, 2.12), (.52, 3.2), (1.0, 4.12), (2.2, 4.12), 80)[:-1] + bez((2.2, 4.12), (4.1, 4.1), (4.65, 1.8), (4.65, 0), 80)[:-1]
''' + b[j:]
for x, y in (("hw = lambda s: 1.12 - .26", "hw = lambda s: 1.06 - .22"), ("link(-1.11, 1.11, a, b", "link(-1.06, 1.06, a, b"), ("c = w * .33; g = w * .24", "c = w * .36; g = w * .19"),
             ("math.radians(-24)); W.location = (-.2, -.9, 5.68); W.scale = (1.14,) * 3", "math.radians(-20)); W.location = (.05, -.9, 5.72); W.scale = (1.0,) * 3")):
    b = b.replace(x, y)
open('bracelet.py', 'w', encoding='utf8').write(b)
