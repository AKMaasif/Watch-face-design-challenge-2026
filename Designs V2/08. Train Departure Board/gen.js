// Train Departure Board. Split-flap time over a live line: the local train runs to the terminus as steps build. Editable vectors + live type.
const F2=n=>+(+n).toFixed(2);
function TRAIN(o,MW){const{W,H,L}=o,cx=W/2,cy=H/2,rd=W==H,aod=o.mode=='aod',it=o.mode=='int',G=[],D=[],texts=[],FD='Oswald',FB='Rajdhani';
const AM='#FFB81C',IV='#FFF1D0',GN='#37E08B',dA='#B5831F',dm='#8A98B8';
const tx=(host,name,s,size,x,y,col,a='middle',x2={})=>texts.push({host,name,s,size,fam:FB,wt:700,x,y,col,a,tr:0,...x2});
const lin=(id,x1,y1,x2,y2,st)=>{D.push(`<linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="${F2(x1)}" y1="${F2(y1)}" x2="${F2(x2)}" y2="${F2(y2)}">${st.map(([p,c,op])=>`<stop offset="${p}" stop-color="${c}"${op!=null?` stop-opacity="${op}"`:''}/>`).join('')}</linearGradient>`);return`url(#${id})`};
const rad=(id,x,y,r,st)=>{D.push(`<radialGradient id="${id}" gradientUnits="userSpaceOnUse" cx="${x}" cy="${y}" r="${F2(r)}">${st.map(([p,c,op])=>`<stop offset="${p}" stop-color="${c}"${op!=null?` stop-opacity="${op}"`:''}/>`).join('')}</radialGradient>`);return`url(#${id})`};
const shape=(id,i,fill,extra='')=>rd?`<circle id="${id}" cx="${cx}" cy="${cy}" r="${F2(cx-i)}" fill="${fill}" ${extra}/>`:`<rect id="${id}" x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" rx="${F2(Math.max(78-i*.9,10))}" fill="${fill}" ${extra}/>`;
const rr=(id,x,y,w,h,r,fill,ex='')=>`<rect id="${id}" x="${F2(x)}" y="${F2(y)}" width="${F2(w)}" height="${F2(h)}" rx="${r}" fill="${fill}" ${ex}/>`;
const ring=L.ring;
// ---- frame: navy enamel steel with bolts and hanging brackets (original outer ring)
const bolts=[];if(rd)for(let k=0;k<12;k++){if(k%12==0)continue;bolts.push([cx+219*Math.sin(k*Math.PI/6),cy-219*Math.cos(k*Math.PI/6)])}else[[cx,H-12],[12,cy],[W-12,cy],[cx-90,H-12],[cx+90,H-12],[12,cy-104],[12,cy+104],[W-12,cy-104],[W-12,cy+104]].forEach(p=>bolts.push(p));
const hang=[-58,58].map(d=>rd?[cx+d,cy-Math.sqrt(219*219-d*d),d/219*180/Math.PI]:[cx+d,12,0]);
if(aod){G.push(`<g id="BG_AOD_Black"><rect id="AOD_Black" width="${W}" height="${H}" fill="#000000"/></g>`);
 G.push(`<g id="Bezel_NavyFrame">${shape('Frame_OuterLine',3,'none','stroke="#3A4C7A" stroke-width="1.800"')}${shape('Frame_InnerLine',ring,'none','stroke="#3A4C7A" stroke-width="1.800"')}<g id="Frame_Bolts">${bolts.map(([x,y],i)=>`<circle id="Bolt_${i+1}" cx="${F2(x)}" cy="${F2(y)}" r="2.600" fill="#66759A"/>`).join('')}</g></g>`)}
else{
 const bt=bolts.map(([x,y],i)=>`<g id="Bolt_${i+1}"><circle id="Bolt_Seat" cx="${F2(x)}" cy="${F2(y+1)}" r="6" fill="#040A1E"/><circle id="Bolt_Head" cx="${F2(x)}" cy="${F2(y)}" r="5" fill="#B9C3D6"/><circle id="Bolt_Face" cx="${F2(x+.5)}" cy="${F2(y+.6)}" r="3.700" fill="#7F8CA6"/><path id="Bolt_Slot" d="M${F2(x-2.6*Math.cos(i))} ${F2(y-2.6*Math.sin(i))}L${F2(x+2.6*Math.cos(i))} ${F2(y+2.6*Math.sin(i))}" stroke="#1B2740" stroke-width="1.500" stroke-linecap="round" fill="none"/></g>`).join('');
 const hb=hang.map(([x,y,a],i)=>`<g id="HangingBracket_${i+1}" transform="translate(${F2(x)} ${F2(y)}) rotate(${F2(a)})">${rr('Bracket_Shadow',-9,-15,20,32,4,'#030818')}${rr('Bracket_Plate',-10,-16,20,31,4,'#C6CFDE')}${rr('Bracket_Face',-8,-14.5,16,28,3,'#8F9CB4')}<circle id="Bracket_Pin" cx="0" cy="4" r="4.200" fill="#26324E"/><circle id="Bracket_PinGlint" cx="-1.200" cy="2.800" r="1.400" fill="#E9EEF7"/></g>`).join('');
 G.push(`<g id="Bezel_NavyFrame">${shape('Frame_Enamel',0,lin('Grad_Frame',W*.15,0,W*.85,H,[[0,'#3C5FB4'],[.28,'#22408C'],[.55,'#142B68'],[1,'#0B1A47']]))}${shape('Frame_OuterEdge',1.6,'none','stroke="#8EA3D6" stroke-width="3.200"')}${shape('Frame_OuterShade',4.4,'none','stroke="#081438" stroke-opacity="0.800" stroke-width="2"')}${shape('Frame_InnerBevel',ring-5,'none','stroke="#7C93CF" stroke-opacity="0.700" stroke-width="1.600"')}<g id="Frame_Bolts">${bt}</g>${shape('Frame_InnerSteel',ring-1.5,'none',`stroke="${lin('Grad_Steel',0,0,W,H,[[0,'#F2F6FF'],[.3,'#8996B0'],[.6,'#55617C'],[1,'#AEB9CF']])}" stroke-width="2.400"`)}${shape('Frame_Gasket',ring+1,'#02050F')}</g>`);
 G.push(`<g id="BG_BoardFace">${shape('Board_Navy',ring+4,rad('Grad_Board',cx,L.fy,H*.56,[[0,'#17388A'],[.45,'#0E2460'],[1,'#050D2B']]))}<circle id="Board_PlatformGlow" cx="${cx}" cy="${L.gy}" r="104" fill="${rad('Grad_Glow',cx,L.gy,104,[[0,it?'#23C879':'#FFB11A',.42],[1,it?'#23C879':'#FFB11A',0]])}"/></g><g id="Frame_HangingBrackets">${hb}</g>`)}
// ---- flap helper
const flap=(id,x,y,w,h,r,o2)=>{const m=y+h/2,c=o2.mini;
 if(aod){return{a:`${rr(id+'_Outline',x,y,w,h,r,'none',`stroke="#3A4C7A" stroke-width="${c?1.6:2}"`)}`,b:`<g id="Flap_Front"><path id="${id}_SplitLine" d="M${F2(x)} ${F2(m)}H${F2(x+w)}" stroke="#000000" stroke-width="${c?2:3.4}" fill="none"/></g>`}}
 const gn=o2.green;
 const a=(c?'':rr(id+'_Leaf3',x+5,y+5,w-10,h+3.5,r,'#05070D')+rr(id+'_Leaf2',x+3,y+4,w-6,h+1,r,'#2C303B')+rr(id+'_Leaf1',x+1.5,y+3,w-3,h-.5,r,'#0B0D13'))+rr(id+'_Shadow',x-1,y-1,w+2,h+2,r+1,'#01030A')+rr(id+'_Tile',x,y,w,h,r,lin('Grad_'+id,0,y,0,y+h,gn?[[0,'#56F0A5'],[.5,'#2DD57F'],[.501,'#45E697'],[1,'#22BE6E']]:[[0,'#3D4352'],[.34,'#2A2F3B'],[.5,'#1D212A'],[.501,'#333846'],[.62,'#262A35'],[1,'#171A22']]));
 const b=`<g id="Flap_Front">${c?'':`<path id="${id}_LowerShade" d="M${F2(x)} ${F2(m)}H${F2(x+w)}V${F2(m+16)}H${F2(x)}Z" fill="${lin('Grad_'+id+'S',0,m,0,m+16,[[0,'#000000',.45],[1,'#000000',0]])}"/>`}<path id="${id}_SplitLine" d="M${F2(x)} ${F2(m)}H${F2(x+w)}" stroke="#03050A" stroke-width="${c?1.8:3.2}" stroke-opacity="${c?.75:1}" fill="none"/>${c?'':`<path id="${id}_SplitGlint" d="M${F2(x+4)} ${F2(m+2.4)}H${F2(x+w-4)}" stroke="#FFFFFF" stroke-opacity="0.220" stroke-width="1.200" fill="none"/>${rr(id+'_HingeL',x-3,m-8,6,16,2,'#9AA5BA')}${rr(id+'_HingeR',x+w-3,m-8,6,16,2,'#9AA5BA')}`}<path id="${id}_TopEdge" d="M${F2(x+r)} ${F2(y+.8)}H${F2(x+w-r)}" stroke="#FFFFFF" stroke-opacity="${gn?.6:.3}" stroke-width="1.400" fill="none"/></g>`;
 return{a,b}};
// ---- time
const tw=L.tw,th=L.th,gp=5,cg=L.cg,tot=4*tw+2*gp+cg,x0=cx-tot/2,ty=L.ty,X=[x0,x0+tw+gp,x0+2*tw+gp+cg,x0+3*tw+2*gp+cg];
[...'1008'].forEach((d,i)=>{const id='TimeFlap'+(i+1),f=flap(id,X[i],ty,tw,th,10,{});G.push(`<g id="Time_Flap_${i+1}">${f.a}<!--T:Time_Flap_${i+1}-->${f.b}</g>`);
 texts.push({host:'Time_Flap_'+(i+1),name:'Time_Digit_'+(i+1),s:d,size:L.ts,fam:FD,wt:aod?400:600,x:X[i]+tw/2,y:ty+th/2+L.ts*L.cap/2,col:aod?dA:AM,a:'middle',tr:0,front:1,grad:!aod,line:0})});
const cq=(y)=>rr('Colon_Dot',cx-5,y-5,10,10,2.5,aod?dA:AM);
G.push(`<g id="Time_Colon">${cq(ty+th/2-21)}${cq(ty+th/2+21)}</g>`);
// ---- header: date + battery
const ds=28,dw=MW('MON 23',ds,FB,1,700),pw=MW('82%',ds,FB,0,700),yy=L.dy-9.5;
if(aod)tx('','Date_DayDate_Value','MON 23',ds,cx,L.dy,dm,'middle',{tr:1});
else{const t=dw+24+42+8+pw,xx=cx-t/2,bx=xx+dw+24;tx('','Date_DayDate_Value','MON 23',ds,xx,L.dy,IV,'start',{tr:1});
 G.push(`<g id="Complication_Battery"><g id="Icon_Battery_Cell">${rr('Battery_Case',bx+1.2,yy-12.5,34,25,7,'none',`stroke="${IV}" stroke-width="2.400"`)}<path id="Battery_Cap" d="M${F2(bx+38.5)} ${F2(yy-4)}V${F2(yy+4)}" stroke="${IV}" stroke-width="3.200" stroke-linecap="round" fill="none"/>${rr('Battery_Level',bx+5,yy-8.7,21.7,17.4,3.6,GN)}</g><!--T:Complication_Battery--></g>`);tx('Complication_Battery','Battery_Value','82%',ds,bx+50,L.dy,IV,'start')}
// ---- board panels
const foot=(x,y,k,c)=>`<path id="Icon_Steps_Shape" d="${'M7.2 1C10.2 1 11.6 4.2 11.4 8.2C11.2 11.4 10.2 13.6 7.4 13.6C4.4 13.6 3.2 11.4 3.2 8.2C3.2 4.4 4.4 1 7.2 1ZM4.2 15.6H10.6C10.8 18.6 9.6 20.6 7.4 20.6C5.2 20.6 4 18.6 4.2 15.6ZM21.8 6.4C24.8 6.4 26 9.8 25.8 13.6C25.6 16.8 24.6 19 21.6 19C18.8 19 17.8 16.8 17.6 13.6C17.4 9.6 18.8 6.4 21.8 6.4ZM18.4 21H24.8C25 24 23.8 26 21.6 26C19.4 26 18.2 24 18.4 21Z'.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(x+(a-14.5)*k)} ${F2(y+(b-13.5)*k)}`).replace(/H([\d.]+)/g,(_,a)=>`H${F2(x+(a-14.5)*k)}`)}" fill="${c}"/>`;
const HT='M13 24C11.6 22.7 1 15.8 1 8.2C1 4 4 1 7.6 1C10 1 11.9 2.3 13 4.3C14.1 2.3 16 1 18.4 1C22 1 25 4 25 8.2C25 15.8 14.4 22.7 13 24Z',PL='M2 11.6L8.6 11.6L10.6 7.4L13.4 15.4L15.6 10.2L24 10.2';
const trp=(d,x,y,k)=>d.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(x+(a-13)*k)} ${F2(y+(b-12.5)*k)}`);
const sv=o.steps.toLocaleString('en-US'),pw2=2*tw+gp,py=L.py,ph=46,ps=32;
const panel=(id,x,hl)=>rr(id+'_PanelShadow',x-1,py-1,pw2+2,ph+3,10,'#01030A')+rr(id+'_Panel',x,py,pw2,ph,9,'#10141E')+rr(id+'_PanelEdge',x+1,py+1,pw2-2,ph-2,8.5,'none',`stroke="${hl||'#3B476B'}" stroke-width="${hl?2.4:1.4}"`);
const pc=(id,nm,x,v,ic,col,hl,iw)=>{const w=MW(v,ps,FB,0,700),s=x+pw2/2-(iw+9+w)/2;G.push(`<g id="${id}">${aod?'':panel(nm,x,hl)}${ic(s+iw/2,py+ph/2)}<!--T:${id}--></g>`);tx(id,nm+'_Value',v,ps,s+iw+9,py+ph/2+10.6,col,'start')};
if(aod)pc('Complication_Steps','Steps',cx-pw2/2,sv,(x,y)=>`<g id="Icon_Steps_Footprints">${foot(x,y,1.2,dA)}</g>`,dA,0,28);
else{pc('Complication_Steps','Steps',X[0],sv,(x,y)=>`<g id="Icon_Steps_Footprints">${foot(x,y,1.2,it?GN:AM)}</g>`,IV,it?GN:0,28);
 pc('Complication_HeartRate','HeartRate',X[2],'72',(x,y)=>`<g id="Icon_HeartRate_Heart"><path id="Heart_Shape" d="${trp(HT,x,y,1.16)}" fill="#FF5A4F"/><path id="Heart_Pulse" d="${trp(PL,x,y,1.16)}" fill="none" stroke="#3A0508" stroke-width="2.100" stroke-linejoin="round" stroke-linecap="round"/></g>`,IV,it?AM:0,29)}
// ---- line: rails, sleepers, stations, train
const P=rd?t=>{const a=(L.a*(1-2*t))*Math.PI/180;return{x:cx+L.r*Math.sin(-a),y:cy+L.r*Math.cos(a),g:L.a*(1-2*t)}}:t=>({x:L.lx+(W-2*L.lx)*t,y:L.ly,g:0});
const LEN=rd?L.r*2*L.a*Math.PI/180:W-2*L.lx;
const N=(t,k)=>{const p=P(t),a=p.g*Math.PI/180;return[p.x+k*Math.sin(a),p.y-k*Math.cos(a)]}; // k>0 = towards centre
const arc=(a,b,k)=>{let s='';const n=Math.max(2,Math.round((b-a)*48));for(let i=0;i<=n;i++){const[x,y]=N(a+(b-a)*i/n,k);s+=(i?'L':'M')+F2(x)+' '+F2(y)}return s};
const pr=it?1:o.steps/10000,tp=it?.985:.05+.9*pr;
const C1=it?GN:AM;
let sl='';const ns=Math.round(LEN/11);for(let i=0;i<=ns;i++){const[x1,y1]=N(i/ns,-8),[x2,y2]=N(i/ns,8),on=i/ns<=tp;sl+=`<path id="Sleeper_${i+1}" d="M${F2(x1)} ${F2(y1)}L${F2(x2)} ${F2(y2)}" stroke="${on?(it?'#14694A':'#80551A'):'#2B3D74'}" stroke-width="4" stroke-linecap="round" fill="none"/>`}
const rails=(a,b,c,w,id)=>b-a<.005?'':`<path id="${id}_Outer" d="${arc(a,b,-4.5)}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path id="${id}_Inner" d="${arc(a,b,4.5)}" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`;
if(aod)G.push(`<g id="Progress_TrainLine">${rails(tp,1,'#33436E',2,'Rail_Ahead')}${rails(0,tp,dA,2.4,'Rail_Travelled')}${[0,tp,1].map((t,i)=>{const p=P(t);return`<circle id="${['Origin','Train_Position','Terminus'][i]}" cx="${F2(p.x)}" cy="${F2(p.y)}" r="${i==1?9:7}" fill="${i==2?'#33436E':dA}"/>`}).join('')}</g>`);
else{
 const cl=L.cl,ch=19;
 const car=(i,t,nose)=>{const p=P(t),w=cl-2,x=-w/2,y=-ch-6.5,bd=nose?`M${x} ${y+3}Q${x} ${y} ${x+3} ${y}H${w/2-11}Q${w/2-2} ${y} ${w/2} ${y+12}V${y+ch-2}Q${w/2} ${y+ch} ${w/2-2} ${y+ch}H${x+2}Q${x} ${y+ch} ${x} ${y+ch-2}Z`:`M${x} ${y+3}Q${x} ${y} ${x+3} ${y}H${w/2-3}Q${w/2} ${y} ${w/2} ${y+3}V${y+ch-2}Q${w/2} ${y+ch} ${w/2-2} ${y+ch}H${x+2}Q${x} ${y+ch} ${x} ${y+ch-2}Z`;
  const wn=nose?[[x+4,6.5],[x+13,6.5]]:[[x+4,6.5],[x+(w-6.5)/2,6.5],[x+w-10.5,6.5]];
  return`<g id="Train_Car_${i}" transform="translate(${F2(p.x)} ${F2(p.y)}) rotate(${F2(p.g)})">${[-w/4,w/4].map((u,k)=>`<circle id="Wheel_${k+1}" cx="${F2(u)}" cy="-6" r="3.600" fill="#0A0F1F"/>`).join('')}<path id="Car_Body" d="${bd}" fill="${IV}" stroke="#060B1E" stroke-width="1.600"/><path id="Car_Stripe" d="M${x+.8} ${y+ch-6}H${w/2-.8}V${y+ch-2.5}H${x+.8}Z" fill="${it?'#1FA566':'#E2383A'}"/>${wn.map(([a,b],k)=>rr('Car_Window_'+(k+1),a,y+3.8,b,6.6,1.6,'#14306F')).join('')}${nose?`<path id="Car_Windscreen" d="M${w/2-9} ${y+3.4}Q${w/2-4} ${y+3.6} ${w/2-2.600} ${y+10.4}H${w/2-9}Z" fill="#14306F"/><circle id="Car_Headlamp" cx="${w/2-2.500}" cy="${y+14.5}" r="2" fill="#FFC53D"/>`:''}</g>`};
 const dt=cl/LEN,front=it?1-.5*dt:Math.min(Math.max(tp-.5*dt,2.6*dt),1);
 const st=[0,.25,.5,.75,1].map((t,i)=>{const[x,y]=N(t,0),on=it||t<=tp+.001,e=i%4==0;return`<g id="Station_${i+1}"><circle id="Station_Ring" cx="${F2(x)}" cy="${F2(y)}" r="${e?9:6.5}" fill="${on?C1:'#93A4CF'}"/><circle id="Station_Core" cx="${F2(x)}" cy="${F2(y)}" r="${e?4.6:3}" fill="#071133"/></g>`}).join('');
 G.push(`<g id="Progress_TrainLine"><g id="Track_Sleepers">${sl}</g>${rails(it?1:tp,1,'#8797C2',2.4,'Rail_Ahead')}${rails(0,it?1:tp,C1,3,'Rail_Travelled')}<g id="Track_Stations">${st}</g><g id="Train">${car(3,front-2*dt)}${car(2,front-dt)}${car(1,front,true)}</g></g>`)}
// ---- status flaps
if(!aod){const s=it?'ARRIVED':o.pct+'%',w=it?23.5:L.sw,h=it?34:40,g=2.5,t=s.length*w+(s.length-1)*g;[...s].forEach((c,i)=>{const x=cx-t/2+i*(w+g),id='StatusFlap'+(i+1),f=flap(id,x,L.sy+(it?-1:0),w,h,5,{mini:1,green:it});G.push(`<g id="Status_Flap_${i+1}">${f.a}<!--T:Status_Flap_${i+1}-->${f.b}</g>`);tx('Status_Flap_'+(i+1),'Status_Char_'+(i+1),c,it?27:c=='%'?28:32,x+w/2,L.sy+(it?-1:0)+h/2+(it?9:c=='%'?9.4:10.6),it?'#04261A':GN,'middle',{front:1})})}
return{W,H,name:o.name,texts,svg:`<defs>${D.join('')}</defs><g id="${o.name}">${G.join('')}</g>`}}
const RL={ring:27,tw:77,th:132,cg:22,ts:122,cap:.81,ty:122,dy:101,py:268,fy:190,gy:324,r:179,a:49,cl:30,sy:324,sw:27};
const RD={W:466,H:466,steps:6842,pct:68};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},
{...RD,mode:'aod',name:'Always-On / Ambient State',L:{...RL}},
{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,L:RL},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,pct:68,L:{...RL,tw:70,ty:112,th:130,dy:90,ts:114,cg:18,py:256,sy:316,lx:64,ly:392,cl:30,gy:312}}];
if(typeof module!=='undefined')module.exports={TRAIN,SPECS};
