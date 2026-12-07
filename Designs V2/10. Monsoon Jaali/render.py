import sys, numpy as np
from playwright.sync_api import sync_playwright
from PIL import Image
SP = sys.argv[1]
js = open('gen.js', encoding='utf8').read() + '''
const cv=document.createElement('canvas').getContext('2d');
window.go=async()=>{const L=['600 24px "Unbounded"','600 24px "Sora"'];for(const f of L)await document.fonts.load(f);
const ok=L.map(f=>document.fonts.check(f)).concat(document.fonts.size);
const MW=(s,z,f,t,w)=>{cv.font=(w||600)+' '+z+'px "'+f+'"';return cv.measureText(s).width+t*s.length};
window.out=SPECS.map((o,i)=>{const r=MONSOON(o,MW);r.svg=r.svg.split('Grad_').join('G'+i+'_');const T=t=>`<text x="${t.x+(t.a=='middle'?t.tr/2:0)}" y="${t.y}" text-anchor="${t.a}" font-family="'${t.fam}'" font-weight="${t.wt}" font-size="${t.size}" letter-spacing="${t.tr}" fill="${t.outline?"#000":t.col}" ${t.outline?`stroke="${t.col}" stroke-width="${t.outline*2}" paint-order="stroke"`:""}>${t.s}</text>`;
let t='';for(const q of r.texts){const k=`<!--T:${q.host}-->`;if(q.host&&r.svg.includes(k))r.svg=r.svg.replace(k,T(q)+k);else t+=T(q)}
return `<svg xmlns="http://www.w3.org/2000/svg" width="${r.W}" height="${r.H}" viewBox="0 0 ${r.W} ${r.H}"><defs><clipPath id="clip${i}">${r.W!=r.H?'<rect width="390" height="450" rx="78"/>':'<circle cx="233" cy="233" r="233"/>'}</clipPath></defs><g clip-path="url(#clip${i})">${r.svg}${t}</g></svg>`});
document.body.innerHTML=out.map((s,i)=>`<div id="f${i}" style="display:inline-block">${s}</div>`).join('');return ok}
'''
names = ['466_Active', '466_AOD', '466_Interactive', '390x450_Active']
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    for z in (3, 1):
        pg = b.new_page(device_scale_factor=z, viewport={'width': 2000, 'height': 1200})
        pg.set_content('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600&family=Sora:wght@600&display=block"><style>body{margin:0;background:transparent}svg{display:block}</style><body></body>', wait_until='networkidle')
        pg.add_script_tag(content=js); print(pg.evaluate('go()')); pg.wait_for_timeout(500)
        for i, n in enumerate(names):
            pg.locator(f'#f{i}').screenshot(path=(f'MonsoonJaali_{n}.png' if z == 3 else f'{SP}/k{i}.png'), omit_background=True)
            if z == 3: open(f'MonsoonJaali_{n}.svg', 'w', encoding='utf8').write(pg.evaluate(f'out[{i}]'))
    b.close()
im = Image.new('RGB', (1600, 1880), '#555')
for i, n in enumerate(names):
    a = Image.open(f'MonsoonJaali_{n}.png'); a.thumbnail((780, 780)); im.paste(a, (10 + (i % 2) * 800, 10 + (i // 2) * 820), a)
    s = Image.open(f'{SP}/k{i}.png').convert('RGBA'); s.thumbnail((200, 200)); im.paste(s, (40 + i * 240, 1660), s)
im.save(SP + '/d10sheet.png')
x = np.asarray(Image.open('MonsoonJaali_466_AOD.png').convert('L')); print('AOD lit %', (x > 20).mean() * 100 / .785)
