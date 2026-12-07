"""Handmade Athangudi-style tile: 2x2 repeat of an eight-petal star."""
import sys, math, random
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
N = 1024; im = Image.new('RGB', (N, N), '#E6D3A8'); d = ImageDraw.Draw(im); c = N / 2
def petal(a, r0, r1, w, col):
    p = []
    for sg, rg in ((1, range(33)), (-1, range(32, -1, -1))):
        for i in rg:
            u = i / 32; r = r0 + (r1 - r0) * u; x = r; y = sg * w * math.sin(math.pi * u) ** .8
            p.append((c + x * math.cos(a) - y * math.sin(a), c + x * math.sin(a) + y * math.cos(a)))
    d.polygon(p, fill=col)
for X, Y in ((0, 0), (N, 0), (0, N), (N, N)):
    for r, col in ((400, '#8E2F22'), (350, '#E6D3A8'), (310, '#C98A2B'), (190, '#1F5A50')): d.ellipse((X - r, Y - r, X + r, Y + r), fill=col)
for k in range(4): petal(k * math.pi / 2 + math.pi / 4, 40, 400, 92, '#1F5A50')
for k in range(4): petal(k * math.pi / 2, 40, 430, 92, '#8E2F22')
d.ellipse((c - 80, c - 80, c + 80, c + 80), fill='#C98A2B'); d.ellipse((c - 34, c - 34, c + 34, c + 34), fill='#E6D3A8')
d.rectangle((0, 0, N - 1, N - 1), outline='#5B4632', width=8)
a = np.asarray(im.filter(ImageFilter.GaussianBlur(1.2))).astype(float); rng = np.random.default_rng(3)
n = np.asarray(Image.fromarray((rng.random((32, 32)) * 255).astype('uint8')).resize((N, N), Image.BICUBIC)).astype(float) / 255
a = a * (.82 + .22 * n[..., None]); Image.fromarray(np.clip(a, 0, 255).astype('uint8')).save(sys.argv[1] + '/tile.png')
