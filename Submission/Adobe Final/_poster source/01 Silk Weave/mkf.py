import os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
S=os.path.dirname(os.path.abspath(__file__))
for src,w,fam,sty,ps in (('CG',700,'Cormorant Garamond','Bold','CormorantGaramond-Bold'),('CGI',600,'Cormorant Garamond','SemiBold Italic','CormorantGaramond-SemiBoldItalic'),('Jost',500,'Jost','Medium','Jost-Medium'),('Jost',400,'Jost','Regular','Jost-Regular')):
    f=instancer.instantiateVariableFont(TTFont(f'{S}/dl/{src}.ttf'),{'wght':w},updateFontNames=True)
    rib=sty in('Bold','Regular')
    n=f['name']; n.names=[r for r in n.names if r.nameID not in(1,2,3,4,6,16,17,25)]
    for i,v in ((1,fam if rib else f'{fam} {sty.replace(" Italic","")}'),(2,sty if rib else ('Italic' if 'Italic' in sty else 'Regular')),(3,ps+';2026'),(4,f'{fam} {sty}'),(6,ps))+(() if rib else ((16,fam),(17,sty))): n.setName(v,i,3,1,1033)
    f['OS/2'].usWeightClass=w; f['OS/2'].fsType=0
    fs=f['OS/2'].fsSelection&~0x61; fs|=0x20 if sty=='Bold' else (0x40 if sty in('Regular','Medium') else 0x01); f['OS/2'].fsSelection=fs
    f['head'].macStyle=1 if sty=='Bold' else (2 if 'Italic' in sty else 0)
    f.save(f'{S}/fonts/{ps}.ttf'); print(ps,[g for g in f.getGlyphOrder() if g.startswith('one')][:8], f['OS/2'].sTypoAscender,f['head'].unitsPerEm)
