import re, json, io, math, resvg_py, numpy as np
from PIL import Image
D="/workspace/titan-wf/silk-weave/"
log=json.load(open("log.json"))
print("TEXT sizes:", sorted({(t['font'],t['size']) for t in log['text']}), "min =", min(t['size'] for t in log['text']))
def render_only(path, keep_ids, zoom=1):
    s=open(path).read()
    # hide everything inside the screen group except kept ids: wrap by isolating via display=none on top-level siblings
    body=re.search(r'(<g id="SilkWeave_[^"]+"[^>]*>)(.*)(</g>\s*</svg>)', s, re.S)
    inner=body.group(2)
    # find kept elements' full text by balanced matching
    out=[]
    for kid in keep_ids:
        i=inner.find(f'id="{kid}')
        st=inner.rfind('<g',0,i); depth=0; j=st
        for m in re.finditer(r'<g[\s>]|</g>', inner[st:]):
            depth += 1 if m.group().startswith('<g') else -1
            if depth==0: j=st+m.end(); break
        out.append(inner[st:j])
    s2=s[:body.start(2)]+''.join(out)+s[body.end(2):]
    png=resvg_py.svg_to_bytes(svg_string=s2, zoom=zoom)
    return np.array(Image.open(io.BytesIO(bytes(png))).convert('RGBA'))
f=D+"SilkWeave_466_Active.svg"
for icon in ["Icon_Steps_Footprints","Icon_HeartRate_Heart","Icon_Battery_Cell"]:
    a=render_only(f,[icon],zoom=4)[:,:,3]; ys,xs=np.nonzero(a>20)
    print(f"{icon}: {(xs.max()-xs.min()+1)/4:.1f} x {(ys.max()-ys.min()+1)/4:.1f} px")
# data inside inner circle (r <= 202.5 inner dial edge)
for fn in ["SilkWeave_466_Active.svg","SilkWeave_466_Complications.svg","SilkWeave_466_AOD.svg"]:
    ids=["Date_DayDate","Time_Digital","Complication_Steps","Complication_HeartRate","Complication_Battery"]
    s=open(D+fn).read(); ids=[i for i in ids if f'id="{i}"' in s]
    a=render_only(D+fn,ids,zoom=2)[:,:,3]; ys,xs=np.nonzero(a>10)
    r=np.sqrt((xs/2-233)**2+(ys/2-233)**2).max()
    print(fn, "max data radius %.1f (inner dial r=202.5, ring starts 202.5)"%r)
# AOD lit pixels
im=np.array(Image.open(D+"SilkWeave_466_AOD.png").convert('RGB')).astype(float)
yy,xx=np.mgrid[:1398,:1398]; inside=((xx-699)**2+(yy-699)**2)<=699**2
lum=im.max(axis=2); print("AOD lit pixels (>10/255): %.2f%%"%(100*((lum>10)&inside).sum()/inside.sum()), " avg APL %.2f%%"%(100*(lum[inside]/255).mean()))
# colour split for active
im=np.array(Image.open(D+"SilkWeave_466_Active.png").convert('RGB')).astype(float)
px=im[inside]; r,g,b=px[:,0],px[:,1],px[:,2]
gold=(r>140)&(g>100)&(b<120)&(r-b>70)
ivory=(r>170)&(g>150)&(b>=120)
dark=~gold&~ivory
# split dark into maroon (r>b) warp-ish vs aubergine/border
maroon=dark&(r>=b*1.6); aub=dark&~maroon
n=len(px)
print("Active colour split: maroon %.1f%% | aubergine/border %.1f%% | gold %.1f%% | ivory text %.1f%%"%tuple(100*x.sum()/n for x in [maroon,aub,gold,ivory]))
