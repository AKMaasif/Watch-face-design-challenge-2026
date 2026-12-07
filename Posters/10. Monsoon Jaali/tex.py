"""Storm view, inlay lettering and the strap's jaali tooling map."""
import sys, numpy as np, math, random
from PIL import Image, ImageDraw, ImageFilter
from playwright.sync_api import sync_playwright
O = sys.argv[1]; random.seed(4); rng = np.random.default_rng(4)
# ---- monsoon view: 48 x 42 units, 50 px per unit
W, H = 2400, 2100
def fbm(w, h, base, octs=6, sx=1):
    a = np.zeros((h, w)); amp = 1
    for o in range(octs):
        n = base * 2 ** o
        g = Image.fromarray((rng.random((max(2, int(n * h / w * sx)), n)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)
        a += amp * np.asarray(g).astype(float) / 255; amp *= .55
    return (a - a.min()) / (a.max() - a.min())
y = np.linspace(0, 1, H)[:, None]; hz = .44
stops = [(0, (20, 42, 54)), (.2, (34, 68, 80)), (.34, (74, 122, 128)), (.43, (158, 200, 190)), (.5, (110, 158, 140)), (1, (24, 62, 44))]
sky = np.stack([np.interp(y[:, 0], [s[0] for s in stops], [s[1][c] for s in stops]) for c in range(3)], -1)[:, None, :].repeat(W, 1)
cl = fbm(W, H, 5, 6, 2.2); cl = np.clip((cl - .42) * 2.6, 0, 1)[..., None] * np.clip((hz - .02 - y) / .25, 0, 1)[..., None]
sky = sky * (1 - .62 * cl) + np.array([16, 32, 42]) * .62 * cl
lit = np.clip((fbm(W, H, 6, 5, 2.2) - .6) * 3, 0, 1)[..., None] * np.clip((hz - y) / .3, 0, 1)[..., None]; sky += lit * np.array([46, 62, 62])
im = Image.fromarray(np.clip(sky, 0, 255).astype('uint8'))
def ridge(yb, amp, n, col, blur):
    global im
    r = np.interp(np.arange(W), np.linspace(0, W, n), rng.random(n)); r = np.convolve(np.pad(r, 60, 'edge'), np.ones(121) / 121, 'valid')[:W]
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([(0, H)] + [(x, yb - amp * r[x]) for x in range(W)] + [(W, H)], fill=255)
    im.paste(Image.new('RGB', (W, H), col), (0, 0), m.filter(ImageFilter.GaussianBlur(blur)))
ridge(980, 230, 9, (104, 152, 150), 5); ridge(1030, 200, 11, (66, 118, 116), 4); ridge(1080, 150, 13, (38, 92, 84), 3)
def mist(yc, h, a):
    global im
    m = Image.fromarray((np.clip(np.exp(-((np.arange(H)[:, None] - yc) / h) ** 2) * a * (.4 + .6 * fbm(W, H, 4, 4, 3)), 0, 1) * 255).astype('uint8')); im.paste(Image.new('RGB', (W, H), (176, 212, 200)), (0, 0), m)
mist(1060, 50, .7)
def palm(d, x, yb, h, c):
    top = (x + h * .12, yb - h); w = h * .022
    d.line([(x + (top[0] - x) * t ** 1.6, yb - h * t) for t in np.linspace(0, 1, 30)], fill=c, width=max(4, int(w * 2)))
    for k in range(13):
        a = math.pi * (1.08 * k / 12 - .04); L = h * random.uniform(.36, .46); pts = []
        for t in np.linspace(0, 1, 22): pts.append((top[0] + L * t * math.cos(a), top[1] - L * t * math.sin(a) * .7 + L * .62 * t * t))
        d.line(pts, fill=c, width=max(2, int(w * .5)))
        for i in range(2, 22):
            q = L * .2 * (1 - i / 26); d.line([pts[i], (pts[i][0] - q * .25 + q * .5 * math.cos(a), pts[i][1] + q)], fill=c, width=max(2, int(w * .42)))
def trees(yb, r0, r1, n, c, blur, palms=()):
    global im
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); d.rectangle([0, yb, W, H], fill=255)
    for _ in range(n):
        x = random.uniform(-50, W + 50); r = random.uniform(r0, r1); yy = yb + random.uniform(-r * .3, r * .5)
        for _ in range(14): q = r * random.uniform(.22, .5); a = random.uniform(0, 6.28); u = r * random.uniform(.2, .8); d.ellipse([x + u * math.cos(a) - q, yy + u * math.sin(a) * .7 - q, x + u * math.cos(a) + q, yy + u * math.sin(a) * .7 + q], fill=255)
    for x, h in palms: palm(d, x, yb + 20, h, 255)
    t = fbm(W, H, 60, 3)[..., None]; col = np.array(c) * (.65 + .75 * t); im.paste(Image.fromarray(np.clip(col, 0, 255).astype('uint8')), (0, 0), m.filter(ImageFilter.GaussianBlur(blur)))
trees(1140, 40, 80, 46, (34, 84, 72), 2); mist(1180, 40, .4)
trees(1235, 60, 110, 30, (24, 78, 58), 1.5, ((500, 520), (650, 400), (1830, 560), (1960, 430), (350, 380))); mist(1330, 60, .3)
trees(1420, 80, 150, 30, (34, 92, 58), 1.5); trees(1640, 90, 160, 30, (44, 104, 62), 1.5)
im.save(O + '/view.png')
js = r'''
const A=100,hx=200,hy=A*Math.sqrt(3);let t='';
for(let j=-1;j<4;j++)for(let i=-1;i<3;i++){const x=i*hx+(((j%2)+2)%2?A:0),y=j*hy;for(let k=0;k<6;k++){t+=`<g transform="translate(${x} ${y}) rotate(${30+60*k})"><path d="M0 -20C27 -36 27 -66 0 -86C-27 -66 -27 -36 0 -20Z" fill="#fff"/></g>`}t+=`<circle cx="${x}" cy="${y}" r="9" fill="#fff"/>`;for(const v of[1,-1]){const X=x+A,Y=y+v*57.7,q=34;const P=[0,1,2].map(m=>{const a=m*2.0944+(v>0?0:Math.PI);return(X+q*Math.sin(a))+' '+(Y+q*Math.cos(a))});t+=`<path d="M${P.join('L')}Z" fill="#fff"/>`}}
window.svgs={tool:`<svg xmlns="http://www.w3.org/2000/svg" width="800" height="${800*1.7320508}" viewBox="0 0 200 346.41"><rect width="200" height="347" fill="#000"/>${t}</svg>`,
title:`<svg xmlns="http://www.w3.org/2000/svg" width="3000" height="900"><text x="1500" y="400" text-anchor="middle" font-family="Unbounded" font-weight="600" font-size="306" textLength="2900" lengthAdjust="spacingAndGlyphs" fill="#fff">Monsoon Jaali</text><text x="1500" y="690" text-anchor="middle" font-family="Sora" font-weight="600" font-size="118" letter-spacing="6" fill="#fff">Rain, framed in stone.</text></svg>`};
'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 3000, 'height': 1500})
    pg.set_content('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600&family=Sora:wght@600&display=block"><style>body{margin:0}svg{display:block}</style><body></body>', wait_until='networkidle'); pg.add_script_tag(content=js)
    pg.evaluate("Promise.all([document.fonts.load('600 40px Unbounded'),document.fonts.load('600 40px Sora')])")
    for k in ('tool', 'title'):
        pg.evaluate(f"document.body.innerHTML=svgs.{k}"); pg.locator('svg').screenshot(path=f'{O}/{k}.png', omit_background=True)
    b.close()
Image.open(O + '/tool.png').convert('L').filter(ImageFilter.GaussianBlur(5)).save(O + '/tool.png')
