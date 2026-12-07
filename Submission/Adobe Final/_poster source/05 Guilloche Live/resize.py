"""Fit plaques between the guilloche rims; keep steps/date clear of the inner ring. Writes o2/ (originals untouched)."""
import re, os, shutil
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F = {k: TTFont('fonts/' + v) for k, v in (('Jost', 'Jost-Medium.ttf'), ('Cormorant Garamond', 'CormorantGaramond-Bold.ttf'))}
JW = lambda t, z, tr=0: sum(F['Jost']['hmtx'][F['Jost'].getBestCmap()[ord(c)]][0] for c in t) * z / F['Jost']['head'].unitsPerEm + tr * (len(t) - 1)
def outl(t, x, y, z, tr):
    f = F['Jost']; gs = f.getGlyphSet(); k = z / f['head'].unitsPerEm; p = SVGPathPen(gs, lambda v: f'{v:.2f}')
    for c in t:
        g = f.getBestCmap()[ord(c)]; gs[g].draw(TransformPen(p, (k, 0, 0, -k, x, y))); x += f['hmtx'][g][0] * k + tr
    return p.getCommands()
src, dst = 'o/guilloche-live/', 'o2/guilloche-live/'; os.makedirs(dst, exist_ok=True)
SP = {'466_Active': (233, 233, 32, 113.5, 24, 13, 7, 6, (9, 4), (-5, 4)), '466_Complications': (233, 233, 32, 113.5, 24, 12, 7, 6, (9, 4), (-5, 4)),
      '390x450_Active': (195, 225, 30, 100.2, 22, 12, 5, 4, (11, 6), (-5, 6)), '466_AOD': (233, 233, 0, 0, 0, 0, 0, 0, None, (-5, 4))}
def txt(s, nm, x, y, z=None, t=None, tr=0, live=True, fill=None):
    i = s.index(f'id="{nm}_Text"' if live else f'id="{nm}_Outline"'); a = s.rindex("<", 0, i); b = s.index('>', i) + 1; e = s[a:b]
    if live: e = re.sub(r' x="[^"]*" y="[^"]*"', f' x="{x:.2f}" y="{y:.2f}"', e); e = re.sub(r'font-size="[^"]*"', f'font-size="{z}"', e)
    else: e = re.sub(r' d="[^"]*"', lambda m: f' d="{outl(t, x, y, z, tr)}"', e)
    if fill: e = re.sub(r'fill="[^"]*"', f'fill="{fill}"', e)
    return s[:a] + e + s[b:]
def move(s, gid, d):          # wrap artwork of one group in a translate
    m = re.search(rf'(<g id="{gid}")( transform="translate\(([-\d.]+) ([-\d.]+)\)( scale\([^)]*\))?")?', s)
    if m[2]: new = f'{m[1]} transform="translate({float(m[3])+d[0]:.2f} {float(m[4])+d[1]:.2f}){m[5] or ""}"'
    else: new = f'{m[1]} transform="translate({d[0]} {d[1]})"'
    return s[:m.start()] + new + s[m.end():]
def mvtext(s, nm, d, live):
    if not live and nm == 'Date_Date_Value': return s.replace(f'<path id="{nm}_Outline"', f'<path id="{nm}_Outline" transform="translate({d[0]} {d[1]})"')
    if not live: return move(s, re.search(rf'<g id="({nm}__[^"]*)"', s)[1], d)
    i = s.index(f'id="{nm}_Text"'); m = re.compile(r' x="([^"]*)" y="([^"]*)"').search(s, i)
    return s[:m.start()] + f' x="{float(m[1])+d[0]:.2f}" y="{float(m[2])+d[1]:.2f}"' + s[m.end():]
for k, (cx, cy, H, r0, vz, pad, g1, g2, sd, dd) in SP.items():
    for live in (0, 1):
        fn = f'GuillocheLive_{k}{"_LiveText" if live else ""}.svg'; s = open(src + fn, encoding='utf8').read()
        for n in ('Date_Day_Value', 'Date_Date_Value'): s = mvtext(s, n, dd, live)
        if sd:
            s = mvtext(s, 'Steps_Value', sd, live); s = move(s, 'Icon_Steps_Footprints', (sd[0], sd[1] + 1))
            if 'Comp' in k:
                s = s.replace('x="124.0" y="199.0" width="80.0" height="76.0"', 'x="134.0" y="203.0" width="78.5" height="72.0"').replace('x="265.0" y="199.0" width="72.0" height="76.0"', 'x="261.5" y="203.0" width="68.0" height="72.0"')
            v = '118' if 'Comp' in k else '72'; hi = 27.2; vw = JW(v, vz); uw = JW('BPM', 22, 1); bw = JW('82%', 22); bi = 37.6
            for nm, W, yc in (('HeartRate', pad * 2 + hi + g1 + vw + g2 + uw, cy - r0 - H / 2), ('Battery', pad * 2 + bi + g1 + bw, cy + r0 + H / 2)):
                x = cx - W / 2; y = yc - H / 2
                a = s.index(f'id="{nm}_AppliedPlaque"'); b = s.index('<g id="Icon', a); seg = s[a:b]
                R = iter(((x + 1, y + 2), (x, y)))
                def rr(m, R=R): px, py = next(R); return f'x="{px:.1f}" y="{py:.1f}" width="{W:.1f}" height="{H}" rx="{H/2:.1f}"'
                s = s[:a] + re.sub(r'x="[^"]*" y="[^"]*" width="[^"]*" height="[^"]*" rx="[^"]*"', rr, seg) + s[b:]
                bl = yc + 22 * .7 / 2
                if nm == 'HeartRate':
                    sc = 1.09; s = re.sub(r'(id="Icon_HeartRate_Heart" transform=")[^"]*', rf'\g<1>translate({x+pad+.5-sc:.2f} {yc-12.5*sc+.4:.2f}) scale({sc})', s)
                    tx = x + pad + hi + g1; s = txt(s, 'HeartRate_Value', tx, yc + vz * .35, vz, v, 0, live); s = txt(s, 'HeartRate_Unit', tx + vw + g2, bl, 22, 'BPM', 1, live, '#6B3325')
                else:
                    sc = .97; s = re.sub(r'(id="Icon_Battery_Cell" transform=")[^"]*', rf'\g<1>translate({x+pad:.2f} {yc-12.5*sc:.2f}) scale({sc})', s)
                    s = txt(s, 'Battery_Value', x + pad + bi + g1, bl, 22, '82%', 0, live)
                far = ((W / 2 - H / 2) ** 2 + (r0 + H / 2) ** 2) ** .5 + H / 2; print(k, nm, round(W, 1), 'outer r', round(far, 1), 'inner r', r0)
            # marker shadows stop at the marker tip, off the silver rim
            s = re.sub(r'(height=")(28|22)(" fill="#021510")', lambda m: f'{m[1]}{int(m[2])-3}{m[3]}', s)
        s = re.sub(r'(id="HeartRate_Value__Jost-Medium_)26px', rf'\g<1>{vz}px', s) if vz else s
        open(dst + fn, 'w', encoding='utf8').write(s)
