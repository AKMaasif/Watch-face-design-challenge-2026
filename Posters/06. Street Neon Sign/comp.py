"""Place the untouched watch-face artwork on the rendered screen, keeping the glass reflections."""
import sys, json, numpy as np
from PIL import Image
src, face, out = sys.argv[1:4]
im = Image.open(src + '.png').convert('RGB'); W, H = im.size
q = [(x * W, y * H) for x, y in json.load(open(src + '.json'))]
f = Image.open(face).convert('RGBA'); n = f.size[0]
A = []; B = []
for (X, Y), (x, y) in zip(q, ((0, 0), (n, 0), (n, n), (0, n))):
    A += [[X, Y, 1, 0, 0, 0, -x * X, -x * Y], [0, 0, 0, X, Y, 1, -y * X, -y * Y]]; B += [x, y]
c = np.linalg.solve(np.array(A), np.array(B))
ss = 2; c[[0, 1, 3, 4, 6, 7]] /= ss
wf = f.transform((W * ss, H * ss), Image.PERSPECTIVE, tuple(c), Image.BICUBIC).resize((W, H), Image.LANCZOS)
wf = np.asarray(wf).astype(float) / 255; a = wf[..., 3:4]
base = np.asarray(im).astype(float) / 255
l = base @ np.array([.3, .59, .11]); base = np.clip(l[..., None] + (base - l[..., None]) * 1.28, 0, 1)
from PIL import ImageFilter
hot = np.clip((base.max(-1, keepdims=True) - .66) / .3, 0, 1) * base * (base.max(-1, keepdims=True) - base.min(-1, keepdims=True) > .12)
hi = Image.fromarray((hot * 255).astype('uint8'))
for r_, k_ in ((.004, .35), (.014, .4), (.04, .45)):
    base = 1 - (1 - base) * (1 - k_ * np.asarray(hi.filter(ImageFilter.GaussianBlur(W * r_))).astype(float) / 255)
refl = 1 - (1 - wf[..., :3]) * (1 - base * .1)
o = base * (1 - a) + refl * a
Image.fromarray((np.clip(o, 0, 1) * 255 + .5).astype('uint8')).save(out)
