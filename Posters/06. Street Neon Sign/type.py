"""Grade +  (Mali) + tagline, drawn in Chrome."""
import sys, io, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
src, out = sys.argv[1:3]
im = Image.open(src).convert('RGB'); W, H = im.size
html = '''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@600;700&display=block"><style>body{margin:0;background:transparent}div{position:absolute;width:2400px;text-align:center;font-family:"Comfortaa";line-height:1.2;white-space:nowrap}</style>
<div style="top:190px;left:10px;font-weight:700;font-size:228px;letter-spacing:-2px;color:transparent;text-shadow:0 16px 10px rgba(5,0,8,.75)">Street Neon Sign</div><div style="top:176px;font-weight:700;font-size:228px;letter-spacing:-2px;color:#FFF0F8;-webkit-text-stroke:5px #FF4FAB;paint-order:stroke fill;text-shadow:0 0 8px #FF1580FF,0 0 26px #FF1580E0,0 0 66px #FF1580B0,0 0 132px #FF158080">Street Neon Sign</div><div style="top:498px;font-weight:700;font-size:92px;letter-spacing:2px;color:#FFF3DA;text-shadow:0 0 4px #FF8A0AFF,0 0 14px #FF8A0AE0,0 0 36px #FF8A0AB0,0 0 72px #FF8A0A80">Walk more. Glow more.</div>'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 2400, 'height': 3000})
    pg.set_content(html, wait_until='networkidle'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    print(pg.evaluate("[document.fonts.check('700 216px \"Comfortaa\"'),document.fonts.size]"))
    t = np.asarray(Image.open(io.BytesIO(pg.screenshot(omit_background=True)))).astype('f4') / 255; b.close()
t = Image.fromarray((t * 255).astype('uint8'), 'RGBA').resize((W, H), Image.LANCZOS)
a = np.asarray(im).astype(float) / 255
y, x = np.mgrid[0:H, 0:W]; q = np.hypot((x / W - .5) / .75, (y / H - .5) / .8)
a = a * (1 - (.32 * np.clip(q - .45, 0, 1) ** 1.4)[..., None]) + np.random.default_rng(1).normal(0, .006, (H, W, 1))
im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('uint8')); im.paste(t, (0, 0), t); im.save(out, dpi=(300, 300))
