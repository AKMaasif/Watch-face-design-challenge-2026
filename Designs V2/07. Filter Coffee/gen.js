// Filter Coffee. Steel tumbler in its dabarah; the coffee level is today's hydration. All editable vectors + live type.
const F2=n=>+(+n).toFixed(2);
function COFFEE(o,MW){const{W,H,L}=o,cx=W/2,cy=H/2,rd=W==H,aod=o.mode=='aod',it=o.mode=='int',G=[],D=[],texts=[],FD='Caprasimo',FB='Hind Madurai';
const tx=(host,name,s,size,x,y,col,a='middle',x2={})=>texts.push({host,name,s,size,fam:FB,wt:700,x,y,col,a,tr:0,...x2});
const lin=(id,x1,y1,x2,y2,st)=>{D.push(`<linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="${F2(x1)}" y1="${F2(y1)}" x2="${F2(x2)}" y2="${F2(y2)}">${st.map(([p,c,op])=>`<stop offset="${p}" stop-color="${c}"${op!=null?` stop-opacity="${op}"`:''}/>`).join('')}</linearGradient>`);return`url(#${id})`};
const rad=(id,x,y,r,st)=>{D.push(`<radialGradient id="${id}" gradientUnits="userSpaceOnUse" cx="${x}" cy="${y}" r="${F2(r)}">${st.map(([p,c,op])=>`<stop offset="${p}" stop-color="${c}"${op!=null?` stop-opacity="${op}"`:''}/>`).join('')}</radialGradient>`);return`url(#${id})`};
const STEEL=[[0,'#59636B'],[.1,'#AEB9C0'],[.22,'#F7FAFB'],[.32,'#DDE4E8'],[.5,'#A9B4BB'],[.62,'#78838B'],[.74,'#B9C3C9'],[.86,'#EEF3F5'],[.94,'#A3AEB5'],[1,'#4C555C']];
const shape=(id,i,fill,extra='')=>rd?`<circle id="${id}" cx="${cx}" cy="${cy}" r="${F2(cx-i)}" fill="${fill}" ${extra}/>`:`<rect id="${id}" x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" rx="${F2(Math.max(78-i*.8,10))}" fill="${fill}" ${extra}/>`;
const mix=(a,b,t)=>'#'+[1,3,5].map(k=>Math.round(parseInt(a.slice(k,k+2),16)*(1-t)+parseInt(b.slice(k,k+2),16)*t).toString(16).padStart(2,'0')).join('');
// ---- steel rim: conic brushed steel built from wedges, rolled lips and 12 hour rivets
const RI=24;
if(aod){G.push(`<g id="BG_AOD_Black"><rect id="AOD_Black" width="${W}" height="${H}" fill="#000000"/></g>`);}
else{
 let w='';const N=120,R=Math.hypot(W,H)/2;for(let k=0;k<N;k++){const a=k/N*2*Math.PI,b=(k+1.06)/N*2*Math.PI,q=(k+.5)/N*2*Math.PI;const v=.5+.30*Math.cos(2*q-1.9)+.17*Math.cos(4*q+.6)+.05*Math.cos(7*q);const c=v<.5?mix('#5C666E','#AEB8BE',v*2):mix('#AEB8BE','#FBFDFE',Math.min(1,(v-.5)*2));w+=`<path id="Wedge_${k+1}" d="M${cx} ${cy}L${F2(cx+R*Math.sin(a))} ${F2(cy-R*Math.cos(a))}L${F2(cx+R*Math.sin(b))} ${F2(cy-R*Math.cos(b))}Z" fill="${c}"/>`}
 let br='';for(let k=0;k<6;k++)br+=shape('Brush_'+(k+1),5.5+k*2.7,'none',`stroke="${k%2?'#FFFFFF':'#5A646B'}" stroke-opacity="${k%2?.35:.22}" stroke-width="0.800"`);
 const pts=[];if(rd)for(let k=0;k<12;k++)pts.push([cx+221*Math.sin(k*Math.PI/6),cy-221*Math.cos(k*Math.PI/6)]);else pts.push([cx,12],[cx,H-12],[12,cy],[W-12,cy],[cx-84,12],[cx+84,12],[cx-84,H-12],[cx+84,H-12],[12,cy-104],[12,cy+104],[W-12,cy-104],[W-12,cy+104]);
 const rv=pts.map(([x,y],i)=>{const m=rd?i%3==0:i<4;return`<g id="Rivet_${i+1}"><circle id="Rivet_Seat" cx="${F2(x)}" cy="${F2(y+.8)}" r="${m?5.6:4.3}" fill="#3E474E"/><circle id="Rivet_Dome" cx="${F2(x)}" cy="${F2(y)}" r="${m?4.8:3.6}" fill="${m?'#E7B765':'#D7DEE2'}"/><circle id="Rivet_Glint" cx="${F2(x-1.3)}" cy="${F2(y-1.4)}" r="${m?1.7:1.2}" fill="#FFFFFF"/></g>`}).join('');
 G.push(`<g id="Bezel_BrushedSteelRim"><g id="Rim_ConicSteel">${w}</g><g id="Rim_BrushLines">${br}</g>${shape('Rim_OuterLip',1.6,'none','stroke="#39424A" stroke-width="3.200"')}${shape('Rim_OuterHighlight',3.8,'none','stroke="#FFFFFF" stroke-opacity="0.750" stroke-width="1.200"')}<g id="Rim_Rivets">${rv}</g>${shape('Rim_InnerHighlight',RI-3.2,'none','stroke="#FFFFFF" stroke-opacity="0.850" stroke-width="1.400"')}${shape('Rim_InnerLip',RI-.6,'none','stroke="#333B41" stroke-width="4"')}</g>`);
 const rr=Math.max(W,H)/2-RI;
 G.push(`<g id="BG_CoffeeDial">${shape('Dial_Roast',RI+1,rad('Grad_Dial',cx,L.ty-30,rr*1.5,[[0,'#7A4523'],[.34,'#54290F'],[.72,'#2E1407'],[1,'#180802']]))}<ellipse id="Dial_TumblerGlow" cx="${cx}" cy="${L.tb-60}" rx="150" ry="118" fill="${rad('Grad_Glow',cx,L.tb-60,150,[[0,'#D9833B',.5],[.5,'#A8541E',.2],[1,'#A8541E',0]])}"/>${shape('Dial_BrassRing',RI+7,'none','stroke="#C8913F" stroke-opacity="0.700" stroke-width="1.600"')}${shape('Dial_EdgeShadow',RI+3,'none','stroke="#0D0401" stroke-opacity="0.550" stroke-width="5"')}</g>`);
}
if(aod){let s='';if(rd)for(let k=0;k<12;k++)s+=`<circle id="Rivet_${k+1}" cx="${F2(cx+221*Math.sin(k*Math.PI/6))}" cy="${F2(cy-221*Math.cos(k*Math.PI/6))}" r="${k%3?2.6:4}" fill="${k%3?'#7E8990':'#B88A45'}"/>`;G.push(`<g id="Bezel_BrushedSteelRim">${shape('Rim_OuterLine',3,'none','stroke="#59636A" stroke-width="1.800"')}${shape('Rim_InnerLine',RI,'none','stroke="#59636A" stroke-width="1.800"')}<g id="Rim_Rivets">${s}</g></g>`)}
// ---- tumbler + dabarah (hero, centred)
const tt=L.tt,tb=L.tb,s=(tb-tt)/124; // tumbler top / base
const hw=y=>(y-tt)/(tb-tt)*-10*s+43*s; // half width
const ww=y=>hw(y)-9*s, wt=tt+17*s, wb=tb-6*s; // cut-away window
const lv=o.gl/8, fy=it?wt:wb-(wb-wt)*(.06+.84*lv); // froth top
const bw=86*s,by=tb-18*s,bb=tb+32*s; // dabarah
const bowl=`M${F2(cx-bw)} ${F2(by)}C${F2(cx-bw+3*s)} ${F2(by+32*s)} ${F2(cx-bw*.62)} ${F2(bb)} ${F2(cx-bw*.46)} ${F2(bb)}H${F2(cx+bw*.46)}C${F2(cx+bw*.62)} ${F2(bb)} ${F2(cx+bw-3*s)} ${F2(by+32*s)} ${F2(cx+bw)} ${F2(by)}C${F2(cx+bw*.5)} ${F2(by+11*s)} ${F2(cx-bw*.5)} ${F2(by+11*s)} ${F2(cx-bw)} ${F2(by)}Z`;
const trap=(y0,y1)=>`M${F2(cx-ww(y0))} ${F2(y0)}L${F2(cx+ww(y0))} ${F2(y0)}L${F2(cx+ww(y1))} ${F2(y1)}L${F2(cx-ww(y1))} ${F2(y1)}Z`;
const body=`M${F2(cx-hw(tt))} ${F2(tt)}L${F2(cx+hw(tt))} ${F2(tt)}L${F2(cx+hw(tb))} ${F2(tb)}L${F2(cx-hw(tb))} ${F2(tb)}Z`;
if(aod){const ln='#8B969D',sw='stroke-width="2.200" stroke-linejoin="round" stroke-linecap="round" fill="none"';
 G.push(`<g id="Complication_Hydration_Tumbler"><path id="Hydration_Coffee" d="${trap(fy+10*s,by+2*s)}" fill="#5A2E13"/><path id="Hydration_FrothLine" d="M${F2(cx-ww(fy))} ${F2(fy+6*s)}H${F2(cx+ww(fy))}" stroke="#C9AE7C" stroke-width="4" stroke-linecap="round" fill="none"/><path id="Tumbler_Outline" d="M${F2(cx-hw(by))} ${F2(by+4*s)}L${F2(cx-hw(tt))} ${F2(tt)}M${F2(cx+hw(tt))} ${F2(tt)}L${F2(cx+hw(by))} ${F2(by+4*s)}" stroke="${ln}" ${sw}/><ellipse id="Tumbler_Lip" cx="${cx}" cy="${F2(tt)}" rx="${F2(hw(tt)+2)}" ry="${F2(6.5*s)}" fill="none" stroke="${ln}" stroke-width="2.200"/><path id="Dabarah_Outline" d="${bowl}" stroke="${ln}" ${sw}/></g>`)}
else{
 const LS=(id,h)=>lin(id,cx-h,0,cx+h,0,STEEL);
 const bub=[[-.74,.42,2.2],[-.5,.66,1.6],[-.28,.36,2.8],[-.04,.64,1.9],[.18,.38,2.3],[.42,.62,2.9],[.64,.36,1.7],[.8,.64,2]].map(([u,v,r],i)=>`<circle id="Bubble_${i+1}" cx="${F2(cx+u*ww(fy))}" cy="${F2(fy+v*15*s)}" r="${F2(r*s)}" fill="#FFFAEC" fill-opacity="0.900"/>`).join('');
 let tk='';for(let k=1;k<8;k++){const y=wb-(wb-wt)*(.06+.84*k/8);if(y<by-2)tk+=`<path id="Tick_${k}" d="M${F2(cx+ww(y)-(k%4?8:13)*s)} ${F2(y)}H${F2(cx+ww(y)-1)}" stroke="#FFFFFF" stroke-opacity="0.850" stroke-width="2" fill="none"/>`}
 const steam=it?'':`<g id="Deco_Steam">${[[-18,0],[0,-5],[18,0]].map(([dx,dy],i)=>{const x=cx+dx*s,y=tt-13*s+dy;return`<path id="Steam_${i+1}" d="M${F2(x)} ${F2(y)}c${F2(-7*s)} ${F2(-6*s)} ${F2(7*s)} ${F2(-11*s)} 0 ${F2(-18*s)}" fill="none" stroke="#FFE7BF" stroke-opacity="0.700" stroke-width="3.200" stroke-linecap="round"/>`}).join('')}</g>`;
 G.push(`<g id="Complication_Hydration_Tumbler"><ellipse id="Dabarah_Shadow" cx="${cx}" cy="${F2(bb+1)}" rx="${F2(bw*.82)}" ry="${F2(8*s)}" fill="#0A0300" fill-opacity="0.600"/>
 <ellipse id="Dabarah_BackRim" cx="${cx}" cy="${F2(by)}" rx="${F2(bw)}" ry="${F2(10*s)}" fill="${lin('Grad_BackRim',0,by-10*s,0,by+10*s,[[0,'#8D989F'],[1,'#39424A']])}"/>${steam}
 <g id="Tumbler"><path id="Tumbler_SteelBody" d="${body}" fill="${LS('Grad_Tumbler',43*s)}"/><path id="Tumbler_Window" d="${trap(wt,wb)}" fill="${lin('Grad_Window',0,wt,0,wb,[[0,'#1C1512'],[1,'#362620']])}"/>
 <path id="Hydration_Coffee" d="${trap(fy+12*s,wb)}" fill="${lin('Grad_Coffee',0,fy,0,wb,[[0,'#C06E30'],[.4,'#8E4617'],[1,'#4B1F08']])}"/><path id="Hydration_CoffeeSheen" d="M${F2(cx-ww(fy)+6*s)} ${F2(fy+18*s)}L${F2(cx-ww(fy)+14*s)} ${F2(fy+18*s)}L${F2(cx-ww(wb)+12*s)} ${F2(wb)}L${F2(cx-ww(wb)+6*s)} ${F2(wb)}Z" fill="#FFD9A0" fill-opacity="0.220"/><path id="Hydration_Froth" d="${trap(fy,fy+15*s)}" fill="${lin('Grad_Froth',0,fy,0,fy+15*s,[[0,'#FFF3D6'],[1,'#E8C58C']])}"/><g id="Hydration_Bubbles">${bub}</g><g id="Hydration_GlassTicks">${tk}</g>
 <path id="Tumbler_WindowFrame" d="${trap(wt,wb)}" fill="none" stroke="#4C555C" stroke-width="2"/>
 <ellipse id="Tumbler_Lip" cx="${cx}" cy="${F2(tt)}" rx="${F2(hw(tt)+3*s)}" ry="${F2(8*s)}" fill="${LS('Grad_Lip',46*s)}"/><ellipse id="Tumbler_LipEdge" cx="${cx}" cy="${F2(tt)}" rx="${F2(hw(tt)+3*s)}" ry="${F2(8*s)}" fill="none" stroke="#FFFFFF" stroke-opacity="0.900" stroke-width="1.400"/><ellipse id="Tumbler_Mouth" cx="${cx}" cy="${F2(tt+.8*s)}" rx="${F2(hw(tt)-2*s)}" ry="${F2(5.200*s)}" fill="${it?'#F3DBA8':'#2A211D'}"/></g>
 <g id="Dabarah"><path id="Dabarah_Bowl" d="${bowl}" fill="${LS('Grad_Dabarah',bw)}"/><path id="Dabarah_Rim" d="M${F2(cx-bw)} ${F2(by)}C${F2(cx-bw*.5)} ${F2(by+11*s)} ${F2(cx+bw*.5)} ${F2(by+11*s)} ${F2(cx+bw)} ${F2(by)}" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/><path id="Dabarah_RimShade" d="M${F2(cx-bw+2*s)} ${F2(by+4.500*s)}C${F2(cx-bw*.5)} ${F2(by+14*s)} ${F2(cx+bw*.5)} ${F2(by+14*s)} ${F2(cx+bw-2*s)} ${F2(by+4.500*s)}" fill="none" stroke="#4A535A" stroke-opacity="0.600" stroke-width="1.600"/><rect id="Dabarah_Plate" x="${F2(cx-32)}" y="${F2(by+11.500*s)}" width="64" height="${F2(31*s)}" rx="${F2(15.500*s)}" fill="#2B1206"/><rect id="Dabarah_PlateEdge" x="${F2(cx-32)}" y="${F2(by+11.500*s)}" width="64" height="${F2(31*s)}" rx="${F2(15.500*s)}" fill="none" stroke="#D9A24F" stroke-width="1.800"/></g></g>`);
 if(it){ // froth dome + meter-coffee pour
  const e=hw(tt)+5*s,y=tt+3*s;
  const drip=`M${F2(cx-e)} ${F2(y)}C${F2(cx-e-3*s)} ${F2(y-9*s)} ${F2(cx-e+9*s)} ${F2(y-15*s)} ${F2(cx-e+17*s)} ${F2(y-12*s)}C${F2(cx-18*s)} ${F2(y-24*s)} ${F2(cx-2*s)} ${F2(y-23*s)} ${F2(cx+5*s)} ${F2(y-17*s)}C${F2(cx+16*s)} ${F2(y-25*s)} ${F2(cx+32*s)} ${F2(y-18*s)} ${F2(cx+34*s)} ${F2(y-10*s)}C${F2(cx+e-2*s)} ${F2(y-11*s)} ${F2(cx+e+3*s)} ${F2(y-4*s)} ${F2(cx+e)} ${F2(y+2*s)}V${F2(y+24*s)}a${F2(5*s)} ${F2(5*s)} 0 0 1 ${F2(-10*s)} 0V${F2(y+11*s)}C${F2(cx+26*s)} ${F2(y+9*s)} ${F2(cx-18*s)} ${F2(y+10*s)} ${F2(cx-e+20*s)} ${F2(y+9*s)}V${F2(y+36*s)}a${F2(5*s)} ${F2(5*s)} 0 0 1 ${F2(-10*s)} 0V${F2(y+14*s)}C${F2(cx-e+4*s)} ${F2(y+12*s)} ${F2(cx-e)} ${F2(y+8*s)} ${F2(cx-e)} ${F2(y)}Z`;
  const px=cx-112*s,py=tt-32*s; // pouring tumbler
  const st=`M${F2(px+28*s)} ${F2(py+6*s)}C${F2(px+58*s)} ${F2(py-16*s)} ${F2(cx-10*s)} ${F2(tt-26*s)} ${F2(cx-6*s)} ${F2(tt-8*s)}`;
  G.push(`<g id="Goal_MeterCoffeePour"><path id="Pour_Stream" d="${st}" fill="none" stroke="#A8571F" stroke-width="${F2(8*s)}" stroke-linecap="round"/><path id="Pour_Highlight" d="${st}" fill="none" stroke="#F0B878" stroke-width="${F2(2.600*s)}" stroke-linecap="round"/><g id="Pour_Tumbler" transform="translate(${F2(px)} ${F2(py)}) rotate(84) scale(${F2(s)})"><path id="PourTumbler_Body" d="M-19 -25L19 -25L14 25L-14 25Z" fill="url(#Grad_Pour)"/><ellipse id="PourTumbler_Mouth" cx="0" cy="-25" rx="20" ry="5" fill="#5A2E13"/><ellipse id="PourTumbler_Lip" cx="0" cy="-25" rx="20" ry="5" fill="none" stroke="#FFFFFF" stroke-width="2"/></g></g><g id="Goal_FrothOverflow"><path id="Froth_Dome" d="${drip}" fill="${lin('Grad_Dome',0,y-24*s,0,y+36*s,[[0,'#FFF8E6'],[.5,'#F5DFB4'],[1,'#E2BD82']])}"/><circle id="Froth_Bubble_1" cx="${F2(cx-16*s)}" cy="${F2(y-9*s)}" r="${F2(3*s)}" fill="#FFFFFF"/><circle id="Froth_Bubble_2" cx="${F2(cx+12*s)}" cy="${F2(y-8*s)}" r="${F2(2.400*s)}" fill="#FFFFFF"/><circle id="Froth_Bubble_3" cx="${F2(cx+27*s)}" cy="${F2(y-3*s)}" r="${F2(3*s)}" fill="#FFFFFF"/></g>`);
  D.push(`<linearGradient id="Grad_Pour" gradientUnits="userSpaceOnUse" x1="-19" y1="0" x2="19" y2="0">${STEEL.map(([p,c])=>`<stop offset="${p}" stop-color="${c}"/>`).join('')}</linearGradient>`)}
}
// ---- type
const CR='#FFEFCB',SI='#DFE6EA',dm='#A89A7C';
texts.push({host:'',name:'Time_Digital',s:'10:08',size:L.ts,fam:FD,wt:400,x:cx+(L.tx||0),y:L.ty,col:aod?'#D8C79E':CR,a:'middle',tr:L.ttr||0,shadow:!aod,grad:!aod,line:aod?2.4:0});
tx('','Date_DayDate_Value','MON 23',L.ds||28,aod?cx:L.dx,L.dy,aod?dm:SI,aod?'middle':'start',{tr:1});
const ds=L.ds||28,dw=MW('MON 23',ds,FB,1,700),pw=MW('82%',ds,FB,0,700);
if(!aod){const t=dw+24+42+8+pw,x0=cx-t/2,bx=x0+dw+24,yy=L.dy-ds*.35;texts[texts.length-1].x=x0;
 G.push(`<g id="Complication_Battery"><g id="Icon_Battery_Cell"><rect id="Battery_Case" x="${F2(bx+1.200)}" y="${F2(yy-12.500)}" width="34" height="25" rx="7" fill="none" stroke="${SI}" stroke-width="2.400"/><path id="Battery_Cap" d="M${F2(bx+38.500)} ${F2(yy-4)}V${F2(yy+4)}" stroke="${SI}" stroke-width="3.200" stroke-linecap="round" fill="none"/><rect id="Battery_Level" x="${F2(bx+5)}" y="${F2(yy-8.700)}" width="21.700" height="17.400" rx="3.600" fill="#E7B765"/></g></g>`);tx('Complication_Battery','Battery_Value','82%',ds,bx+50,L.dy,SI,'start')}
if(aod)tx('Complication_Hydration_Tumbler','Hydration_Value','5/8',26,cx,by+36*s,'#C9AE7C');
else tx('Complication_Hydration_Tumbler','Hydration_Value',o.gl+'/8',27,cx,by+27*s+9.4,CR);
const sv=o.steps.toLocaleString('en-US');
const iy=L.iy,vy=iy+50,xl=L.xl,xr=W-L.xl;
const foot=(x,y,k,c)=>`<path id="Icon_Steps_Shape" d="${'M7.2 1C10.2 1 11.6 4.2 11.4 8.2C11.2 11.4 10.2 13.6 7.4 13.6C4.4 13.6 3.2 11.4 3.2 8.2C3.2 4.4 4.4 1 7.2 1ZM4.2 15.6H10.6C10.8 18.6 9.6 20.6 7.4 20.6C5.2 20.6 4 18.6 4.2 15.6ZM21.8 6.4C24.8 6.4 26 9.8 25.8 13.6C25.6 16.8 24.6 19 21.6 19C18.8 19 17.8 16.8 17.6 13.6C17.4 9.6 18.8 6.4 21.8 6.4ZM18.4 21H24.8C25 24 23.8 26 21.6 26C19.4 26 18.2 24 18.4 21Z'.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(x+(a-14.5)*k)} ${F2(y+(b-13.5)*k)}`).replace(/H([\d.]+)/g,(_,a)=>`H${F2(x+(a-14.5)*k)}`)}" fill="${c}"/>`;
const HT='M13 24C11.6 22.7 1 15.8 1 8.2C1 4 4 1 7.6 1C10 1 11.9 2.3 13 4.3C14.1 2.3 16 1 18.4 1C22 1 25 4 25 8.2C25 15.8 14.4 22.7 13 24Z',PL='M2 11.6L8.6 11.6L10.6 7.4L13.4 15.4L15.6 10.2L24 10.2';
const tr=(d,x,y,k)=>d.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(x+(a-13)*k)} ${F2(y+(b-12.5)*k)}`);
const chip=(id,x)=>it?`<rect id="${id}" x="${F2(x-L.cw/2)}" y="${iy-24}" width="${L.cw}" height="86" rx="26" fill="#1A0802" fill-opacity="0.550" stroke="#E7B765" stroke-width="2"/>`:'';
if(aod){G.push(`<g id="Complication_Steps"><g id="Icon_Steps_Footprints">${foot(xl,iy,1.25,dm)}</g></g>`);tx('Complication_Steps','Steps_Value',sv,28,xl,vy,dm)}
else{G.push(`<g id="Complication_Steps">${chip('Steps_Chip',xl)}<g id="Icon_Steps_Footprints">${foot(xl,iy,1.3,'#E7B765')}</g></g>`);tx('Complication_Steps','Steps_Value',sv,it?26:30,xl,vy,CR);
 G.push(`<g id="Complication_HeartRate">${chip('HeartRate_Chip',xr)}<g id="Icon_HeartRate_Heart"><path id="Heart_Shape" d="${tr(HT,xr,iy,1.3)}" fill="#F0654A"/><path id="Heart_Pulse" d="${tr(PL,xr,iy,1.3)}" fill="none" stroke="#3A0D04" stroke-width="2.200" stroke-linejoin="round" stroke-linecap="round"/></g></g>`);tx('Complication_HeartRate','HeartRate_Value','72',30,xr,vy,CR);
 if(it){const w=MW('FULL!',26,FB,1,700)+34,x=L.fx,y=L.fy;G.push(`<g id="Goal_FullBadge"><rect id="FullBadge_Pill" x="${F2(x-w/2)}" y="${y-19}" width="${F2(w)}" height="38" rx="19" fill="#FFEFCB"/></g>`);tx('Goal_FullBadge','FullBadge_Label','FULL!',26,x,y+9,'#4B1F08','middle',{tr:1})}}
return{W,H,name:o.name,texts,svg:`<defs>${D.join('')}</defs><g id="${o.name}">${G.join('')}</g>`}}
const RL={ts:128,ty:200,tx:1,dy:96,dx:0,tt:258,tb:374,iy:280,xl:104,cw:96};
const RD={W:466,H:466,steps:6842,gl:5};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},
{...RD,mode:'aod',name:'Always-On / Ambient State',L:{...RL}},
{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,gl:8,L:{...RL,ts:108,ty:184,dy:92,tt:266,fx:336,fy:228,iy:297,xl:113}},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,gl:5,L:{...RL,ts:106,ty:182,dy:86,ds:27,tt:248,tb:364,iy:276,xl:80}}];
if(typeof module!=='undefined')module.exports={COFFEE,SPECS};
