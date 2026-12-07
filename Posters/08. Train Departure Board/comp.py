"""Place the untouched watch-face artwork on the rendered screen, keeping the glass reflections."""
import sys, json, numpy as np
from PIL import Image
src, face, out = sys.argv[1:4]
im = Image.open(src + '.png').convert('RGB'); W, H = im.size
q = [(x * W, y * H) for x, y in json.load(open(src + '.json'))]
def warp(q, f, ss=2):
    n, k = f.size; A = []; B = []
    for (X, Y), (x, y) in zip(q, ((0, 0), (n, 0), (n, k), (0, k))):
        A += [[X, Y, 1, 0, 0, 0, -x * X, -x * Y], [0, 0, 0, X, Y, 1, -y * X, -y * Y]]; B += [x, y]
    c = np.linalg.solve(np.array(A), np.array(B)); c[[0, 1, 3, 4, 6, 7]] /= ss
    return np.asarray(f.transform((W * ss, H * ss), Image.PERSPECTIVE, tuple(c), Image.BICUBIC).resize((W, H), Image.LANCZOS)).astype(float) / 255
wf = warp(q, Image.open(face).convert('RGBA')); a = wf[..., 3:4]
bd = warp([(x * W, y * H) for x, y in json.load(open(src + '_b.json'))], Image.open(src[:-1] + 'board.png').convert('RGBA')); ba = bd[..., 3:4]
base = np.asarray(im).astype(float) / 255
l = base @ np.array([.3, .59, .11]); base = np.clip(l[..., None] + (base - l[..., None]) * 1.1, 0, 1)
shade = np.linspace(1.0, .9, H * 0 + W)[None, :, None]; base = base * (1 - ba) + bd[..., :3] * shade * ba
refl = 1 - (1 - wf[..., :3]) * (1 - base * .16)
o = base * (1 - a) + refl * a
Image.fromarray((np.clip(o, 0, 1) * 255 + .5).astype('uint8')).save(out)
