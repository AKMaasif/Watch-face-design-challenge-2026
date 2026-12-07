"""2x2 twill height tile for the sailcloth strap."""
import numpy as np, sys
from PIL import Image
n = 8; p = 64; N = n * p; y, x = np.mgrid[0:N, 0:N]; i, j = x // p, y // p; u, v = (x % p) / p - .5, (y % p) / p - .5
warp = ((i + j) % 4) < 2
h = np.where(warp, np.cos(u * np.pi) * (.75 + .25 * np.cos(v * np.pi)), np.cos(v * np.pi) * (.75 + .25 * np.cos(u * np.pi)) * .8)
h += np.where(warp, .05 * np.sin(x * .9), .05 * np.sin(y * .9))
Image.fromarray((np.clip(h, 0, 1) * 255).astype('uint8')).save(sys.argv[1] + '/twill.png')
