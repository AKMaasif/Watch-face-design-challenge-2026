"""Final grade (title lives on the rendered split-flap cloth)."""
import sys, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1:3]
im = Image.open(src).convert('RGB'); W, H = im.size
a = np.asarray(im).astype(float) / 255
g = np.asarray(im.filter(ImageFilter.GaussianBlur(W * .012))).astype(float) / 255; a = 1 - (1 - a) * (1 - np.clip(g - .55, 0, 1) * .35)
y, x = np.mgrid[0:H, 0:W]; q = np.hypot((x / W - .5) / .75, (y / H - .5) / .8)
a = a * (1 - (.32 * np.clip(q - .45, 0, 1) ** 1.4)[..., None]) + np.random.default_rng(1).normal(0, .006, (H, W, 1))
Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')).save(out, dpi=(300, 300))
