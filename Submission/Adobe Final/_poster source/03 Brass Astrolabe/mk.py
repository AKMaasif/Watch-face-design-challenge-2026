# textures (sky, inscription) + set.py derived from the Zari Hours one
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, F = sys.argv[1:3]
rng = np.random.default_rng(7); W, H = 3600, 3000
v = np.linspace(1, 0, H)[:, None]                      # 1 = zenith
stops = [(0, (.95, .50, .22)), (.17, (.88, .46, .28)), (.27, (.52, .27, .31)), (.40, (.24, .17, .38)), (.60, (.075, .085, .27)), (1, (.018, .026, .11))]
a = np.stack([np.interp(v, [s[0] for s in stops], [s[1][c] for s in stops]) for c in range(3)], -1).repeat(W, 1)
def noise(sc):
    n = np.zeros((H, W))
    for o in range(5): k = sc * 2 ** o; n += np.asarray(Image.fromarray(rng.random((int(k * H / W) + 2, k)).astype('f4')).resize((W, H), Image.BICUBIC)) / 2 ** o
    return n / 1.94
y, x = np.mgrid[0:H, 0:W]; up = np.clip((v - .30) / .3, 0, 1)
band = np.exp(-(((x / W - .5) * .85 + (y / H - .30)) / .085) ** 2) * np.clip(noise(6) * 1.7 - .45, 0, 1)
a += (band * up)[..., None] * np.array([.11, .12, .24])
st = np.zeros((H, W)); n = 5200; sx = rng.integers(8, W - 8, n); sy = (rng.random(n) ** 1.15 * H * .74).astype(int); br = rng.random(n) ** 5
for X, Y, b in zip(sx, sy, br): st[Y, X] += .5 + 6 * b
g = np.asarray(Image.fromarray(st.astype('f4')).filter(ImageFilter.GaussianBlur(1.3))) * 9 if False else None
import scipy.ndimage as nd
s1 = nd.gaussian_filter(st, .8) * 4; s2 = nd.gaussian_filter(np.where(st > 4, st, 0), 2.2) * 5
a += ((s1 + s2) * up)[..., None] * np.array([1, .95, .85])
cl = np.clip(noise(3) * 1.6 - .75, 0, 1) * np.exp(-((v - .27) / .09) ** 2); a += cl[..., None] * np.array([.35, .14, .10])
Image.fromarray((np.clip(a, 0, 1) * 255 + rng.random(a.shape) * .99).clip(0, 255).astype('uint8')).save(D + '/sky.png')
# inscription: 9.5 x 1.60 units
K = 420; PX, Z0, Z1 = 4.75, .34, 1.94; W, H = int(2 * PX * K), int((Z1 - Z0) * K); im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
def line(t, f, size, base, track, sw):
    ft = ImageFont.truetype(F + '/' + f, int(size * K)); X = [ft.getlength(t[:i + 1]) - ft.getlength(t[i]) + i * track * K for i in range(len(t))]; w = X[-1] + ft.getlength(t[-1])
    for q, c in zip(X, t): d.text((W / 2 - w / 2 + q, H - (base - Z0) * K), c, 255, ft, anchor='ls', stroke_width=sw, stroke_fill=255)
    return w / K
print(line('BRASS ASTROLABE', 'Cinzel-SemiBold.ttf', .87, 1.03, .035, 2)); print(line('The sky, kept in brass.', 'Jost-Medium.ttf', .34, .58, .03, 1))
im.save(D + '/carve.png'); np.save(D + '/carve.npy', np.asarray(im.filter(ImageFilter.GaussianBlur(4))).astype('f4') / 255)
s = open('../02 Zari Hours/set.py', encoding='utf8').read()
s = s.replace('Zari Hours poster: a lamplit temple corridor. Two-tone bracelet watch on a stone pedestal.', 'Brass Astrolabe poster: stone observatory at dusk. Leather strap watch on an inscribed plinth.').replace("open('bracelet.py'", "open('strap.py'").replace("'temple.py'", "'observatory.py'").replace("'#120308'", "'#05060F'")
open('set.py', 'w', encoding='utf8').write(s)
