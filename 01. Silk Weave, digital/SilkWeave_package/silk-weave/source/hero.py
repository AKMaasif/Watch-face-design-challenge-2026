import re, resvg_py, math
import silkweave as sw
D="/workspace/titan-wf/silk-weave/"
W,H=2400,1260
def nested(fn, pre, x, y, size):
    s=open(D+fn).read()
    s=re.sub(r'<\?xml[^>]*>','',s)
    s=re.sub(r'id="([^"]+)"', lambda m:f'id="{pre}{m.group(1)}"', s)
    s=re.sub(r'url\(#([^)]+)\)', lambda m:f'url(#{pre}{m.group(1)})', s)
    s=s.replace('<svg xmlns="http://www.w3.org/2000/svg" width="466" height="466"', f'<svg x="{x}" y="{y}" width="{size}" height="{size}"',1)
    return s
size=600; gap=150; total=3*size+2*gap; x0=(W-total)/2; y0=300
labels=["ACTIVE","ALWAYS-ON","COMPLICATIONS · GOAL WOVEN"]
files=["SilkWeave_466_Active.svg","SilkWeave_466_AOD.svg","SilkWeave_466_Complications.svg"]
parts=[]
for i,(f,l) in enumerate(zip(files,labels)):
    x=x0+i*(size+gap); cx=x+size/2; cy=y0+size/2
    # soft floor shadow + polished case ring
    parts.append(f'<g id="Hero_Watch_{i+1}">'
      f'<ellipse cx="{cx}" cy="{cy+size/2+46}" rx="{size*0.42}" ry="18" fill="#000" opacity="0.55"/>'
      f'<circle cx="{cx}" cy="{cy}" r="{size/2+22}" fill="url(#Hero_Case)"/>'
      f'<circle cx="{cx}" cy="{cy}" r="{size/2+21}" fill="none" stroke="#FFE7B8" stroke-opacity="0.35" stroke-width="1.5"/>'
      f'<circle cx="{cx}" cy="{cy}" r="{size/2+5}" fill="#050103"/>'
      + nested(f, f"w{i}_", x, y0, size) +
      sw.text_el(f"Hero_Label_{i+1}", l, "Jost-Medium", 26, cx, y0+size+110, "#CDB892", tracking=6) + '</g>')
title = sw.text_el("Hero_Title", "Silk Weave", "CormorantGaramond-SemiBoldItalic", 120, W/2, 170, "url(#Grad_GoldBright)")
sub = sw.text_el("Hero_Subtitle", "A Kanchipuram silk dial where every step weaves a thread of gold", "Jost-Regular", 32, W/2, 232, "#E9D8B8", tracking=1.5)
orn = ''.join(f'<path d="M{W/2+s*(330+k*22)} 150l6 -6l6 6l-6 6z" fill="#B48A3C" opacity="{1-k*0.3}"/>' for s in (-1,1) for k in range(3))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><radialGradient id="Hero_BG" cx="0.5" cy="0.42" r="0.75"><stop offset="0" stop-color="#3A0A1E"/><stop offset="0.55" stop-color="#16040C"/><stop offset="1" stop-color="#070205"/></radialGradient>
<linearGradient id="Hero_Case" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9CF9A"/><stop offset="0.3" stop-color="#8C6A3A"/><stop offset="0.55" stop-color="#F3DDB0"/><stop offset="0.8" stop-color="#6E5030"/><stop offset="1" stop-color="#C9A878"/></linearGradient>
<linearGradient id="Grad_GoldBright" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF4CF"/><stop offset="0.35" stop-color="#F6D27A"/><stop offset="0.7" stop-color="#C08A2C"/><stop offset="1" stop-color="#EAC164"/></linearGradient></defs>
<g id="Hero_Background"><rect width="{W}" height="{H}" fill="url(#Hero_BG)"/></g>
<g id="Hero_Title_Block">{title}{sub}{orn}</g>
{''.join(parts)}
</svg>'''
open(D+"SilkWeave_Hero_Presentation.svg","w").write(svg)
open(D+"SilkWeave_Hero_Presentation.png","wb").write(bytes(resvg_py.svg_to_bytes(svg_string=svg)))
print("ok")
