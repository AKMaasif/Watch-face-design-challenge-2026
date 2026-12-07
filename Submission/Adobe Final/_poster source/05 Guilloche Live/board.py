"""Master SVG from the ORIGINAL Guilloche Live vectors (untouched). Solid-colour text is lifted out as live text;
gradient / engraved text stays as the original outlines with a hidden editable live copy."""
import re, json, os
S = os.path.dirname(os.path.abspath(__file__)); O = S + '/o2/guilloche-live/GuillocheLive_'
B = [('Active', '466_Active', 0), ('AOD', '466_AOD', 566), ('Complications', '466_Complications', 1132), ('Active_390x450', '390x450_Active', 1698)]
FT = {('Cormorant Garamond', '700'): 'CormorantGaramond-Bold', ('Jost', '500'): 'Jost-Medium'}
body = ''; T = []
for n, f, x in B:
    s = open(O + f + '_LiveText.svg', encoding='utf8').read(); px = n + '__'; out = open(O + f + '.svg', encoding='utf8').read()
    def sub(m):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', m[1])); nm = a['id'].replace('_Text', ''); keep = 'stroke' in a or 'url' in a['fill'] or 'opacity' in a
        t = dict(name=nm, text=m[2], font=FT[a['font-family'], a['font-weight']], size=float(a['font-size']), x=float(a['x']), y=float(a['y']), fill=a['fill'], track=float(a.get('letter-spacing', 0)), lining='Cormorant' in a['font-family'], board=n, ox=x, oy=0)

        if keep: t['hidden'] = 1; t['fill'] = '#E8B8A4' if 'url' in a['fill'] else a.get('stroke', a['fill'])
        if not (keep and 'Engrave' in nm): T.append(t)
        return re.search(rf'<path id="{nm}_Outline"[^>]*/>', out)[0] if keep else ''
    s = re.sub(r'<text ([^>]*)>([^<]*)</text>', sub, s); s = re.sub(r'<title>.*?</title>', '', s, flags=re.S)
    inner = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', s, flags=re.S)
    for i in set(re.findall(r'id="((?:Grad|Clip)_\w+)"', inner)): inner = re.sub(rf'(id="|url\(#){i}(["\)])', lambda m: m[1] + px + i + m[2], inner)
    inner = re.sub(r'(<g id="\w+") clip-path="url\(#\w+__Clip_Screen\)"', lambda m: m[1], inner, count=1)
    body += f'<g id="Board_{n}" transform="translate({x} 0)">{inner}</g>'
open(S + '/svg/master.svg', 'w', encoding='utf8').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="2100" height="466" viewBox="0 0 2100 466">{body}</svg>')
json.dump(T, open(S + '/svg/texts.json', 'w')); print(len(T), [(t['name'], t['text'], t.get('hidden')) for t in T])
