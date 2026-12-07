// Street Neon Sign. Every lit tube = stacked strokes (halo, glass, core), all editable vectors.
const F2=n=>+(+n).toFixed(2);
const K={pk:['#FF1F8F','#FF4FAB','#FFEAF5'],cy:['#00CFFF','#25E2FF','#E9FDFF'],am:['#FF9A14','#FFB83A','#FFF4DA'],off:'#3A2B48',wall:'#150B1C'};
// w = glass width; halo widths scale with it
function neon(id,d,c,w,o={}){const g=o.glow??1,sh=o.sh??1;const p=(n,col,sw,op)=>`<path id="${id}_${n}" d="${d}" fill="none" stroke="${col}" stroke-width="${F2(sw)}" stroke-linecap="round" stroke-linejoin="round"${op<1?` stroke-opacity="${op}"`:''}/>`;
 let s='';if(sh)s+=`<g id="${id}_WallShadow" transform="translate(${o.dx??4} ${o.dy??6})">${p('ShadowSoft','#05010A',w*1.9,.22)}${p('ShadowHard','#05010A',w*1.2,.34)}</g>`;
 if(g)s+=[[w+30*g,.05],[w+23*g,.055],[w+17*g,.065],[w+12*g,.08],[w+7.5*g,.12],[w+3.5*g,.2]].map(([sw,op],i)=>p('Halo'+(i+1),c[0],sw,op)).join('');
 return`<g id="${id}">${s}${p('Glass',c[0],w,1)}${p('Gas',c[1],w*.72,1)}${p('Core',c[2],w*.36,1)}</g>`}
const tubeOff=(id,d,w)=>`<g id="${id}"><path id="${id}_Glass" d="${d}" fill="none" stroke="#0A0410" stroke-width="${w+2.4}" stroke-linecap="round"/><path id="${id}_Dark" d="${d}" fill="none" stroke="#4A3018" stroke-width="${w}" stroke-linecap="round"/><path id="${id}_Shine" d="${d}" fill="none" stroke="#8A6238" stroke-width="${F2(w*.24)}" stroke-linecap="round"/></g>`;
const rr=(x,y,w,h,r)=>`M${F2(x+r)} ${F2(y)}H${F2(x+w-r)}A${F2(r)} ${F2(r)} 0 0 1 ${F2(x+w)} ${F2(y+r)}V${F2(y+h-r)}A${F2(r)} ${F2(r)} 0 0 1 ${F2(x+w-r)} ${F2(y+h)}H${F2(x+r)}A${F2(r)} ${F2(r)} 0 0 1 ${F2(x)} ${F2(y+h-r)}V${F2(y+r)}A${F2(r)} ${F2(r)} 0 0 1 ${F2(x+r)} ${F2(y)}Z`;
// single-line tube numerals, cap height h
const DG={'1':h=>({w:.22*h,d:(x,y)=>`M${F2(x)} ${F2(y+.19*h)}L${F2(x+.22*h)} ${F2(y)}V${F2(y+h)}`}),
'0':h=>({w:.56*h,d:(x,y)=>rr(x,y,.56*h,h,.25*h)}),
'8':h=>({w:.56*h,d:(x,y)=>rr(x+.04*h,y,.48*h,.46*h,.205*h)+rr(x,y+.46*h,.56*h,.54*h,.24*h)})};
function NEON(o,MW){const{W,H,L}=o,cx=W/2,cy=H/2,rd=W==H,aod=o.mode=='aod',it=o.mode=='int',G=[],texts=[],FN='Comfortaa';
const tx=(host,name,s,size,x,y,col,a='middle',tr=0,glow=null)=>texts.push({host,name,s,size,fam:FN,x,y,col,a,tr,wt:700,glow:aod?null:glow});
const pth=(i,f=1)=>{ // clockwise from top centre, fraction f, inset i
 if(rd){const r=cx-i;if(f>=1)return`M${cx} ${i}A${r} ${r} 0 1 1 ${cx} ${H-i}A${r} ${r} 0 1 1 ${cx} ${i}Z`;const a=f*2*Math.PI;return`M${cx} ${i}A${r} ${r} 0 ${f>.5?1:0} 1 ${F2(cx+r*Math.sin(a))} ${F2(cy-r*Math.cos(a))}`}
 const r=78-i*.72,x0=i,x1=W-i,y0=i,y1=H-i,q=r*Math.PI/2,sg=[[x1-r-cx,'H',[x1-r,y0]],[q,'A',[x1,y0+r]],[y1-y0-2*r,'V',[x1,y1-r]],[q,'A',[x1-r,y1]],[x1-x0-2*r,'H',[x0+r,y1]],[q,'A',[x0,y1-r]],[y1-y0-2*r,'V',[x0,y0+r]],[q,'A',[x0+r,y0]],[cx-x0-r,'H',[cx,y0]]];
 const tot=sg.reduce((s,a)=>s+a[0],0);let left=f>=1?1e9:f*tot,d=`M${cx} ${y0}`,cur=[cx,y0];const C=[0,[x1-r,y0+r,-90],0,[x1-r,y1-r,0],0,[x0+r,y1-r,90],0,[x0+r,y0+r,180]];
 for(let k=0;k<9;k++){const[l,t,e]=sg[k],u=Math.min(1,left/l);let p;if(t=='A'){const c=C[k],a=(c[2]+90*u)/57.29578;p=[c[0]+r*Math.cos(a),c[1]+r*Math.sin(a)];d+=`A${F2(r)} ${F2(r)} 0 0 1 ${F2(p[0])} ${F2(p[1])}`}else{p=[cur[0]+(e[0]-cur[0])*u,cur[1]+(e[1]-cur[1])*u];d+=`L${F2(p[0])} ${F2(p[1])}`}cur=p;left-=l;if(left<=0)return d}return d+'Z'};
const fr=Math.min(o.steps/o.goal,1),O=L.oi,I=L.ii;
if(aod)G.push(`<g id="BG_AOD_Black"><rect id="AOD_Black" width="${W}" height="${H}" fill="#000000"/></g>`);
else{ // brick wall
 const bw=46,bh=20;let a='',b='',c='',n=7;const rnd=()=>(n=(n*16807)%2147483647)/2147483647;
 for(let r=0,y=-4;y<H;y+=bh,r++)for(let x=-bw+(r%2?bw/2:0);x<W;x+=bw){const q=rnd(),s=`M${F2(x+1.4)} ${y+1.4}h${bw-2.8}v${bh-2.8}h${-(bw-2.8)}Z`;q<.42?a+=s:q<.74?b+=s:c+=s}
 G.push(`<g id="BG_BrickWall"><defs><radialGradient id="Grad_PinkWash" gradientUnits="userSpaceOnUse" cx="${cx}" cy="${L.ty+L.h/2}" r="${W*.42}"><stop offset="0" stop-color="#FF1F8F" stop-opacity="0.36"/><stop offset="0.5" stop-color="#E01684" stop-opacity="0.15"/><stop offset="1" stop-color="#B00E6C" stop-opacity="0"/></radialGradient><radialGradient id="Grad_EdgeWash" gradientUnits="userSpaceOnUse" cx="${cx}" cy="${cy}" r="${Math.max(W,H)*(rd?.5:.56)}"><stop offset="0.62" stop-color="#00A8E0" stop-opacity="0"/><stop offset="0.9" stop-color="#00B4EA" stop-opacity="0.26"/><stop offset="1" stop-color="#003A52" stop-opacity="0.2"/></radialGradient></defs><rect id="Wall_Mortar" width="${W}" height="${H}" fill="#0A0510"/><path id="Wall_Bricks_A" d="${a}" fill="#2A1734"/><path id="Wall_Bricks_B" d="${b}" fill="#33203D"/><path id="Wall_Bricks_C" d="${c}" fill="#22122B"/><rect id="Wall_PinkWash" width="${W}" height="${H}" fill="url(#Grad_PinkWash)"/>${rd?`<rect id="Wall_CyanEdgeWash" width="${W}" height="${H}" fill="url(#Grad_EdgeWash)"/>`:""}</g>`)}
// outer ring: cyan sign border + standoff clips
if(aod)G.push(`<g id="Outer_Ring_NeonBorder"><path id="Ring_Standby" d="${pth(O)}" fill="none" stroke="#0E6F86" stroke-width="2.200"/></g>`);
else{let cl='';const N=rd?12:0,pts=[];if(rd)for(let k=0;k<12;k++){pts.push([cx+(cx-O)*Math.sin(k*Math.PI/6),cy-(cx-O)*Math.cos(k*Math.PI/6),k*30])}else for(const[x,y,a]of[[cx,O,0],[cx,H-O,0],[O,cy,90],[W-O,cy,90],[cx-82,O,0],[cx+82,O,0],[cx-82,H-O,0],[cx+82,H-O,0],[O,cy-98,90],[O,cy+98,90],[W-O,cy-98,90],[W-O,cy+98,90]])pts.push([x,y,a]);
 pts.forEach(([x,y,a],i)=>cl+=`<g id="Clip_${i+1}" transform="translate(${F2(x)} ${F2(y)}) rotate(${a})"><rect id="Clip_Body" x="-3.500" y="-7" width="7" height="14" rx="2" fill="#2A3440"/><rect id="Clip_Shine" x="-2" y="-5.500" width="1.600" height="11" rx="0.800" fill="#9FB4C2"/></g>`);
 G.push(`<g id="Outer_Ring_NeonBorder">${neon('Ring_CyanTube',pth(O),K.cy,8.5,{dx:0,dy:3,glow:.9})}<g id="Ring_StandoffClips">${cl}</g></g>`)}
// inner step tube
if(aod)G.push(`<g id="Complication_Steps_Tube"><path id="Steps_Tube_Standby" d="${pth(I,fr)}" fill="none" stroke="#A8701C" stroke-width="3" stroke-linecap="round"/></g>`);
else G.push(`<g id="Complication_Steps_Tube">${fr<1?tubeOff('Steps_Tube_Unlit',pth(I),5):''}${neon('Steps_Tube_Lit',pth(I,fr),K.am,6,{dx:0,dy:2,glow:.55})}</g>`);
// time
{const h=L.h,D='10:08',dg=[...D].map(c=>c==':'?{w:0,col:1}:DG[c](h)),gp=[.235,.2,.2,.215].map(v=>v*h);let w=dg.reduce((s,d)=>s+d.w,0)+gp.reduce((a,b)=>a+b,0),x=cx-w/2+(L.tx||0),s='';
 const st=L.st;dg.forEach((d,i)=>{const nm=['Hour_Tens','Hour_Ones','Colon','Minute_Tens','Minute_Ones'][i];
  const pa=d.col?`M${F2(x)} ${F2(L.ty+.31*h)}v0.010M${F2(x)} ${F2(L.ty+.69*h)}v0.010`:d.d(x,L.ty);
  s+=aod?`<path id="Time_${nm}" d="${pa}" fill="none" stroke="${d.col?'#E0A040':'#FF6DB8'}" stroke-width="${d.col?11:st}" stroke-linecap="round" stroke-linejoin="round"/>`:neon('Time_'+nm,pa,d.col?K.am:K.pk,d.col?st+3:st,{glow:d.col?.6:1.15});
  if(!aod&&i==0)for(const[ex,ey]of[[x,L.ty+.19*h],[x+d.w,L.ty+h]])s+='';
  x+=d.w+(gp[i]||0)});
 G.push(`<g id="Time_NeonTubes">${s}</g>`)}
// chai crest
if(!aod){const s=L.cs,X=cx,Y=L.cyy;const P=a=>a.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,x,y)=>`${F2(X+x*s)} ${F2(Y+y*s)}`);
 G.push(`<g id="Deco_CuttingChai">${neon('Chai_Glass',P('M-17 0L-12 36L12 36L17 0')+P('M-17 0L17 0'),K.am,3.6,{glow:.5,dx:2,dy:3})}<path id="Chai_Tea" d="${P('M-12 11L-8.5 32L8.5 32L12 11')}Z" fill="${K.am[0]}" fill-opacity="0.6"/>${neon('Chai_TeaLine',P('M-11.5 11L11.5 11'),K.am,2.4,{glow:.3,sh:0})}${neon('Chai_Saucer',P('M-23 43L23 43'),K.pk,3.2,{glow:.45,dx:2,dy:3})}${neon('Chai_Steam',P('M-6 -8C-11 -14 -1 -17 -6 -24')+P('M6 -8C1 -14 11 -17 6 -24'),K.pk,3.2,{glow:.45,dx:2,dy:3})}</g>`)}
// icons (tube line icons)
const A=aod?{am:'#B98A3C',pk:'#B04E84',cy:'#3C94A8'}:null;
const ic=(id,d,c,w=3.2)=>aod?`<g id="${id}"><path id="${id}_Line" d="${d}" fill="none" stroke="${A[c]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>`:neon(id,d,K[c],w,{glow:.38,sh:0});
const sole=(x,y)=>`M${F2(x+6)} ${F2(y)}C${F2(x+10.5)} ${F2(y)} ${F2(x+11.5)} ${F2(y+5)} ${F2(x+10.5)} ${F2(y+14)}H${F2(x+2)}C${F2(x)} ${F2(y+6)} ${F2(x+1)} ${F2(y)} ${F2(x+6)} ${F2(y)}ZM${F2(x+2.500)} ${F2(y+19)}H${F2(x+10)}C${F2(x+10)} ${F2(y+25)} ${F2(x+2.500)} ${F2(y+25)} ${F2(x+2.500)} ${F2(y+19)}Z`;
const foot=(x,y)=>ic('Icon_Steps_Footprints',sole(x,y)+sole(x+16,y+3),'am',2.8);
const heart=(x,y)=>ic('Icon_HeartRate_Heart',`M${F2(x+14)} ${y+25}C${F2(x+5)} ${y+18} ${F2(x+1)} ${y+13} ${F2(x+1)} ${y+8}C${F2(x+1)} ${y+3} ${F2(x+4)} ${y+1} ${F2(x+7.500)} ${y+1}C${F2(x+10.500)} ${y+1} ${F2(x+13)} ${y+3} ${F2(x+14)} ${y+6}C${F2(x+15)} ${y+3} ${F2(x+17.500)} ${y+1} ${F2(x+20.500)} ${y+1}C${F2(x+24)} ${y+1} ${F2(x+27)} ${y+3} ${F2(x+27)} ${y+8}C${F2(x+27)} ${y+13} ${F2(x+23)} ${y+18} ${F2(x+14)} ${y+25}Z`,'pk');
const bat=(x,y)=>ic('Icon_Battery_Cell',rr(x+1,y+1,33,20,6)+`M${F2(x+39)} ${y+8}V${y+14}`,'cy',3)+`<rect id="Battery_Level" x="${F2(x+6.500)}" y="${y+6.500}" width="18" height="9" rx="2.500" fill="${K.cy[1]}"/>`;
const T={am:'#FFE3AE',pk:'#FFC4E2',cy:'#C2F6FF'};
tx('','Date_DayDate_Value','MON 23',30,cx,L.dy,aod?'#6FB4C4':T.cy,'middle',2,K.cy[0]);
const sv=o.steps.toLocaleString('en-US'),z=30,sw=MW(sv,z,FN,0,700),hw=MW('72',z,FN,0,700),pw=MW('82%',z,FN,0,700);
if(aod){const x=cx-(38+sw)/2;G.push(`<g id="Complication_Steps">${foot(x,L.sy-25)}</g>`);tx('Complication_Steps','Steps_Value',sv,z,x+38,L.sy,'#D0A55C','start')}
else{const g=it?50:30,t=38+sw+g+37+hw,y=L.sy;let x=cx-t/2;const chip=(id,a,b,c)=>it?neon(id,rr(a-14,y-34,b-a+28,46,23),K[c],2.8,{glow:.4,sh:0}):'';
 G.push(`<g id="Complication_Steps">${chip('Steps_Chip',x,x+38+sw,'am')}${foot(x,y-25)}</g>`);tx('Complication_Steps','Steps_Value',sv,z,x+38,y,T.am,'start',0,K.am[0]);x+=38+sw+g;
 G.push(`<g id="Complication_HeartRate">${chip('HeartRate_Chip',x,x+37+hw,'pk')}${heart(x,y-24)}</g>`);tx('Complication_HeartRate','HeartRate_Value','72',z,x+37,y,T.pk,'start',0,K.pk[0]);
 const bx=cx-(49+pw)/2;G.push(`<g id="Complication_Battery">${bat(bx,L.by-22)}</g>`);tx('Complication_Battery','Battery_Value','82%',z,bx+49,L.by,T.cy,'start',0,K.cy[0]);
 if(it){tx('','Goal_FullPower_Label','FULL POWER!',30,cx,L.ky,T.am,'middle',2,K.am[0]);const w=MW('FULL POWER!',30,FN,2,700)/2+22;let b='';for(const q of[-1,1])b+=[[0,1],[-.7,.7],[.7,.7]].map(([a,k])=>{const X=cx+q*w,Y=L.ky-11;return`M${F2(X+q*4)} ${F2(Y+a*6)}L${F2(X+q*(4+9*k))} ${F2(Y+a*16)}`}).join('');G.push(`<g id="Goal_PowerSparks">${neon('Sparks',b,K.am,3.2,{glow:.45,sh:0})}</g>`)}}
return{W,H,name:o.name,texts,svg:`<g id="${o.name}">${G.join('')}</g>`}}
const RL={oi:17,ii:34,h:108,st:10.5,tx:-4,ty:170,cs:.9,cyy:79,dy:156,sy:332,by:384};
const RD={W:466,H:466,steps:6842,goal:10000};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},
{...RD,mode:'aod',name:'Always-On / Ambient State',L:{...RL,st:5.5,ty:176,dy:148,sy:342}},
{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,L:{...RL,h:92,st:9.5,ty:157,cs:.8,cyy:75,dy:144,ky:292,sy:347,by:399}},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,goal:10000,L:{...RL,h:96,st:9.5,tx:-3,ty:170,cyy:80,dy:156,sy:318,by:372}}];
if(typeof module!=='undefined')module.exports={NEON,SPECS};
