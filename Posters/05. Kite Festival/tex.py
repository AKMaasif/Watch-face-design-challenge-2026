"""Sunset sky and paper-kite textures."""
import numpy as np, sys
from PIL import Image, ImageDraw, ImageFilter
D = sys.argv[1]; rng = np.random.default_rng(5)
W, H = 3000, 2400
def noise(w, h):
    a = Image.fromarray((rng.random((h, w)) * 255).astype('uint8')).resize((W, H), Image.BICUBIC); a = np.asarray(a).astype('f4') / 255; return (a - a.mean()) / a.std()
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], 'f4') / 255
st = [(0, '#26348F'), (.28, '#4B57B8'), (.45, '#A46FB8'), (.58, '#F08C8C'), (.68, '#FFB26B'), (.76, '#FFDB8A'), (1, '#FFE7B0')]
y, x = np.mgrid[0:H, 0:W].astype('f4'); v = y / H
img = np.stack([np.interp(v, [s for s, _ in st], [hx(c)[k] for _, c in st]) for k in range(3)], -1)
c = sum(noise(n, int(n * 2.6)) * a for n, a in ((5, 1), (10, .75), (22, .5), (48, .34), (110, .2), (260, .1)))
c /= c.std(); cov = np.clip((c - .45) * .75, 0, 1) * np.clip((v - .12) * 5, 0, 1) * np.clip((.74 - v) * 7, 0, 1)
low = np.roll(c, 60, 0); lit = np.clip(.5 + (c - low) * -.55, 0, 1)[..., None]
img = img * (1 - cov[..., None] * .72) + (hx('#C774A8') * (1 - lit) + hx('#FFD3A0') * lit) * cov[..., None] * .72
g = np.exp(-(((x - 900) / 800) ** 2 + ((y - 1720) / 520) ** 2)); img += g[..., None] * np.array([.28, .2, .06])
Image.fromarray((np.clip(img, 0, 1) * 255).astype('uint8')).save(D + '/sky.png')
N = 1024; PAL = [('#E80078', '#FF7A00', '#FFC400'), ('#FFC000', '#E80078', '#FFFFFF'), ('#6A2CF5', '#FFC000', '#FFFFFF'), ('#00B465', '#FFFFFF', '#FF2E88'), ('#0A5CF0', '#FFC000', '#E80078')]
for i, (a, b, d) in enumerate(PAL):
    im = Image.new('RGB', (N, N), a); q = ImageDraw.Draw(im); M = N // 2
    if i == 0:
        q.polygon([(N, 0), (N, N), (0, N)], fill=b); s = 330
        q.polygon([(0, 0), (s, 0), (0, s)], fill=d); q.polygon([(N, N), (N - s, N), (N, N - s)], fill=d)
    elif i == 2: q.rectangle((M, 0, N, M), fill=b); q.rectangle((0, M, M, N), fill=b)
    elif i == 1: q.polygon([(0, 0), (N, 0), (M, M)], fill=b); q.polygon([(0, N), (N, N), (M, M)], fill=b)
    elif i == 3: q.rectangle((0, M, N, N), fill=b)
    else: q.rectangle((M, 0, N, N), fill=b)
    q.ellipse((M - 190, M - 190, M + 190, M + 190), fill=d if i else '#FFFFFF'); q.ellipse((M - 105, M - 105, M + 105, M + 105), fill=a if i else '#FFFFFF')
    f = Image.fromarray((np.clip(np.asarray(im).astype('f4') + rng.normal(0, 5, (N, N, 1)), 0, 255)).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)); f.save(f'{D}/kt{i}.png')
