// Block Print. Hand-stamped cotton: 20 lotus impressions print across two borders as steps build. Editable vectors + live type.
const F2=n=>+(+n).toFixed(2);
const NAT='#F6EFE0',IND='#1F3580',MAD='#BE3A26',INDL='#8FA0DA',MADL='#D77B66';
const ci=(x,y,r)=>`M${F2(x+r)} ${F2(y)}A${r} ${r} 0 1 1 ${F2(x-r)} ${F2(y)}A${r} ${r} 0 1 1 ${F2(x+r)} ${F2(y)}Z`;
const pol=(n,r,o=0)=>[...Array(n)].map((_,k)=>{const a=(k+o)*2*Math.PI/n;return[r*Math.sin(a),-r*Math.cos(a),a]});
const petal=(a,r0,r1,w)=>{const s=Math.sin(a),c=-Math.cos(a),px=-c,py=s,q=(t,k)=>`${F2(s*t+px*k)} ${F2(c*t+py*k)}`;const m=(r0+r1)/2;return`M${q(r0,0)}C${q(r0+(m-r0)*.4,w)} ${q(m+(r1-m)*.5,w)} ${q(r1,0)}C${q(m+(r1-m)*.5,-w)} ${q(r0+(m-r0)*.4,-w)} ${q(r0,0)}Z`};
// motifs on a 100-unit tile: [role, path] role a=outline ink, b=fill ink, n=reserved cotton
const MOTIF={
lotus:[['a','M0 14C-20 12 -46 -2 -48 -27C-28 -26 -10 -10 0 14Z'],['a','M0 14C20 12 46 -2 48 -27C28 -26 10 -10 0 14Z'],['b','M0 14C-18 2 -33 -20 -27 -42C-12 -33 -2 -12 0 14Z'],['b','M0 14C18 2 33 -20 27 -42C12 -33 2 -12 0 14Z'],['a','M0 14C-14 -2 -15 -30 0 -50C15 -30 14 -2 0 14Z'],['n','M0 2C-5 -8 -5 -22 0 -32C5 -22 5 -8 0 2Z'],['a','M-30 14Q0 33 30 14Q24 30 4 29V48H-4V29Q-24 30 -30 14Z'],['b','M-5 45C-12 33 -27 31 -35 38C-28 48 -14 50 -5 45Z'],['b','M5 45C12 33 27 31 35 38C28 48 14 50 5 45Z']],
keri:[['a','M-4 50C-32 50 -44 28 -36 6C-28 -16 -2 -20 4 -36C6 -44 14 -51 26 -50C40 -49 47 -38 43 -28C40 -20 30 -19 27 -26C25 -32 31 -36 34 -32C33 -39 23 -39 22 -30C21 -20 34 -8 34 14C34 36 18 50 -4 50Z'],['n','M-4 42C-25 42 -34 26 -28 10C-21 -8 2 -10 11 -20C16 -8 27 -2 27 14C27 32 14 42 -4 42Z'],...pol(6,13).map(([x,y])=>['b',ci(-2+x,18+y,6.5)]),['a',ci(-2,18,5)],['b',ci(10,-6,3.6)],...[[-44,-6],[-34,-20],[-20,-28],[-8,-38]].map(([x,y])=>['b',ci(x,y,3.8)])],
genda:[...pol(10,33).map(([x,y])=>['a',ci(x,y,13)]),...pol(8,18,.5).map(([x,y])=>['n',ci(x,y,9.5)]),...pol(8,18,.5).map(([x,y])=>['b',ci(x,y,7.5)]),['a',ci(0,0,10)],['n',ci(0,0,4)]],
neem:[['a','M-46 46C-20 30 14 2 44 -46L48 -42C20 6 -14 36 -42 50Z'],...[[-26,30],[-6,14],[14,-6],[30,-28]].flatMap(([x,y])=>[['a',`M${x} ${y}C${x-6} ${y-18} ${x-10} ${y-28} ${x-24} ${y-32}C${x-26} ${y-16} ${x-16} ${y-2} ${x} ${y}Z`],['b',`M${x} ${y}C${x+18} ${y-2} ${x+26} ${y+6} ${x+28} ${y+20}C${x+14} ${y+20} ${x+2} ${y+12} ${x} ${y}Z`]])],
anar:[['a','M0 -22C34 -24 46 0 40 22C34 42 16 50 0 50C-16 50 -34 42 -40 22C-46 0 -34 -24 0 -22Z'],['a','M-12 -20L-22 -50L-8 -38L0 -52L8 -38L22 -50L12 -20Z'],['n','M0 -12C24 -13 34 4 30 20C25 36 12 41 0 41C-12 41 -25 36 -30 20C-34 4 -24 -13 0 -12Z'],...[[0,14],[-15,4],[15,4],[-15,24],[15,24],[0,-4],[0,32]].map(([x,y])=>['b',ci(x,y,6.5)])],
tara:[...pol(8,0).map(p=>['a',petal(p[2],12,50,9)]),...pol(8,0,.5).map(p=>['b',petal(p[2],14,36,6)]),['a',ci(0,0,13)],['n',ci(0,0,8)],['b',ci(0,0,5)]],
surya:[...pol(16,0).map(p=>['a',petal(p[2],28,50,5)]),['a',ci(0,0,28)],['n',ci(0,0,23)],...pol(8,0).map(p=>['b',petal(p[2],5,21,6)]),['a',ci(0,0,6)]]};
const DAYS={MON:['lotus','#1F3580','#BE3A26'],TUE:['keri','#BE3A26','#231F1C'],WED:['genda','#1F3580','#D9981B'],THU:['neem','#3E3A36','#1F3580'],FRI:['anar','#A5302A','#4F7A3A'],SAT:['tara','#231F1C','#BE3A26'],SUN:['surya','#1F3580','#D9981B']};
const motif=(m,a,b,n)=>['a','b','n'].length&&MOTIF[m].map(([r,d],i)=>`<path id="${m}_${r=='a'?'OutlineInk':r=='b'?'FillInk':'Reserve'}_${i+1}" d="${d}" fill="${r=='a'?a:r=='b'?b:n}"/>`).join('');
function BLOCK(o,MW){const{W,H,L}=o,cx=W/2,cy=H/2,rd=W==H,aod=o.mode=='aod',it=o.mode=='int',G=[],D=[],texts=[],FD='Alfa Slab One',FB='Eczar';
let seed=21;const R=(a,b)=>{seed=(seed*16807)%2147483647;return a+(b-a)*seed/2147483647};
const tx=(host,name,s,size,x,y,col,a='middle',x2={})=>texts.push({host,name,s,size,fam:FB,wt:700,x,y,col,a,tr:0,...x2});
const shape=(id,i,fill,ex='')=>rd?`<circle id="${id}" cx="${cx}" cy="${cy}" r="${F2(cx-i)}" fill="${fill}" ${ex}/>`:`<rect id="${id}" x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" rx="${F2(Math.max(78-i*.9,10))}" fill="${fill}" ${ex}/>`;
// perimeter sampler for the border
const per=(i,n,off)=>{if(rd)return[...Array(n)].map((_,k)=>{const a=(k+off)*2*Math.PI/n;return[cx+(cx-i)*Math.sin(a),cy-(cy-i)*Math.cos(a),a*180/Math.PI]});
 const r=78-i*.9,w=W-2*i,h=H-2*i,sx=w-2*r,sy=h-2*r,q=Math.PI*r/2,T=2*sx+2*sy+4*q;const at=s=>{s=((s%T)+T)%T;const segs=[[sx/2,u=>[cx+u,i,0]],[q,u=>{const a=u/r;return[W-i-r+r*Math.sin(a),i+r-r*Math.cos(a),a*180/Math.PI]}],[sy,u=>[W-i,i+r+u,90]],[q,u=>{const a=u/r;return[W-i-r+r*Math.cos(a),H-i-r+r*Math.sin(a),90+a*180/Math.PI]}],[sx,u=>[W-i-r-u,H-i,180]],[q,u=>{const a=u/r;return[i+r-r*Math.sin(a),H-i-r+r*Math.cos(a),180+a*180/Math.PI]}],[sy,u=>[i,H-i-r-u,270]],[q,u=>{const a=u/r;return[i+r-r*Math.cos(a),i+r-r*Math.sin(a),270+a*180/Math.PI]}],[sx/2+1,u=>[i+r+u,i,0]]];for(const[l,f]of segs){if(s<=l)return f(s);s-=l}};
 return[...Array(n)].map((_,k)=>at((k+off)*T/n))};
const at=(id,x,y,s,rot,inner)=>`<g id="${id}" transform="translate(${F2(x)} ${F2(y)}) rotate(${F2(rot)}) scale(${F2(s*1000)/1000})">${inner}</g>`;
const outl=(m,c,w)=>MOTIF[m].filter(q=>q[0]!='n').map(([r,d],i)=>`<path id="${m}_Line_${i+1}" d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linejoin="round"/>`).join('');
const M=DAYS[o.day||'MON'];
if(aod){G.push(`<g id="BG_AOD_Black"><rect id="AOD_Black" width="${W}" height="${H}" fill="#000000"/></g>`);
 G.push(`<g id="Bezel_PrintedBorderBand">${shape('Border_MadderLine',12,'none','stroke="#8A3B2E" stroke-width="1.800"')}${shape('Border_IndigoLine',27,'none','stroke="#4A5A96" stroke-width="1.800"')}<g id="Border_ReserveDots">${per(19.5,24,.5).map(([x,y],i)=>`<circle id="Dot_${i+1}" cx="${F2(x)}" cy="${F2(y)}" r="1.800" fill="#6676B4"/>`).join('')}</g></g>`)}
else{
 let wv='';for(let y=3;y<H;y+=5)wv+=`M0 ${y}H${W}`;for(let x=3;x<W;x+=5)wv+=`M${x} 0V${H}`;
 let sl='';for(let i=0;i<46;i++){const x=R(0,W),y=R(0,H),h=i%2;sl+=`M${F2(x)} ${F2(y)}${h?'h':'v'}${F2(R(5,14))}`}
 D.push(`<radialGradient id="Grad_Cotton" gradientUnits="userSpaceOnUse" cx="${cx}" cy="${cy-30}" r="${F2(H*.56)}"><stop offset="0" stop-color="#FBF6EA"/><stop offset=".6" stop-color="#F6EFE0"/><stop offset="1" stop-color="#E9DCC3"/></radialGradient>`);
 G.push(`<g id="BG_NaturalCotton"><rect id="Cotton_Ground" width="${W}" height="${H}" fill="url(#Grad_Cotton)"/><path id="Cotton_Weave" d="${wv}" stroke="#D9C9A8" stroke-opacity="0.280" stroke-width="0.800" fill="none"/><path id="Cotton_Slubs" d="${sl}" stroke="#CDB98F" stroke-opacity="0.450" stroke-width="1.100" stroke-linecap="round" fill="none"/></g>`);
 // border band: original madder + indigo ring with reserved dots and lotuses
 G.push(`<g id="Bezel_PrintedBorderBand">${shape('Border_Madder',6,'none',`stroke="${MAD}" stroke-width="12"`)}${shape('Border_MadderEdge',1,'none','stroke="#8E2414" stroke-width="2"')}${shape('Border_Gap',12,'none',`stroke="${NAT}" stroke-width="1.400"`)}${shape('Border_Indigo',20,'none',`stroke="${IND}" stroke-width="14.600"`)}${shape('Border_InnerLine',31,'none',`stroke="${MAD}" stroke-width="1.800"`)}<g id="Border_OuterDots">${per(6,48,0).map(([x,y],i)=>`<circle id="OuterDot_${i+1}" cx="${F2(x)}" cy="${F2(y)}" r="2" fill="${NAT}"/>`).join('')}</g><g id="Border_ReserveDots">${per(20,24,.5).map(([x,y],i)=>`<circle id="Dot_${i+1}" cx="${F2(x)}" cy="${F2(y)}" r="2" fill="${NAT}"/>`).join('')}</g><g id="Border_Stamps">${per(20,24,0).map(([x,y,a],i)=>at('Border_Lotus_'+(i+1),x,y,.125,a,motif('lotus',NAT,'#F2B9A8',IND))).join('')}</g></g>`)}
// ---- stamp rows
const pr=it?1:o.steps/10000,n=20*pr,full=it?20:Math.floor(n+1e-6),S=[];
const pos=i=>{const top=i<10,k=i%10;if(rd){const a=(-L.a+2*L.a*k/9)*Math.PI/180;return top?[cx+L.r*Math.sin(a),cy-L.r*Math.cos(a),a*180/Math.PI]:[cx+L.r*Math.sin(a),cy+L.r*Math.cos(a),-a*180/Math.PI]}
 const u=(k-4.5)/4.5;return[cx+u*L.hw,top?L.y1+L.dip*u*u:L.y2-L.dip*u*u,(top?1:-1)*u*14]};
let blk='';
for(let i=0;i<20;i++){const[x,y,a]=pos(i),id='Steps_Stamp_'+String(i+1).padStart(2,'0');
 if(i<full){S.push(aod?at(id,x,y,L.s,a,outl(M[0],'#7484C0',4.6)):at(id,x,y,L.s,a+R(-3,3),motif(M[0],M[1],M[2],NAT)+`<g id="InkVoids">${[1,2,3].map(k=>`<circle id="Void_${k}" cx="${F2(R(-30,30))}" cy="${F2(R(-30,30))}" r="${F2(R(1.6,3))}" fill="${NAT}"/>`).join('')}</g>`))}
 else if(i==full&&!aod){S.push(`<g id="${id}_Next" opacity="0.45">${at('Impression',x,y,L.s,a,motif(M[0],M[1],M[2],NAT))}</g>`);blk=[x,y]}
 else S.push(aod?`<circle id="${id}_Guide" cx="${F2(x)}" cy="${F2(y)}" r="2.600" fill="#3C4878"/>`:`<g id="${id}_Guide"><circle id="Chalk_Dot" cx="${F2(x)}" cy="${F2(y)}" r="3.200" fill="${IND}" fill-opacity="0.380"/></g>`)}
G.push(`<g id="Progress_StampRows"><g id="Stamp_Impressions">${S.join('')}</g></g>`);
if(blk){const[x,y]=blk;D.push(`<linearGradient id="Grad_Wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C98B4E"/><stop offset="1" stop-color="#8A5328"/></linearGradient><linearGradient id="Grad_Knob" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9A5F2F"/><stop offset=".4" stop-color="#DDA262"/><stop offset="1" stop-color="#7C4820"/></linearGradient>`);
 G.push(`<g id="Progress_WoodenBlock" transform="translate(${F2(x)} ${F2(y-6)}) rotate(-7) scale(0.9)"><ellipse id="Block_Shadow" cx="2" cy="20" rx="27" ry="5" fill="#5A3A1C" fill-opacity="0.280"/><path id="Block_Teeth" d="M-21 11H21V16H17V13H12V16H7V13H2V16H-3V13H-8V16H-13V13H-17V16H-21Z" fill="${IND}"/><rect id="Block_Base" x="-24" y="-9" width="48" height="21" rx="3.500" fill="url(#Grad_Wood)" stroke="#5B3315" stroke-width="1.600"/><path id="Block_Grain" d="M-20 -3.500C-8 -6 6 -1.500 20 -4.500M-20 2.500C-4 0 8 5 20 2M-20 7.500C-8 6 8 9 18 7.500" stroke="#6E401C" stroke-opacity="0.600" stroke-width="1.200" stroke-linecap="round" fill="none"/><path id="Block_Knob" d="M-8 -9C-5 -13 -5 -16 -9 -20C-13 -26 -9 -33 0 -33C9 -33 13 -26 9 -20C5 -16 5 -13 8 -9Z" fill="url(#Grad_Knob)" stroke="#5B3315" stroke-width="1.600"/><ellipse id="Block_KnobShine" cx="-2.500" cy="-27" rx="3.400" ry="2.200" fill="#FFE3B8" fill-opacity="0.700"/></g>`)}
// ---- date + battery
const ds=28,yy=L.dy-9.5;
if(aod)tx('','Date_DayDate_Value','MON 23',ds,cx,L.dy,'#98A4D2','middle',{tr:1});
else{const dw=MW('MON 23',ds,FB,1,700),pw=MW('82%',ds,FB,0,700),t=dw+20+42+7+pw,xx=cx-t/2,bx=xx+dw+20;tx('','Date_DayDate_Value','MON 23',ds,xx,L.dy,IND,'start',{tr:1});
 G.push(`<g id="Complication_Battery"><g id="Icon_Battery_Cell"><rect id="Battery_Case" x="${F2(bx+1.2)}" y="${F2(yy-12.5)}" width="34" height="25" rx="6" fill="none" stroke="${IND}" stroke-width="2.600"/><path id="Battery_Cap" d="M${F2(bx+38.5)} ${F2(yy-4)}V${F2(yy+4)}" stroke="${IND}" stroke-width="3.400" stroke-linecap="round" fill="none"/><rect id="Battery_Level" x="${F2(bx+5)}" y="${F2(yy-8.7)}" width="21.700" height="17.400" rx="3" fill="${MAD}"/></g><!--T:Complication_Battery--></g>`);tx('Complication_Battery','Battery_Value','82%',ds,bx+49,L.dy,IND,'start')}
// ---- time
G.push('<g id="Time_Digital"><!--T:Time_Digital--></g>');
if(aod)texts.push({host:'Time_Digital',name:'Time_Value',s:'10:08',size:L.ts,fam:FD,wt:400,x:cx,y:L.ty,col:'#A9B6E6',a:'middle',tr:L.tr,outline:2.2});
else{texts.push({host:'Time_Digital',name:'Time_RegistrationGhost',s:'10:08',size:L.ts,fam:FD,wt:400,x:cx+3,y:L.ty+2.6,col:'#E39C86',a:'middle',tr:L.tr},{host:'Time_Digital',name:'Time_Value',s:'10:08',size:L.ts,fam:FD,wt:400,x:cx,y:L.ty,col:IND,a:'middle',tr:L.tr});
 G.push(`<g id="Time_InkVoids">${[...Array(34)].map((_,k)=>`<circle id="Ink_Void_${k+1}" cx="${F2(R(cx-L.tw/2,cx+L.tw/2))}" cy="${F2(R(L.ty-L.ts*.68,L.ty-4))}" r="${F2(R(.7,1.5))}" fill="${NAT}" fill-opacity="0.800"/>`).join('')}</g>`)}
// ---- complications
const foot=(x,y,k,c)=>`<path id="Steps_Shape" d="${'M7.2 1C10.2 1 11.6 4.2 11.4 8.2C11.2 11.4 10.2 13.6 7.4 13.6C4.4 13.6 3.2 11.4 3.2 8.2C3.2 4.4 4.4 1 7.2 1ZM4.2 15.6H10.6C10.8 18.6 9.6 20.6 7.4 20.6C5.2 20.6 4 18.6 4.2 15.6ZM21.8 6.4C24.8 6.4 26 9.8 25.8 13.6C25.6 16.8 24.6 19 21.6 19C18.8 19 17.8 16.8 17.6 13.6C17.4 9.6 18.8 6.4 21.8 6.4ZM18.4 21H24.8C25 24 23.8 26 21.6 26C19.4 26 18.2 24 18.4 21Z'.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(x+(a-14.5)*k)} ${F2(y+(b-13.5)*k)}`).replace(/H([\d.]+)/g,(_,a)=>`H${F2(x+(a-14.5)*k)}`)}" fill="${c}"/>`;
const HT='M13 24C11.6 22.7 1 15.8 1 8.2C1 4 4 1 7.6 1C10 1 11.9 2.3 13 4.3C14.1 2.3 16 1 18.4 1C22 1 25 4 25 8.2C25 15.8 14.4 22.7 13 24Z',PL='M2 11.6L8.6 11.6L10.6 7.4L13.4 15.4L15.6 10.2L24 10.2';
const trp=(d,x,y,k)=>d.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(x+(a-13)*k)} ${F2(y+(b-12.5)*k)}`);
const sv=o.steps.toLocaleString('en-US'),ps=30,sw=MW(sv,ps,FB,0,700),hw=MW('72',ps,FB,0,700),iy=L.ry-10,cI=aod?'#98A4D2':IND;
const tot=aod?30+8+sw:30+8+sw+28+30+8+hw;let x0=cx-tot/2;
G.push(`<g id="Complication_Steps"><g id="Icon_Steps_Footprints">${foot(x0+14,iy,1.2,cI)}</g><!--T:Complication_Steps--></g>`);tx('Complication_Steps','Steps_Value',sv,ps,x0+38,L.ry,cI,'start');
if(!aod){const x=x0+38+sw+28;G.push(`<g id="Complication_HeartRate"><g id="Icon_HeartRate_Heart"><path id="Heart_Shape" d="${trp(HT,x+15,iy,1.18)}" fill="${MAD}"/><path id="Heart_Pulse" d="${trp(PL,x+15,iy,1.18)}" fill="none" stroke="${NAT}" stroke-width="2.200" stroke-linejoin="round" stroke-linecap="round"/></g><!--T:Complication_HeartRate--></g>`);tx('Complication_HeartRate','HeartRate_Value','72',ps,x+38,L.ry,IND,'start')}
if(it){const w=MW('PRINTED!',27,FB,2,700)+30;G.push(`<g id="Complication_GoalStamp" transform="rotate(-5 ${cx} ${L.gy})"><rect id="GoalStamp_Ground" x="${F2(cx-w/2)}" y="${L.gy-20}" width="${F2(w)}" height="40" rx="7" fill="${NAT}"/><rect id="GoalStamp_Frame" x="${F2(cx-w/2)}" y="${L.gy-20}" width="${F2(w)}" height="40" rx="7" fill="none" stroke="${MAD}" stroke-width="3.400"/><rect id="GoalStamp_InnerFrame" x="${F2(cx-w/2+5)}" y="${L.gy-15.5}" width="${F2(w-10)}" height="31" rx="4" fill="none" stroke="${MAD}" stroke-width="1.200"/><!--T:Complication_GoalStamp--></g>`);tx('Complication_GoalStamp','GoalStamp_Label','PRINTED!',27,cx,L.gy+9.4,MAD,'middle',{tr:2,rot:5})}
else if(!aod)tx('','Progress_Percent_Value',o.pct+'%',30,cx,L.gy+11,MAD,'middle');
return{W,H,name:o.name,texts,svg:`<defs>${D.join('')}</defs><g id="${o.name}">${G.join('')}</g>`}}
const RL={r:177,a:52,s:.35,dy:160,ty:282,ts:126,tr:0,tw:350,ry:329,gy:366};
const RD={W:466,H:466,steps:6842,pct:68};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},{...RD,mode:'aod',name:'Always-On / Ambient State',L:RL},{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,L:RL},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,pct:68,L:{...RL,hw:126,y1:68,y2:382,dip:8,s:.27,dy:135,ty:256,ts:104,tw:290,ry:302,gy:336}}];
if(typeof module!=='undefined')module.exports={BLOCK,SPECS,DAYS,MOTIF,motif};
