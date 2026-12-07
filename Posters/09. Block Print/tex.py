"""Printed cotton textures (title panel, table cloth, folded yardage) drawn in Chrome from the face's own lotus motif."""
import sys
from playwright.sync_api import sync_playwright
O = sys.argv[1]
js = open(r'D:\Watch Face Design\Designs V2\09. Block Print\gen.js', encoding='utf8').read() + '''
let sd=5;const Rn=(a,b)=>{sd=(sd*16807)%2147483647;return a+(b-a)*sd/2147483647};
const LT=(x,y,s,r,a,b,n,j=1)=>`<g transform="translate(${x+j*Rn(-3,3)} ${y+j*Rn(-3,3)}) rotate(${r+j*Rn(-3,3)}) scale(${s})" opacity="${Rn(.86,1)}">${motif('lotus',a,b,n)}</g>`;
const voids=(W,H,k,c)=>{let t='';for(let i=0;i<k;i++)t+=`<circle cx="${Rn(0,W)}" cy="${Rn(0,H)}" r="${Rn(1,3.2)}" fill="${c}" opacity=".7"/>`;return t};
const I='#101F62',M='#A52212',N='#EEDFC0';
window.mk={
panel(){const W=2500,H=3500;let t=`<rect width="${W}" height="${H}" fill="${N}"/>`;
 for(let r=0,y=1120;y<H+100;y+=205,r++)for(let k=0;k<(r%2?7:8);k++)t+=LT(W/2+(k-(r%2?3:3.5))*224,y,1.05,0,I,M,N);
 for(const s of[0,1]){const q=s?`translate(${W} 0) scale(-1 1)`:'';t+=`<g transform="${q}"><rect x="0" width="86" height="${H}" fill="${M}"/><rect x="100" width="132" height="${H}" fill="${I}"/><rect x="250" width="12" height="${H}" fill="${M}"/></g>`;
 for(let y=40;y<H;y+=62)t+=`<circle cx="${s?W-43:43}" cy="${y}" r="11" fill="${N}"/>`;
 for(let y=80,k=0;y<H;y+=92,k++)t+=k%2?`<circle cx="${s?W-166:166}" cy="${y}" r="13" fill="${N}"/>`:LT(s?W-166:166,y,1.02,0,N,'#F0B09C',I,.3)}
 t+=`<text x="${W/2+10}" y="640" text-anchor="middle" font-family="Alfa Slab One" font-size="300" fill="#DE9380">Block Print</text><text x="${W/2}" y="631" text-anchor="middle" font-family="Alfa Slab One" font-size="300" fill="${I}">Block Print</text>`;
 t+=`<text x="${W/2}" y="845" text-anchor="middle" font-family="Eczar" font-weight="700" font-size="112" fill="${M}">Stamp your day into cloth.</text>`;
 return[W,H,t+voids(W,H,900,N)]},
table(){const W=3000,H=1600;let t=`<rect width="${W}" height="${H}" fill="${N}"/>`;for(let x=1010;x<2700;x+=150)t+=x<99?'':'';return[W,H,t]},
indigo(){let t=`<rect width="600" height="600" fill="${I}"/>`;for(const[x,y]of[[150,150],[450,450]])t+=LT(x,y,1.7,0,N,'#E9A592',I,0);for(const[x,y]of[[450,150],[150,450]])t+=`<circle cx="${x}" cy="${y}" r="20" fill="${N}"/>`+[0,1,2,3,4,5].map(k=>`<circle cx="${x+48*Math.cos(k*1.047)}" cy="${y+48*Math.sin(k*1.047)}" r="10" fill="${N}"/>`).join('');return[600,600,t]},
madder(){let t=`<rect width="600" height="600" fill="${M}"/>`;for(let y=50;y<600;y+=100)for(let x=(y-50)%200?100:50;x<650;x+=100)t+=`<path transform="translate(${x} ${y})" d="${petal(0,-30,30,15)}" fill="${N}"/>`;return[600,600,t]},
cream(){let t=`<rect width="600" height="600" fill="${N}"/>`;for(const[x,y]of[[150,150],[450,450]])t+=LT(x,y,1.8,0,I,M,N,0);return[600,600,t]},
mustard(){let t=`<rect width="600" height="600" fill="#D08F16"/>`;for(const[x,y]of[[150,150],[450,450]])t+=LT(x,y,1.6,0,I,N,'#D08F16',0);return[600,600,t]},
row(){let t='';for(let k=0;k<6;k++)t+=LT(150+k*300,150,2.5,0,I,M,N);return[1800,300,t]}};
window.svg=k=>{const[W,H,t]=mk[k]();return`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" style="display:block">${t}</svg>`};
window.motifPaths=MOTIF.lotus;
'''
import json
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); pg = b.new_page(viewport={'width': 2500, 'height': 3500})
    pg.set_content('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Eczar:wght@700&display=block"><style>body{margin:0}</style><body></body>', wait_until='networkidle'); pg.add_script_tag(content=js)
    pg.evaluate("Promise.all([document.fonts.load('40px \"Alfa Slab One\"'),document.fonts.load('700 40px Eczar')])")
    for k in ('panel', 'indigo', 'madder', 'cream', 'mustard', 'row'):
        pg.evaluate(f"document.body.innerHTML=svg('{k}')"); pg.locator('svg').screenshot(path=f'{O}/{k}.png', omit_background=k == 'row')
    json.dump(pg.evaluate('motifPaths'), open(O + '/lotus.json', 'w')); b.close()
