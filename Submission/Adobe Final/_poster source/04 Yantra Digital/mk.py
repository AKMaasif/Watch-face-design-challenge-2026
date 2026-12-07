# textures: morning sky + two inlay masks
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, F = sys.argv[1:3]; rng = np.random.default_rng(7); W, H = 2400, 2000
v = np.linspace(1, 0, H)[:, None]; st = [(0, (.95, .86, .74)), (.2, (.90, .86, .80)), (.36, (.55, .72, .86)), (.6, (.22, .47, .76)), (1, (.10, .30, .62))]
a = np.stack([np.interp(v, [s[0] for s in st], [s[1][c] for s in st]) for c in range(3)], -1).repeat(W, 1)
n = sum(np.asarray(Image.fromarray(rng.random((2 + 3 * 2 ** o, 2 + 2 * 2 ** o)).astype('f4')).resize((W, H), Image.BICUBIC)) / 2 ** o for o in range(7)) / 2
c = np.clip(n * 2.4 - 1.25, 0, 1) * .6; a = a * (1 - c[..., None]) + np.array([1, .97, .92]) * c[..., None]
Image.fromarray((np.clip(a, 0, 1) * 255 + rng.random(a.shape) * .99).clip(0, 255).astype('uint8')).save(D + '/sky.png')
def ins(nm, PX, z0, z1, t, f, size, base, track, sw, K=420):
    w, h = int(2 * PX * K), int((z1 - z0) * K); im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im); ft = ImageFont.truetype(F + '/' + f, int(size * K))
    X = [ft.getlength(t[:i + 1]) - ft.getlength(t[i]) + i * track * K for i in range(len(t))]; L = X[-1] + ft.getlength(t[-1]); print(nm, L / K)
    for q, ch in zip(X, t): d.text((w / 2 - L / 2 + q, h - (base - z0) * K), ch, 255, ft, anchor='ls', stroke_width=sw, stroke_fill=255)
    im.save(f'{D}/{nm}.png'); np.save(f'{D}/{nm}.npy', np.asarray(im.filter(ImageFilter.GaussianBlur(4))).astype('f4') / 255)
ins('t1', 7, .70, 2.15, 'YANTRA DIGITAL', 'Cinzel-Bold.ttf', .94, 1.10, .05, 0)
ins('t2', 7, .0, .57, 'Time, written in stone and sun.', 'Jost-Medium.ttf', .35, .16, .03, 1)
