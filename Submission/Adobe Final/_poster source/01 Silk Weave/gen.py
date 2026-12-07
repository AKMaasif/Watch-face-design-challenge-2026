"""Silk Weave: Kanchipuram silk with a korvai join. Gold temple teeth are woven along the join as you walk. Original artwork."""
import math, os, json, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
S=os.path.dirname(os.path.abspath(__file__)); _f={}
def font(k):
    if k not in _f:_f[k]=TTFont(f'{S}/fonts/{k}.ttf')
    return _f[k]
def glyphs(t,k):
    f=font(k);c=f.getBestCmap();go=f.getGlyphSet();r=[c[ord(x)] for x in t]
    return [n+'.lf' if n+'.lf' in go else n for n in r] if k.startswith('Corm') and 'Bold' in k and any(x.isdigit() for x in t) else r
def width(t,k,sz,tr=0):
    f=font(k);s=sz/f['head'].unitsPerEm
    return sum(f['hmtx'][n][0]*s for n in glyphs(t,k))+tr*(len(t)-1)
def outline(t,k,sz,x,y,tr=0,anchor='middle'):
    f=font(k);gs=f.getGlyphSet();s=sz/f['head'].unitsPerEm;w=width(t,k,sz,tr)
    cx=x-w/2 if anchor=='middle' else x;d=''
    for n in glyphs(t,k):
        p=SVGPathPen(gs,ntos=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'));gs[n].draw(TransformPen(p,(s,0,0,-s,cx,y)));d+=p.getCommands();cx+=f['hmtx'][n][0]*s+tr
    return d
LIVE=False;TEXT=[]
def text(name,t,k,sz,x,y,fill,tr=0,anchor='middle'):
    x0=x-width(t,k,sz,tr)/2 if anchor=='middle' else x
    TEXT.append(dict(name=name,text=t,font=k,size=sz,x=x0,y=y,fill=fill,track=tr))
    return '' if LIVE else f'<path id="{name}" d="{outline(t,k,sz,x0,y,tr,"start")}" fill="{fill}"/>'
IV='#F6E9D0';DIM='#D9C39A'
def defs(W,H,clip,dial):
    lg=lambda i,s,v='x1="0" y1="0" x2="0" y2="1"':f'<linearGradient id="{i}" {v}>'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in s)+'</linearGradient>'
    cx=W/2;cy=H/2
    return '<defs>'+lg('Gold',[(0,'#FFF6D8'),(.34,'#F7D88A'),(.62,'#DFAE4C'),(.86,'#C08A30'),(1,'#E8C472')])+lg('Thread',[(0,'#C08A30'),(.5,'#F3CE72'),(1,'#FFE9AE')],'x1="0" y1="0" x2="1" y2="0"')\
    +lg('ZariL',[(0,'#FFE9AE'),(1,'#D9A748')],'x1="0" y1="0" x2="1" y2="0"')+lg('ZariD',[(0,'#B17C28'),(1,'#8A5A18')],'x1="0" y1="0" x2="1" y2="0"')\
    +lg('Rim',[(0,'#FFF0C4'),(.3,'#C08F3C'),(.5,'#7E531A'),(.7,'#D9AE5A'),(1,'#FFE9B4')],'x1="0" y1="0" x2="1" y2="1"')\
    +lg('Pallu',[(0,'#3A0B33'),(.5,'#2A0727'),(1,'#1A0419')])\
    +f'<radialGradient id="Border" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{max(cx,cy)}"><stop offset=".84" stop-color="#4A0B22"/><stop offset=".93" stop-color="#330716"/><stop offset="1" stop-color="#1A030B"/></radialGradient>'\
    +f'<radialGradient id="Vig" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{max(cx,cy)}"><stop offset=".5" stop-color="#14020B" stop-opacity="0"/><stop offset=".88" stop-color="#14020B" stop-opacity=".66"/><stop offset="1" stop-color="#14020B" stop-opacity=".66"/></radialGradient>'\
    +'<linearGradient id="Sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFC2D6" stop-opacity="0"/><stop offset=".2" stop-color="#FFC2D6" stop-opacity=".2"/><stop offset=".36" stop-color="#FFC2D6" stop-opacity="0"/><stop offset=".6" stop-color="#B066FF" stop-opacity="0"/><stop offset=".76" stop-color="#B066FF" stop-opacity=".12"/><stop offset=".9" stop-color="#B066FF" stop-opacity="0"/></linearGradient>'\
    +f'<clipPath id="CS">{clip}</clipPath><clipPath id="CD">{dial}</clipPath></defs>'
# ---- silk
def weave(x0,y0,x1,y1,cell=2.6):
    A=[];B=[];a=[];b=[]
    for j in range(int((y1-y0)/cell)+1):
        y=y0+j*cell+cell/2;xs=x0+(j%2)*cell;A.append(f'M{xs:.1f} {y:.1f}H{x1:.1f}');a.append(f'M{xs:.1f} {y-.6:.1f}H{x1:.1f}')
    for i in range(int((x1-x0)/cell)+1):
        x=x0+i*cell+cell/2;ys=y0+(0 if i%2 else cell);B.append(f'M{x:.1f} {ys:.1f}V{y1:.1f}');b.append(f'M{x-.6:.1f} {ys:.1f}V{y1:.1f}')
    da=f'stroke-dasharray="{cell-.35:.2f} {cell+.35:.2f}" fill="none"';R=f'x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"'
    return f'<rect id="Silk_Base" {R} fill="#2A0614"/><path id="Silk_Weft_Aubergine" d="{"".join(A)}" stroke="#531243" stroke-width="2.2" {da}/><path id="Silk_Weft_Light" d="{"".join(a)}" stroke="#6E2258" stroke-width=".6" {da}/><path id="Silk_Warp_Maroon" d="{"".join(B)}" stroke="#741839" stroke-width="2.2" {da}/><path id="Silk_Warp_Light" d="{"".join(b)}" stroke="#9A2C52" stroke-width=".6" {da}/><rect id="Silk_Sheen" {R} fill="url(#Sheen)"/>'
def buta(x,y,s,op,name):
    p=lambda a:f'<path d="M0 -1C2.6 -3.4 2.4 -6 0 -8C-2.4 -6 -2.6 -3.4 0 -1Z" transform="rotate({a})"/>'
    return f'<g id="{name}" transform="translate({x:.1f} {y:.1f}) scale({s})" fill="#E9BE63" opacity="{op}">'+''.join(p(a) for a in(0,90,180,270))+''.join(f'<circle cx="{4.6*math.cos(math.radians(a)):.2f}" cy="{4.6*math.sin(math.radians(a)):.2f}" r=".8"/>' for a in(45,135,225,315))+'<circle r="1.2"/></g>'
# ---- zari border: kept from the original ring, recut with lit and shaded facets
L='M0 0H-11L-10 4.5H-7.5L-7 9H-5L-4.4 13H-2.6L-1 17.5L0 19.5Z';Rr='M0 0H11L10 4.5H7.5L7 9H5L4.4 13H2.6L1 17.5L0 19.5Z'
def spire(n):return f'<g id="{n}"><path d="{L}" fill="url(#ZariL)"/><path d="{Rr}" fill="#B8822E"/><path d="M-9.6 4.5H9.6M-6.6 9H6.6M-4 13H4" stroke="#3A0919" stroke-width=".8" fill="none"/><circle cy="21.8" r="1.4" fill="#FFE9AE"/></g>'
def mango(n):
    p='M0.6 15.8C-4.6 15.6 -6.4 10.6 -4.6 7.2C-3 4.2 0.6 3.6 1.8 0.6C2.4 -0.8 1.6 -2.2 0.4 -2.6C3.6 -2.6 5.6 0.6 5.4 4.8C5.2 10.2 3.6 15.8 0.6 15.8Z'
    return f'<g id="{n}"><path d="{p}" fill="#C8933C"/><path d="M0.4 13.6C-3 13.4 -4 10 -2.8 7.8C-1.4 5.6 1.6 4.8 2.8 2.4C3.8 6 3.2 13.6 0.4 13.6Z" fill="#4A0B22"/><path d="M0.3 11.8C-1.5 11.6 -2 9.6 -1.2 8.4C-.2 7 1.4 6.6 2 5.4C2.4 8 2.2 11.8 0.3 11.8Z" fill="#FFDF97"/></g>'
def place(p,inner):
    x,y,nx,ny=p;return f'<g transform="translate({x:.2f} {y:.2f}) rotate({math.degrees(math.atan2(-nx,ny)):.2f})">{inner}</g>'
def sampler(W,H,ins,rx):
    if rx is None:
        r=W/2-ins;return 2*math.pi*r,lambda s:(W/2+r*math.sin(s/r),H/2-r*math.cos(s/r),-math.sin(s/r),math.cos(s/r))
    x=y=ins;w=W-2*ins;h=H-2*ins;r=rx-ins;q=math.pi/2*r
    seg=[(w/2-r,lambda u:(W/2+u,y,0,1))]
    def arc(cx,cy,a0):return (q,lambda u:(cx+r*math.cos(a0+u/r),cy+r*math.sin(a0+u/r),-math.cos(a0+u/r),-math.sin(a0+u/r)))
    seg+=[arc(x+w-r,y+r,-math.pi/2),(h-2*r,lambda u:(x+w,y+r+u,-1,0)),arc(x+w-r,y+h-r,0),(w-2*r,lambda u:(x+w-r-u,y+h,0,-1)),arc(x+r,y+h-r,math.pi/2),(h-2*r,lambda u:(x,y+h-r-u,1,0)),arc(x+r,y+r,math.pi),(w/2-r,lambda u:(x+r+u,y,0,1))]
    T=sum(a for a,_ in seg)
    def at(s):
        s%=T
        for a,f in seg:
            if s<=a:return f(s)
            s-=a
        return seg[-1][1](seg[-1][0])
    return T,at
def shape(W,H,i,rx,extra):return f'<circle cx="{W/2}" cy="{H/2}" r="{W/2-i}" {extra}/>' if rx is None else f'<rect x="{i}" y="{i}" width="{W-2*i}" height="{H-2*i}" rx="{rx-i}" {extra}/>'
def ring(W,H,rx,n,aod):
    T,at=sampler(W,H,8,rx);st=T/n
    if aod:
        return '<g id="Ring_AOD">'+shape(W,H,4,rx,'id="Ring_Hairline" fill="none" stroke="#6B5424" stroke-width="1"')+''.join(place(at(k*st),'<path d="M-8 0L0 14L8 0" fill="none" stroke="#7A602A" stroke-width="1.1"/>') for k in range(n))+'</g>'
    T2,at2=sampler(W,H,10,rx);T3,at3=sampler(W,H,33.4,rx);nb=round(T3/5.6)
    return '<g id="Ring_Zari_Border">'+shape(W,H,0,rx,'id="Ring_Base" fill="url(#Border)"')+shape(W,H,1.6,rx,'id="Ring_Rim" fill="none" stroke="url(#Rim)" stroke-width="3.2"')+shape(W,H,5.2,rx,'id="Ring_Hairline" fill="none" stroke="#E2BF6E" stroke-width=".7"')\
      +'<g id="Temple_Spires">'+''.join(place(at(k*st),spire(f'Spire_{k+1:02d}')) for k in range(n))+'</g><g id="Mango_Butas">'+''.join(place(at2((k+.5)*T2/n),mango(f'Mango_{k+1:02d}')) for k in range(n))+'</g></g>',\
      shape(W,H,30.5,rx,'id="Dial_Edge" fill="none" stroke="#E2BF6E" stroke-width="1"')+'<g id="Zari_Beads" fill="#E2BF6E">'+''.join('<circle cx="%.2f" cy="%.2f" r=".95"/>'%at3(k*T3/nb)[:2] for k in range(nb))+'</g>'
# ---- icons (28 px)
def steps(x,y,c):
    a='M7.2 1C10.2 1 11.6 4.2 11.4 8.2C11.2 11.4 10.2 13.6 7.4 13.6C4.4 13.6 3.2 11.4 3.2 8.2C3.2 4.4 4.4 1 7.2 1ZM4.2 15.6H10.6C10.8 18.6 9.6 20.6 7.4 20.6C5.2 20.6 4 18.6 4.2 15.6Z'
    b='M21.8 6.4C24.8 6.4 26 9.8 25.8 13.6C25.6 16.8 24.6 19 21.6 19C18.8 19 17.8 16.8 17.6 13.6C17.4 9.6 18.8 6.4 21.8 6.4ZM18.4 21H24.8C25 24 23.8 26 21.6 26C19.4 26 18.2 24 18.4 21Z'
    return f'<g id="Icon_Steps" transform="translate({x-3:.1f} {y-.6:.1f}) scale(1.14)"><path d="{a}{b}" fill="{c}"/></g>'
def heart(x,y,c):return f'<g id="Icon_Heart_Rate" transform="translate({x-1:.1f} {y:.1f}) scale(1.14)"><path d="M13 24C11.6 22.7 1 15.8 1 8.2C1 4 4 1 7.6 1C10 1 11.9 2.3 13 4.3C14.1 2.3 16 1 18.4 1C22 1 25 4 25 8.2C25 15.8 14.4 22.7 13 24Z" fill="{c}"/><path d="M4 11.6H8.6L10.6 7.4L13.4 15.4L15.6 10.2H22" fill="none" stroke="#3A0919" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/></g>'
def batt(x,y,c,l):return f'<g id="Icon_Battery" transform="translate({x:.1f} {y:.1f})"><rect x="1" y="1" width="33" height="24" rx="6.5" fill="none" stroke="{c}" stroke-width="2"/><path d="M36 9.5C38 9.5 39 10.5 39 13C39 15.5 38 16.5 36 16.5Z" fill="{c}"/><rect x="4" y="4" width="{27*l:.1f}" height="18" rx="4" fill="{c}"/></g>'
# ---- korvai join: 20 temple teeth, 500 steps each
def tooth(x,y,w,h,kind):
    p=lambda s:f'M{x:.2f} {y:.2f}H{x+s*w/2:.2f}V{y-h*.3:.2f}H{x+s*w*.34:.2f}V{y-h*.56:.2f}H{x+s*w*.19:.2f}V{y-h*.78:.2f}L{x:.2f} {y-h:.2f}Z'
    if kind=='on':return f'<path d="{p(-1)}" fill="#FFE3A0"/><path d="{p(1)}" fill="#C48D36"/>'
    d=f'M{x-w/2:.2f} {y:.2f}V{y-h*.3:.2f}H{x-w*.34:.2f}V{y-h*.56:.2f}H{x-w*.19:.2f}V{y-h*.78:.2f}L{x:.2f} {y-h:.2f}L{x+w*.19:.2f} {y-h*.78:.2f}V{y-h*.56:.2f}H{x+w*.34:.2f}V{y-h*.3:.2f}H{x+w/2:.2f}V{y:.2f}'
    return f'<path d="{d}" fill="none" stroke="{"#C9A04E" if kind=="aodon" else ("#4A3A1C" if kind=="aod" else "#D9A96A")}" stroke-width="{1.3 if kind=="aodon" else .9}" opacity="{1 if kind!="off" else .5}"/>'
def join(W,x0,x1,y,n,fr,aod,th=17):
    w=(x1-x0)/n;on=n*fr;xe=x0+(x1-x0)*min(fr,1);done=fr>=1
    o='<g id="Steps_Korvai_Teeth">'+''.join(f'<g id="Tooth_{k+1:02d}">'+tooth(x0+(k+.5)*w,y-3,w*.84,th,('aodon' if k+.5<on else 'aod') if aod else ('on' if k+.5<on else 'off'))+'</g>' for k in range(n))+'</g>'
    if aod:return o+f'<path id="Thread_AOD" d="M{x0:.1f} {y}H{xe:.1f}" stroke="#E3BC62" stroke-width="2.2" stroke-linecap="round"/><circle id="Thread_Tip_AOD" cx="{xe:.1f}" cy="{y}" r="3.4" fill="#E3BC62"/>'
    o+=f'<g id="Zari_Thread"><path d="M{x0:.1f} {y}H{x1:.1f}" stroke="#D9A96A" stroke-opacity=".5" stroke-width="1.6" stroke-dasharray=".1 5.5" stroke-linecap="round"/><path d="M{x0:.1f} {y+1.8}H{xe:.1f}" stroke="#0C0107" stroke-opacity=".6" stroke-width="5" stroke-linecap="round"/><path d="M{x0:.1f} {y}H{xe:.1f}" stroke="#E9BE63" stroke-width="4.4" stroke-linecap="round"/><path d="M{x0+1:.1f} {y}H{xe:.1f}" stroke="#A8741F" stroke-width="3.2" stroke-dasharray="1 2.6"/><path d="M{x0:.1f} {y-1.2}H{xe:.1f}" stroke="#FFF4CF" stroke-opacity=".85" stroke-width="1"/></g>'
    if done:return o+f'<g id="Goal_Lotus_Knot" transform="translate({W/2} {y}) scale(1.25)"><circle r="15" fill="#2A0727"/>'+''.join(f'<path d="M0 -13.4C4.2 -8.6 4 -3.4 0 0C-4 -3.4 -4.2 -8.6 0 -13.4Z" transform="rotate({a})" fill="{"#FFE3A0" if a%90==0 else "#D29C42"}"/>' for a in(45,135,225,315,0,90,180,270))+'<circle r="3.6" fill="#4A0B22"/><circle r="2.1" fill="#FFF4CF"/></g>'
    return o+f'<g id="Shuttle" transform="translate({xe-14:.2f} {y}) scale(1.22)"><path d="M-6 2C-2 -6 14 -6.4 30 2C14 9.6 -2 9 -6 2Z" fill="#0C0107" opacity=".5"/><path d="M-6 0C-2 -7.6 14 -8 30 0C14 8 -2 7.6 -6 0Z" fill="url(#Gold)"/><rect x="4" y="-3" width="14" height="6" rx="3" fill="#3A0919"/><rect x="6" y="-1.5" width="10" height="3" rx="1.5" fill="#F6D27A"/><path d="M-3 -1.6C3 -5 16 -5.4 26 -.8" stroke="#FFF9E2" stroke-width="1" fill="none"/></g>'
def face(W,H,rx,st,live):
    global LIVE,TEXT
    LIVE=live;TEXT=[];aod=st=='AOD';goal=st=='Interactive';cx=W/2;rd=rx is None
    Y=dict(date=118,time=244,ts=160,join=286,x0=52,x1=414,row=337,sx=160,hx=322,bat=392) if rd else dict(date=105,time=226,ts=137,join=270,x0=42,x1=348,row=327,sx=120,hx=282,bat=385)
    st_=10248 if goal else 6842;fr=min(1,st_/10000);o=[]
    d=defs(W,H,shape(W,H,0,rx,''),shape(W,H,30.5,rx,''))
    G=lambda i,b,c='':o.append(f'<g id="{i}"{c}>{b}</g>')
    if aod:G('Background',shape(W,H,0,rx,'id="Black" fill="#000"'));o.append(ring(W,H,rx,24,True))
    else:
        r,edge=ring(W,H,rx,24,False);o.append(r)
        j=Y['join'];b=weave(28,28,W-28,j+2)
        keep=[(cx-92,Y['date']-34,cx+92,Y['date']+14),(cx-182,Y['time']-118,cx+182,Y['time']+14)]
        k=0;bt=''
        for a in range(-2,9):
            for q in range(-6,7):
                x=cx+q*39+(0 if a%2==0 else 19.5);y=58+a*25
                if y>j-32 or y<44 or not((math.hypot(x-cx,y-H/2)<W/2-46) if rd else(48<x<W-48 and y>50)):continue
                if any(A-8<x<C+8 and B-8<y<D+8 for A,B,C,D in keep):continue
                k+=1;bt+=buta(x,y,.95,.8,f'Buta_{k:02d}')
        pl=f'<rect id="Pallu_Ground" x="0" y="{j}" width="{W}" height="{H-j}" fill="url(#Pallu)"/><path id="Pallu_Satin" d="{"".join(f"M0 {j+2+i*2.4:.1f}H{W}" for i in range(int((H-j)/2.4)))}" stroke="#7A2A72" stroke-opacity=".2" stroke-width=".7"/>'
        G('Background_Silk',b+f'<g id="Zari_Butas">{bt}</g><g id="Korvai_Pallu">{pl}</g>'+shape(W,H,30.5,rx,'id="Vignette" fill="url(#Vig)"'),' clip-path="url(#CD)"');G('Dial_Edge_Beads',edge)
    dc='#A99A7C' if aod else IV
    G('Date',text('Date_Value','MON 23','Jost-Medium',26,cx,Y['date'],dc,3.4)+('' if aod else ''.join(f'<path d="M{cx+s*74-4:.1f} {Y["date"]-9}l4 -4l4 4l-4 4z" fill="#E2BF6E"/>' for s in(-1,1))))
    tp=outline('10:08','CormorantGaramond-Bold',Y['ts'],cx,Y['time'],1)
    TEXT.append(dict(name='Time_Live_Text',text='10:08',font='CormorantGaramond-Bold',size=Y['ts'],x=cx-width('10:08','CormorantGaramond-Bold',Y['ts'],1)/2,y=Y['time'],fill='#F0CB78',track=1,hidden=True,lining=True))
    G('Time',f'<path id="Time_10_08" d="{tp}" fill="#C39A4C"/>' if aod else f'<path id="Time_Shadow" d="{tp}" transform="translate(0 3.4)" fill="#0C0107" opacity=".72"/><path id="Time_Edge" d="{tp}" transform="translate(0 1)" fill="#7A4A12"/><path id="Time_10_08" d="{tp}" fill="url(#Gold)"/>')
    G('Steps_Progress',join(W,Y['x0'],Y['x1'],Y['join'],20,fr,aod),' clip-path="url(#CD)"')
    def item(nm,ic,iw,val,x,y,c,tc,gap=10):
        w=iw+gap+width(val,'Jost-Medium',28);x0=x-w/2
        pill=f'<rect id="{nm}_Highlight" x="{x0-14:.1f}" y="{y-32}" width="{w+28:.1f}" height="44" rx="22" fill="#14020F" fill-opacity=".55" stroke="#F0CB78" stroke-width="1.6"/>' if goal else ''
        G(nm,pill+ic(x0,y-24,c)+text(nm+'_Value',val,'Jost-Medium',28,x0+iw+gap,y,tc,0,'start'))
    if aod:item('Steps',steps,28,'6,842',cx,Y['row'],'#8C7A55',dc)
    else:
        item('Steps',steps,28,f'{st_:,}',Y['sx'],Y['row'],'#E9BE63',IV);item('Heart_Rate',heart,28,'72',Y['hx'],Y['row'],'#F08A9E',IV);item('Battery',lambda x,y,c:batt(x,y+1,c,.82),39,'82%',cx,Y['bat'],DIM,IV)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{d}<g id="{st}" clip-path="url(#CS)">{"".join(o)}</g></svg>'
ST=[('Active',466,466,None),('AOD',466,466,None),('Interactive',466,466,None),('Active_390x450',390,450,78)]
if __name__=='__main__':
    T={}
    for n,W,H,rx in ST:
        s=n.split('_')[0]
        open(f'{S}/svg/{n}.svg','w',encoding='utf8').write(face(W,H,rx,s,False));open(f'{S}/svg/{n}_live.svg','w',encoding='utf8').write(face(W,H,rx,s,True));T[n]=TEXT
    json.dump(T,open(f'{S}/svg/text.json','w'))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome');pg=b.new_page(viewport={'width':1000,'height':1000},device_scale_factor=2)
        pg.set_content('<body style="margin:0;background:#777;display:grid;grid-template-columns:500px 500px;gap:0">'+''.join(open(f'{S}/svg/{n}.svg',encoding='utf8').read().replace('id="','id="'+n).replace('url(#','url(#'+n) for n,*_ in ST)+'</body>');pg.screenshot(path=f'{S}/prev.png');b.close()
