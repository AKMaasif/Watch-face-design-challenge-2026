"""Grade + chalk title (Mali) + tagline, drawn in Chrome."""
import sys, io, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
src, out = sys.argv[1:3]
im = Image.open(src).convert('RGB'); W, H = im.size
html = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mali:wght@500;700&display=block"><style>body{margin:0;background:transparent}div{position:absolute;width:2400px;text-align:center;font-family:"Mali";line-height:1;white-space:nowrap}</style>
<div style="top:150px;font-weight:700;font-size:290px;color:#FBF8EE;letter-spacing:2px">Chalk <span style="color:#FF78B4">&amp;</span> Slate</div><div style="top:478px;font-weight:500;font-size:92px;color:#FFB3D4;letter-spacing:1px">Every step leaves its mark.</div>'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 2400, 'height': 3000})
    pg.set_content(html, wait_until='networkidle'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    print(pg.evaluate("[document.fonts.check('700 216px \"Mali\"'),document.fonts.size]"))
    t = np.asarray(Image.open(io.BytesIO(pg.screenshot(omit_background=True)))).astype('f4') / 255; b.close()
rng = np.random.default_rng(3)
def nz(w, h):
    a = np.asarray(Image.fromarray((rng.random((h, w)) * 255).astype('uint8')).resize((2400, 3000), Image.BICUBIC)).astype('f4'); return (a - a.mean()) / a.std()
g = 1 / (1 + np.exp(-(.55 * nz(1000, 1250) + .6 * nz(400, 500) + 1.9) * 3)); g = np.clip(.3 + .7 * g, 0, 1); g[455:] = np.clip(g[455:] + .5, 0, 1)
t[..., 3] *= g
t = Image.fromarray((t * 255).astype('uint8'), 'RGBA').resize((W, H), Image.LANCZOS)
a = np.asarray(im).astype(float) / 255
y, x = np.mgrid[0:H, 0:W]; q = np.hypot((x / W - .5) / .75, (y / H - .5) / .8)
a = a * (1 - (.32 * np.clip(q - .45, 0, 1) ** 1.4)[..., None]) + np.random.default_rng(1).normal(0, .006, (H, W, 1))
im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')); im.paste(t, (0, 0), t); im.save(out, dpi=(300, 300))
