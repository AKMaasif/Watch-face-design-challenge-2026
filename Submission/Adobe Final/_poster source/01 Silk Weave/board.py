"""Combined master SVG (live-text parts left out) + positions for Illustrator."""
import json,re,gen
S=gen.S
OFF={'Active':(0,0),'AOD':(566,0),'Interactive':(1132,0),'Active_390x450':(1698,0)}
body='';T=[]
for n,W,H,rx in gen.ST:
    s=gen.face(W,H,rx,n.split('_')[0],True)
    px=n+'__'
    inner=re.sub(r'^<svg[^>]*>|</svg>$','',s)
    inner=re.sub(r'id="(Gold|Thread|ZariL|ZariD|Rim|Pallu|Border|Vig|Sheen|CS|CD)"',lambda m:f'id="{px}{m[1]}"',inner).replace('url(#','url(#'+px)
    inner=inner.replace(f'<g id="{n.split("_")[0]}" clip','<g id="'+('Active_Square' if 'x' in n else n)+'" clip',1)
    inner=re.sub(r'(<g id="\w+") clip-path="url\(#\w+__CS\)"',lambda m:m[1],inner,count=1)
    x,y=OFF[n];body+=f'<g id="Board_{n}" transform="translate({x} {y})">{inner}</g>'
    for t in gen.TEXT:T.append(dict(t,board=n,ox=x,oy=y))
open(f'{S}/svg/master.svg','w',encoding='utf8').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="2100" height="466" viewBox="0 0 2100 466">{body}</svg>')
json.dump(T,open(f'{S}/svg/texts.json','w'))
