"""Derive bracelet.py / set.py / run.sh from the design 2 sources."""
s = open('../02 Zari Hours/bracelet.py', encoding='utf8').read()
i = s.index('def lug('); j = s.index('path = bez(')
body = '''def hullR(th):                       # case outline: circle blended into broad shoulders
    n = 720; best = 1e9; HWX, HZZ = 1.46, 2.76
    for i in range(n):
        a = 2 * math.pi * i / n; c = math.cos(th - a)
        if c > .05: best = min(best, max(2.36, abs(math.cos(a)) * HWX + abs(math.sin(a)) * HZZ + .06) / c)
    return best
N = 576; R_ = [hullR(2 * math.pi * i / N) for i in range(N)]; R_ = [2.36 if abs(r * math.cos(2 * math.pi * i / N)) < 1.27 and abs(r * math.sin(2 * math.pi * i / N)) > 1.9 else r for i, r in enumerate(R_)]; V = []; F = []
for i in range(N):
    a = 2 * math.pi * i / N; r = R_[i]; d = max(0, r - 2.36); yf = .06 + d * .62 + .10 * d * d; yb = .92 + .08 * min(1, d * 2)
    for q, y in ((2.20, .12), (2.33, .06), (2.36 + (r - 2.40) * .5, .06 + d * .24), (r - .04, yf), (r, yf + .05), (r, yb - .06), (r - .06, yb), (0, yb)): V.append((q * math.cos(a), y, q * math.sin(a)))
for i in range(N):
    j = (i + 1) % N
    for q in range(7): F.append((i * 8 + q, i * 8 + q + 1, j * 8 + q + 1, j * 8 + q))
o = mesh('Body', V, F, STEEL, W); b = o.modifiers.new('b', 'BEVEL'); b.width = .025; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(38); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
'''
s = s[:i] + body + s[j:]
s = s.replace("GOLDP, 0, 'Crown'", "STPOL, 0, 'Crown'").replace("GOLDP, a, 'Collar'", "STPOL, a, 'Collar'").replace('(.55, 2.12), (.52, 3.2)', '(.36, 2.22), (.58, 3.0)')
k = s.index('hw = lambda')
s = s[:k] + '''hw = lambda s: 1.22 - .20 * (1 - abs(2 * s / LN - 1))
def bead(x0, x1, s0, s1, m, th=.31): # rounded rice bead
    nx, ns = 14, 10; V = []; F = []
    for j in range(ns + 1):
        u = j / ns * 2 - 1; e = math.sqrt(max(0, 1 - max(0, (abs(u) - .72) / .28) ** 2 * .75)); p, t, n = fr(s0 + (s1 - s0) * j / ns)
        for i in range(nx + 1):
            a = math.pi * i / nx; x = (x0 + x1) / 2 - (x1 - x0) / 2 * math.cos(a) * (.82 + .18 * e); h = -.02 + (th / 2 + .03) * max(0, math.sin(a)) ** .8 * e
            v = p + n * h; V.append((x, v.y, v.z))
    for j in range(ns):
        for i in range(nx): q = j * (nx + 1) + i; F.append((q, q + 1, q + nx + 2, q + nx + 1))
    for j in (0, ns): F.append(tuple(j * (nx + 1) + i for i in range(nx + 1)))
    o = mesh('Bead', V, F, m, W); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
    b = o.modifiers.new('b', 'BEVEL'); b.width = .025; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(50); o.modifiers.new('wn', 'WEIGHTED_NORMAL')
N_ = round((LN - .04) / .44); PT_ = (LN - .04) / N_; s = .02; G_ = .026
for k in range(N_):
    w = hw(s + PT_ / 2); o_ = w * .27; c5 = (w - o_) * 2 / 5
    for sg in (-1, 1):
        a, b = sorted((sg * (w - o_ + .012), sg * w)); link(a, b, s, s + PT_ - G_, .27, STEEL, .02, .035)
    for q in range(5):
        x = -(w - o_) + c5 * q; off = PT_ / 2 if q % 2 else 0
        if off:
            if k == 0: bead(x + .01, x + c5 - .01, s, s + PT_ / 2 - .02, STPOL)
            if k == N_ - 1: bead(x + .01, x + c5 - .01, s + PT_ / 2, s + PT_ - .02, STPOL); continue
        bead(x + .010, x + c5 - .010, s + off, s + off + PT_ - .02, STPOL)
    s += PT_
q0 = .0
while q0 < LN - .1: link(-hw(q0) + .06, hw(q0) - .06, q0, min(q0 + .25, LN), .15, PIN, 0, .005); q0 += .25
W.rotation_euler = (math.radians(-7), 0, math.radians(-17)); W.location = (.0, -1.0, 5.55); W.scale = (1.0,) * 3
'''
s = s.replace("'#C4C8CE', .24, 2", "'#DADDE0', .30, 2").replace("'#D8DBE0', .07, 1", "'#E6E8EA', .13, 1")
open('bracelet.py', 'w', encoding='utf8', newline='\n').write('# Steel chronograph case with broad shoulders, coin-edge crown, two round pushers, beads-of-rice steel bracelet.\n' + s[s.index('\n') + 1:])
t = open('../02 Zari Hours/set.py', encoding='utf8').read()
t = t.replace('Zari Hours poster: a lamplit temple corridor. Two-tone bracelet watch on a stone pedestal.', "Guilloche Live poster: watchmaker's atelier with a rose engine and a rainy window.").replace("'temple.py'", "'atelier.py'").replace("'#EDC06A', .07, 1", "'#D8DBE0', .06, 1").replace("'#DDAE5A', .23, 1\"", "'#C9CDD3', .23, 1\"").replace("'#120308'", "'#02100B'").replace("exposure = .2'", "exposure = -.12'")
t = t.replace('"COPBR = bump(mat(\'CopperBrushed\', \'#DDAE5A\'', '"COPBR = bump(mat(\'CopperBrushed\', \'#C9CDD3\'')
open('set.py', 'w', encoding='utf8', newline='\n').write(t)
r = open('../02 Zari Hours/run.sh').read().replace('02 Zari Hours', '05 Guilloche Live').replace('zhp', 'glp').replace('/zh/', '/gl/').replace('python carve.py "$S/glp" "$S/gl/fonts"; python tex.py "$S/glp" "$S/sw"', 'python mk.py "$S/glp" "$S/sw/fonts"').replace('&& python flames.py "$S/glp/c.png" "$S/glp/f.png" ', '').replace('/f.png', '/c.png')
open('run.sh', 'w', newline='\n').write(r)
