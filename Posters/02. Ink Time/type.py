"""Grade + hand-lettered title (Kalam) + tagline, drawn in Chrome."""
import sys, io, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
src, out = sys.argv[1:3]
im = Image.open(src).convert('RGB'); W, H = im.size
html = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kalam:wght@400;700&display=block"><style>body{margin:0;background:transparent}div{position:absolute;width:2400px;text-align:center;font-family:Kalam;line-height:1;white-space:nowrap}</style>
<div style="top:118px;font-weight:700;font-size:310px;color:#FFF6E4;letter-spacing:-2px">Ink Time</div><div style="top:400px;font-weight:400;font-size:84px;color:#101A4C">Every step writes your day.</div>'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 2400, 'height': 3000})
    pg.set_content(html, wait_until='networkidle'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    print(pg.evaluate("[document.fonts.check('700 310px Kalam'),document.fonts.size]"))
    t = Image.open(io.BytesIO(pg.screenshot(omit_background=True))); b.close()
t = t.resize((W, H), Image.LANCZOS)
a = np.asarray(im).astype(float) / 255; y, x = np.mgrid[0:H, 0:W]
r = np.hypot((x / W - .5) / .75, (y / H - .5) / .8)
m = (.26 * np.clip(r - .5, 0, 1) ** 1.4 / .5 ** 1.4)[..., None]
a = a * (1 - m * np.array([.75, 1.05, 1.05])) + np.random.default_rng(1).normal(0, .006, (H, W, 1))
im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')); im.paste(t, (0, 0), t)
im.save(out, dpi=(300, 300))
