# height map + gilding mask for the inscription (10 x 4.75 units)
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, F = sys.argv[1:3]; K = 420; W, H = 10 * K, int(4.75 * K); im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im)
def line(t, f, size, z, track):
    ft = ImageFont.truetype(F + '/' + f, int(size * K)); X = [ft.getlength(t[:i + 1]) - ft.getlength(t[i]) + i * track * K for i in range(len(t))]
    w = X[-1] + ft.getlength(t[-1]); y = H - (z - 9.75) * K
    for x, c in zip(X, t): d.text((W / 2 + .1 * K - w / 2 + x, y), c, 255, ft, anchor='ls', stroke_width=5 if size > 1 else 2, stroke_fill=255)
line('Zari Hours', 'CormorantGaramond-Bold.ttf', 2.1, 11.36, .05); line('Time, held in gold.', 'Jost-Medium.ttf', .54, 10.5, .035)
im.save(D + '/carve.png'); np.save(D + '/carve.npy', np.asarray(im.filter(ImageFilter.GaussianBlur(5))).astype('f4') / 255)
