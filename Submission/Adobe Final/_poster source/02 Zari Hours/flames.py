# shades the rendered flame shapes: hot pale core, amber edge and tip, soft glow
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
im = Image.open(sys.argv[1]).convert('RGB'); a = np.asarray(im).astype(float) / 255; H, W = a.shape[:2]
# flat emission colour sampled from the front-left diya flame
cx, cy = int(.0995 * W), int(.931 * H); ref = np.median(a[cy - 4:cy + 4, cx - 4:cx + 4].reshape(-1, 3), 0); print(ref)
m = np.abs(a - ref).max(-1) < .06; m = nd.binary_opening(m, iterations=3); m[:int(.55 * H)] = 0; m[int(.965 * H):] = 0
L, n = nd.label(m); glow = np.zeros((H, W)); out = a.copy(); k = 0
for i, sl in enumerate(nd.find_objects(L)):
    q = L[sl] == i + 1; h, w = q.shape; s = q.sum()
    if s < 500 * (W / 2400) ** 2 or s > 12000 or h < 1.1 * w or s / (h * w) < .4: continue
    k += 1; print(sl, s); pad = 8; y0, x0 = max(sl[0].start - pad, 0), max(sl[1].start - pad, 0); y1, x1 = sl[0].stop + pad, sl[1].stop + pad
    f = nd.binary_dilation(L[y0:y1, x0:x1] == i + 1, iterations=3); d = nd.distance_transform_edt(f); d /= d.max(); al = nd.gaussian_filter(f.astype(float), 1.6)[..., None]
    v = np.clip((sl[0].stop - np.arange(y0, y1)) / h, 0, 1)[:, None]
    core = np.clip(d * 1.7, 0, 1) * np.clip(1.25 - v * .95, 0, 1) * np.clip(.35 + v * 3, 0, 1); core = nd.gaussian_filter(core, 2)[..., None]
    c = np.array([1, .50, .10]) * (1 - core) + np.array([1, .95, .72]) * core
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - al) + c * al; glow[y0:y1, x0:x1] += al[..., 0]
g = (nd.gaussian_filter(glow, W * .005) * .55 + nd.gaussian_filter(glow, W * .016) * .9)[..., None] * np.array([1, .52, .16]); out = 1 - (1 - out) * (1 - np.clip(g * .8, 0, .8))
print(k, 'flames'); Image.fromarray((np.clip(out, 0, 1) * 255 + .5).astype('uint8')).save(sys.argv[2])
