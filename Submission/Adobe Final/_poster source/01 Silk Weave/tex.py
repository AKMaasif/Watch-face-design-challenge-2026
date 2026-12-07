"""Woven textures for the Silk Weave set. argv: out dir, folder holding gen.py"""
import sys, math, numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright
O, G = sys.argv[1:3]; sys.path.insert(0, G)
import gen
U = 180
def T(u, kind):
    g = '#E3B04E' if kind == 'c' else '#fff'; gl = '#F8DC93' if kind == 'c' else '#fff'; gd = '#B9822C' if kind == 'c' else '#ccc'
    return g, gl, gd
def buta(x, y, s, c):
    p = ''.join(f'<path d="M0 -1C2.6 -3.4 2.4 -6 0 -8C-2.4 -6 -2.6 -3.4 0 -1Z" transform="rotate({a})"/>' for a in (0, 90, 180, 270))
    return f'<g transform="translate({x} {y}) scale({s})" fill="{c}">{p}' + ''.join(f'<circle cx="{4.6*math.cos(math.radians(a)):.2f}" cy="{4.6*math.sin(math.radians(a)):.2f}" r=".8"/>' for a in (45, 135, 225, 315)) + '<circle r="1.2"/></g>'
def temple(x, y, w, h, c, cd, up=1):
    q = lambda s: f'M{x} {y}H{x+s*w/2}V{y+up*h*.22}H{x+s*w*.4}V{y+up*h*.42}H{x+s*w*.29}V{y+up*h*.6}H{x+s*w*.18}V{y+up*h*.78}L{x} {y+up*h}Z'
    return f'<path d="{q(-1)}" fill="{c}"/><path d="{q(1)}" fill="{cd}"/>'
def mango(x, y, s, c, bg, r=0):
    p = 'M0.6 15.8C-4.6 15.6 -6.4 10.6 -4.6 7.2C-3 4.2 0.6 3.6 1.8 0.6C2.4 -0.8 1.6 -2.2 0.4 -2.6C3.6 -2.6 5.6 0.6 5.4 4.8C5.2 10.2 3.6 15.8 0.6 15.8Z'
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="{p}" fill="{c}"/><path d="M0.4 13.6C-3 13.4 -4 10 -2.8 7.8C-1.4 5.6 1.6 4.8 2.8 2.4C3.8 6 3.2 13.6 0.4 13.6Z" fill="{bg}"/><path d="M0.3 11.8C-1.5 11.6 -2 9.6 -1.2 8.4C-.2 7 1.4 6.6 2 5.4C2.4 8 2.2 11.8 0.3 11.8Z" fill="{c}"/></g>'
def wall(k):   # 20 x 17 units, top z 16
    c, cl, cd = T(0, k); W, H = 20 * U, 17 * U; z = lambda v: (16 - v) * U; bg = '#5E0F2E' if k == 'c' else '#000'; pl = '#3A0A36' if k == 'c' else '#000'
    s = f'<rect width="{W}" height="{H}" fill="{bg}"/><rect width="{W}" height="{z(10.5)}" fill="{pl}"/>'
    s += f'<rect y="{z(10.62)}" width="{W}" height="{.12*U}" fill="{cl}"/><rect y="{z(10.78)}" width="{W}" height="{.05*U}" fill="{c}"/><rect y="{z(10.45)}" width="{W}" height="{.04*U}" fill="{c}"/>'
    n = 42
    for i in range(n): s += temple((i + .5) * W / n, z(10.4), W / n * .84, .62 * U, cl, cd)
    s += f'<rect y="{z(13.75)}" width="{W}" height="{.05*U}" fill="{c}"/><rect y="{z(13.95)}" width="{W}" height="{.1*U}" fill="{cl}"/>'
    for j in range(8):
        for i in range(-1, 17): s += buta((i + (.5 if j % 2 else 0) + .25) * 1.3 * U, z(8.9 - j * 1.15), 3.6, c)
    t = ''; sz = 2.05 * U; x = W / 2 - gen.width('Silk Weave', 'CormorantGaramond-Bold', sz) / 2 + .06 * U
    for q, ch in enumerate('Silk Weave'):
        t += gen.outline(ch, 'CormorantGaramond-Bold', sz, x, z(11.9), 0, 'start'); x += gen.width(ch, 'CormorantGaramond-Bold', sz) - (.15 * U if ch == 'W' else 0); st = gen.outline('Woven one step at a time.', 'Jost-Medium', .5 * U, W / 2, z(11.05), .03 * U)
    return W, H, s + f'<path d="{t}" fill="{"#F2C66C" if k=="c" else "#fff"}"/><path d="{st}" fill="{"#F6E6C4" if k=="c" else "#000"}"/>'
def cloth(k):  # 8 wide x 9 long; hem at bottom
    c, cl, cd = T(0, k); W, H = 8 * U, 9 * U; bg = '#4A0D3F' if k == 'c' else '#000'; b2 = '#6A1234' if k == 'c' else '#000'; y = H
    s = f'<rect width="{W}" height="{H}" fill="{bg}"/><rect y="{H-1.15*U}" width="{W}" height="{1.15*U}" fill="{b2}"/><rect y="{H-.16*U}" width="{W}" height="{.16*U}" fill="{cl}"/><rect y="{H-1.15*U}" width="{W}" height="{.07*U}" fill="{cl}"/><rect y="{H-.26*U}" width="{W}" height="{.04*U}" fill="{c}"/>'
    for i in range(17): s += temple((i + .5) * W / 17, H - 1.18 * U, W / 17 * .86, .46 * U, cl, cd, -1)
    for i in range(16): s += mango((i + 1) * W / 17 - .3, H - .9 * U, .033 * U, c, b2)
    for j in range(5):
        for i in range(9): s += buta((i + (.5 if j % 2 else 0)) * U, H - (2.35 + j * .9) * U, 2.4, c)
    return W, H, s
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    for nm, f in (('wall', wall), ('cloth', cloth)):
        for k in 'cm':
            W, H, s = f(k); pg = b.new_page(viewport={'width': int(W), 'height': int(H)}); pg.set_content(f'<body style="margin:0"><svg width="{W}" height="{H}" style="display:block">{s}</svg></body>'); pg.screenshot(path=f'{O}/{nm}_{k}.png'); pg.close()
    b.close()
# croc scales: jittered brick rows, large in the middle and small at the edges. tile 4 x 4 uv units, periodic in y
R = np.random.default_rng(5); P = []
rows = 13
for j in range(rows):
    x = -1.62 + (.12 if j % 2 else -.1)
    while x < 1.75:
        a = abs(x); w = .62 if a < .75 else (.36 if a < 1.2 else .22); P.append((x + w / 2 + R.normal(0, .045), (j + .5) * 4 / rows + R.normal(0, .045))); x += w
P = np.array(P); P = np.vstack([P + (0, d) for d in (-4, 0, 4)])
n = 900; yy, xx = np.mgrid[0:n, 0:n] * 4 / n; xx = xx - 2
d1 = np.full((n, n), 9.); d2 = d1.copy()
for px, py in P:
    d = ((np.abs(xx - px) * .85) ** 2.6 + np.abs(yy - py) ** 2.6) ** (1 / 2.6); m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); d1 = np.where(m, d, d1)
g = np.clip(1 - (d2 - d1) / .05, 0, 1); g = g * g * (3 - 2 * g)
Image.fromarray((g * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)).save(f'{O}/tool.png')
