"""Bloom + grade + title (Chakra Petch) + tagline, drawn in Chrome."""
import sys, io, numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
src, raw, out = sys.argv[1:4]
im = Image.open(src).convert('RGB'); W, H = im.size
html = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;700&display=block"><style>body{margin:0;background:transparent}div{position:absolute;width:2400px;text-align:center;font-family:"Chakra Petch";line-height:1;white-space:nowrap}</style>
<div style="top:128px;font-weight:700;font-size:216px;color:#FFC61A;letter-spacing:-3px">Auto Rickshaw Meter</div><div style="top:382px;font-weight:500;font-size:80px;color:#FFF6E0;letter-spacing:1px">Every step runs up the meter.</div>'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 2400, 'height': 3000})
    pg.set_content(html, wait_until='networkidle'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    print(pg.evaluate("[document.fonts.check('700 216px \"Chakra Petch\"'),document.fonts.size]"))
    t = Image.open(io.BytesIO(pg.screenshot(omit_background=True))); b.close()
t = t.resize((W, H), Image.LANCZOS)
a = np.asarray(im).astype(float) / 255
r = np.asarray(Image.open(raw).convert('RGB')).astype(float) / 255
hi = np.clip((r.max(2, keepdims=True) - .8) / .2, 0, 1) ** 1.5 * r
hp = Image.fromarray((hi * 255).astype('uint8')); g = 0
for s, k in ((.006, .30), (.018, .28), (.05, .30)): g = g + k * np.asarray(hp.filter(ImageFilter.GaussianBlur(W * s))).astype(float) / 255
dial = np.abs(a - r).max(2) > .02
dm = np.asarray(Image.fromarray((dial * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(W * .004))).astype(float)[..., None] / 255
a = 1 - (1 - a) * (1 - g * (1 - .8 * dm))
y, x = np.mgrid[0:H, 0:W]
q = np.hypot((x / W - .5) / .75, (y / H - .5) / .8)
a = a * (1 - (.35 * np.clip(q - .45, 0, 1) ** 1.4)[..., None]) + np.random.default_rng(1).normal(0, .006, (H, W, 1))
im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')); im.paste(t, (0, 0), t)
im.save(out, dpi=(300, 300))
