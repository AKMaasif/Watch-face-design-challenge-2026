"""Backdrop textures + split-flap title board (drawn in Chrome)."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from playwright.sync_api import sync_playwright
O = sys.argv[1]
def hx(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
H = 1200; W = 1600; st = [(0, '#0B1036'), (.45, '#1D1F63'), (.62, '#4A2F83'), (.70, '#A9477F'), (.75, '#F07A4E'), (.775, '#FFC06A'), (1, '#FFC06A')]
a = np.zeros((H, W, 3)); v = np.linspace(0, 1, H)
for c in range(3): a[..., c] = np.interp(v, [s[0] for s in st], [hx(s[1])[c] for s in st])[:, None]
rng = np.random.default_rng(5); n = np.zeros((H, W))
for s, k in ((4, 1), (9, .6), (20, .3)): n += k * np.asarray(Image.fromarray((rng.random((s * 4, s)) * 255).astype('uint8')).resize((W, H), Image.BICUBIC)).astype(float) / 255
n = np.clip((n - 1.0) * 2.2, 0, 1)[..., None] * np.interp(v, [.3, .55, .74, .78], [0, .5, .6, 0])[:, None, None]
a = a * (1 - n) + hx('#FF8E6A') * n; Image.fromarray(a.astype('uint8')).save(O + '/sky.png')
f = Image.new('RGB', (640, 780), '#1F48A8'); d = ImageDraw.Draw(f)
d.rectangle((0, 0, 640, 70), fill='#B9C3D6'); d.rectangle((0, 470, 640, 560), fill='#F3E6C4'); d.rectangle((0, 700, 640, 780), fill='#0A0E1C'); d.rectangle((0, 560, 640, 580), fill='#D8382E')
d.rounded_rectangle((40, 130, 300, 400), 30, fill='#FFE2A0'); d.rounded_rectangle((340, 130, 600, 400), 30, fill='#FFE2A0'); d.rounded_rectangle((190, 78, 450, 118), 10, fill='#FFB21C')
f.filter(ImageFilter.GaussianBlur(3)).save(O + '/front.png')
f = Image.new('RGB', (2048, 780), '#1F48A8'); d = ImageDraw.Draw(f); d.rectangle((0, 0, 2048, 60), fill='#8D98B0'); d.rectangle((0, 470, 2048, 560), fill='#F3E6C4'); d.rectangle((0, 700, 2048, 780), fill='#0A0E1C')
for x in range(60, 2000, 250): d.rounded_rectangle((x, 180, x + 170, 400), 18, fill='#FFDC94')
f.save(O + '/side.png')
def row(s): return ''.join('<i class="e"></i>' if c == ' ' else f'<b><s>{c}</s></b>' for c in s)
html = f"""<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@600&family=Rajdhani:wght@700&display=block"><style>
body{{margin:0;width:3180px;height:792px;background:linear-gradient(#0E2257,#091842);font-family:Oswald;font-weight:600;overflow:hidden}}
.r{{position:absolute;left:42px;display:flex;gap:10px}}b,.e{{display:block;width:197px;height:338px;position:relative}}
b{{border-radius:20px;background:linear-gradient(#2E3340,#1B1F28 49%,#15181F 49.6%,#15181F 50.2%,#242934 50.8%,#0F1218);box-shadow:0 6px 0 #05070d,0 0 0 5px #03050d}}
s{{text-decoration:none;position:absolute;inset:0;text-align:center;line-height:328px;font-size:272px;background:linear-gradient(#FFD35A 22%,#FFB81C 52%,#FF9F0A 80%);-webkit-background-clip:text;color:transparent}}
b:after{{content:'';position:absolute;left:0;right:0;top:165px;height:8px;background:#03050a}}b:before{{content:'';position:absolute;z-index:2;left:-7px;top:148px;width:12px;height:42px;background:#9AA5BA;border-radius:4px;box-shadow:199px 0 #9AA5BA}}
.t{{position:absolute;left:1260px;top:418px;width:1870px;height:338px;display:flex;align-items:center;justify-content:center;gap:36px;font:700 138px Rajdhani;color:#FFF1D0;white-space:nowrap}}u{{width:56px;height:56px;border-radius:50%;background:#37E08B;box-shadow:0 0 40px #37E08B}}</style>
<div class="r" style="top:30px">{row('TRAIN DEPARTURE').replace('class="e"','class="e" style="width:108px"')}</div><div class="r" style="top:418px">{row('BOARD')}</div><div class="t"><u></u>Every step, one stop closer.</div>"""
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 3180, 'height': 792}); pg.set_content(html, wait_until='networkidle'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500); pg.screenshot(path=O + '/board.png'); b.close()
