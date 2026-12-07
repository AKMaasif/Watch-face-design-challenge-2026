// Ink Time generator. MW(str,size,family,track)->width. Runs in Chrome (preview) and in Figma.
const DIG={0:[.64,["M.33 0C.13 0 .01 .24 .01 .52C.01 .82 .14 1 .32 1C.52 1 .63 .77 .63 .49C.63 .21 .52 0 .33 0"]],
1:[.36,["M.03 .24C.13 .18 .23 .1 .3 0","M.3 0C.3 .3 .29 .7 .28 1"]],
2:[.62,["M.04 .24C.07 .08 .18 0 .31 0C.47 0 .58 .1 .58 .26C.58 .5 .26 .7 .03 .98","M.03 .98C.2 .95 .42 .99 .6 .96"]],
3:[.6,["M.05 .12C.14 .02 .24 0 .3 0C.45 0 .54 .09 .54 .22C.54 .37 .42 .46 .24 .46","M.24 .46C.46 .46 .59 .56 .59 .73C.59 .9 .46 1 .29 1C.16 1 .06 .95 .02 .85"]],
4:[.64,["M.4 0C.3 .24 .14 .48 .02 .69C.22 .67 .44 .68 .62 .67","M.46 .4C.46 .6 .45 .8 .45 1"]],
5:[.6,["M.56 .01C.42 .03 .26 .01 .13 .02","M.13 .02C.12 .16 .1 .3 .08 .44C.18 .37 .26 .36 .32 .36C.49 .36 .59 .48 .59 .67C.59 .87 .46 1 .29 1C.17 1 .07 .95 .02 .86"]],
6:[.6,["M.5 .03C.24 .06 .02 .32 .02 .66C.02 .88 .14 1 .31 1C.48 1 .59 .88 .59 .7C.59 .53 .48 .42 .32 .42C.18 .42 .06 .5 .03 .66"]],
7:[.58,["M.02 .03C.2 .01 .4 .04 .56 .01","M.56 .01C.4 .3 .26 .62 .2 1"]],
8:[.62,["M.31 0C.17 0 .07 .1 .07 .23C.07 .5 .6 .45 .6 .76C.6 .91 .47 1 .31 1C.15 1 .02 .91 .02 .76C.02 .45 .55 .5 .55 .23C.55 .1 .45 0 .31 0"]],
9:[.6,["M.57 .34C.55 .48 .44 .58 .29 .58C.12 .58 .02 .46 .02 .29C.02 .12 .13 0 .3 0C.46 0 .57 .11 .57 .3C.57 .66 .44 .92 .22 1"]]};
const F2=n=>(+n).toFixed(2).replace(/\.?0+$/,'');
function samp(d,ox,oy,s){const t=d.match(/[MC]|-?[\d.]+/g);let i=0,cur,out=[];while(i<t.length){if(t[i]=='M'){cur=[+t[i+1],+t[i+2]];out.push(cur);i+=3;continue}if(t[i]=='C'){i++;}const a=cur,n=t.slice(i,i+6).map(Number);i+=6;for(let k=1;k<=10;k++){const u=k/10,v=1-u;out.push([0,1].map(j=>v*v*v*a[j]+3*v*v*u*n[j]+3*v*u*u*n[2+j]+u*u*u*n[4+j]))}cur=[n[4],n[5]]}return out.map(([x,y])=>[ox+x*s,oy+y*s])}
function smooth(p){let s=`M${F2(p[0][0])} ${F2(p[0][1])}`;for(let i=0;i<p.length-1;i++){const a=p[Math.max(i-1,0)],b=p[i],c=p[i+1],d=p[Math.min(i+2,p.length-1)];s+=`C${F2(b[0]+(c[0]-a[0])/6)} ${F2(b[1]+(c[1]-a[1])/6)} ${F2(c[0]-(d[0]-b[0])/6)} ${F2(c[1]-(d[1]-b[1])/6)} ${F2(c[0])} ${F2(c[1])}`}return s}
function ribbon(p,mx,mn,nib=.6){const n=p.length,cl=Math.hypot(p[0][0]-p[n-1][0],p[0][1]-p[n-1][1])<.01,pv=i=>p[i>0?i-1:cl?n-2:0],nx=i=>p[i<n-1?i+1:cl?1:n-1];let w=p.map((q,i)=>{const a=pv(i),b=nx(i);return mn+(mx-mn)*Math.abs(Math.sin(Math.atan2(b[1]-a[1],b[0]-a[0])-nib))});
 for(let k=0;k<3;k++)w=w.map((v,i)=>(w[i>0?i-1:cl?n-2:0]+v+w[i<n-1?i+1:cl?1:n-1])/3);
 const L=[],R=[];p.forEach((q,i)=>{const a=pv(i),b=nx(i),dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1;L.push([q[0]-dy/l*w[i]/2,q[1]+dx/l*w[i]/2]);R.push([q[0]+dy/l*w[i]/2,q[1]-dx/l*w[i]/2])});
 R.reverse();return{cl,d:smooth(L)+smooth(R).replace('M','L')+'Z',r0:w[0]/2,r1:w[n-1]/2,a:p[0],b:p[n-1]}}
function digit(c,x,y,h,mx,mn,id,col){let s='';DIG[c][1].forEach((d,i)=>{const r=ribbon(samp(d,x,y,h),mx,mn);s+=`<path id="Stroke_${i+1}" d="${r.d}" fill="${col}"/>`;if(!r.cl)s+=`<circle id="Cap_${i+1}a" cx="${F2(r.a[0])}" cy="${F2(r.a[1])}" r="${F2(r.r0)}" fill="${col}"/><circle id="Cap_${i+1}b" cx="${F2(r.b[0])}" cy="${F2(r.b[1])}" r="${F2(r.r1)}" fill="${col}"/>`});return`<g id="${id}">${s}</g>`}
function INK(o,MW){
const C={paper:'#FFF9EC',grid:'#DCE6F5',ink:'#1733C9',navy:'#16235A',coral:'#E8412F',pencil:'#AEB6C8',sheen:'#8FA6FF'};
const W=o.W,H=o.H,cx=W/2,cy=H/2,aod=o.mode=='aod',rd=W==H,it=o.mode=='int',L=o.L,texts=[],G=[];
const tx=(name,s,size,fam,x,y,col,a='middle',tr=0)=>texts.push({name,s,size,fam,x,y,col,a,tr});
const shape=(i)=>rd?`<circle cx="${cx}" cy="${cy}" r="${cx-i}"`:`<rect x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" rx="${78-i}"`;
G.push(`<g id="${aod?'BG_AOD_Black':'BG_NotebookPaper'}">${shape(0)} fill="${aod?'#000000':C.paper}"/></g>`);
if(!aod){let gr='';const g=26,half=rd?(v=>Math.sqrt(Math.max(0,(cx-26)**2-v*v))):null;
 const ext=(v,hz)=>{if(rd)return half(v);const a=hz?W/2:H/2,b=hz?H/2:W/2,r=78,q=Math.abs(v)-(b-r);return a-26-(q>0?r-Math.sqrt(r*r-q*q):0)};
 for(let k=-9;k<=9;k++){const v=k*g;if(Math.abs(v)<cx-32){const e=ext(v,false);gr+=`M${F2(cx+v)} ${F2(cy-e)}V${F2(cy+e)}`}if(Math.abs(v)<cy-32){const e=ext(v,true);gr+=`M${F2(cx-e)} ${F2(cy+v)}H${F2(cx+e)}`}}
 const mv=L.mx-cx,me=ext(mv,false);
 G.push(`<g id="Paper_Grid"><path id="Grid_Lines" d="${gr}" fill="none" stroke="${C.grid}" stroke-width="1.2"/><path id="Margin_Line" d="M${L.mx} ${F2(cy-me)}V${F2(cy+me)}" fill="none" stroke="${C.coral}" stroke-width="2.4"/></g>`);
 let tk='';const ln=(X,Y,nx,ny,k)=>{const l=k%5?8:13;tk+=`M${F2(X+nx*4)} ${F2(Y+ny*4)}L${F2(X+nx*(4+l))} ${F2(Y+ny*(4+l))}`};
 if(rd)for(let k=0;k<60;k++){const a=k*Math.PI/30,s=Math.sin(a),c=Math.cos(a);ln(cx+cx*s,cy-cx*c,-s,c,k)}
 else{const r=78,a=W/2-r,b=H/2-r,q=r*Math.PI/2,tot=4*(a+b+q),at=d=>{d=(d%tot+tot)%tot;const seg=[[a,0],[q,1],[2*b,2],[q,3],[2*a,4],[q,5],[2*b,6],[q,7],[a,8]];for(const[l,i]of seg){if(d<=l){const t=d;if(i==0)return[cx+t,0,0,1];if(i==2)return[W,cy-b+t,-1,0];if(i==4)return[cx+a-t,H,0,-1];if(i==6)return[0,cy+b-t,1,0];if(i==8)return[cx-a+t,0,0,1];
   const th=t/r+(i-1)/2*Math.PI/2,ox=i<4?a:-a,oy=i==1||i==7?-b:b,s=Math.sin(th),c=Math.cos(th);return[cx+ox+r*s,cy+oy-r*c,-s,c]}d-=l}return[cx,0,0,1]};
  for(let k=0;k<60;k++){const[X,Y,nx,ny]=at(k*tot/60);ln(X,Y,nx,ny,k)}}
 G.push(`<g id="Outer_Ring"><defs><linearGradient id="Grad_Coral" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="${W}" y2="0"><stop offset="0" stop-color="#FF7A5C"/><stop offset="1" stop-color="#F24636"/></linearGradient></defs><g id="Ring_InkBlue">${shape(8)} fill="none" stroke="#1E46E6" stroke-width="16"/></g><g id="Ring_Coral">${shape(22)} fill="none" stroke="url(#Grad_Coral)" stroke-width="13"/></g><path id="Ring_MinuteTicks" d="${tk}" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round"/></g>`)}
// date tape
const dw=MW('Mon 23',28,'Kalam',1);
if(!aod){const x0=cx-dw/2-20,x1=cx+dw/2+20,y0=L.dy-32,y1=L.dy+10;let z=`M${F2(x0)} ${y0}L${F2(x1)} ${y0}`;for(let i=1;i<=6;i++)z+=`L${F2(x1+(i%2?-4:0))} ${y0+42*i/6}`;z+=`L${F2(x0)} ${y1}`;for(let i=1;i<6;i++)z+=`L${F2(x0+(i%2?4:0))} ${y1-42*i/6}`;
 G.push(`<g id="Date_WashiTape" transform="rotate(-2 ${cx} ${L.dy})"><path id="Tape_Body" d="${z}Z" fill="${C.coral}"/><path id="Tape_Stripe" d="M${F2(x0+6)} ${y0+4}H${F2(x1-6)}M${F2(x0+6)} ${y1-4}H${F2(x1-6)}" fill="none" stroke="#FF8B78" stroke-width="2"/></g>`)}
tx('Date_DayDate_Value','Mon 23',28,'Kalam',cx,L.dy,aod?'#93A4E6':'#FFFFFF','middle',1);
// time
const ts=o.time||'10:08',h=L.th,gap=L.gap,adv=[...ts].map(c=>c==':'?h*.16:DIG[c][0]*h),tot=adv.reduce((a,b)=>a+b)+gap*(ts.length-1);let x=cx-tot/2,tm='';
const mx=aod?8:L.nib,mn=aod?4.5:L.nib*.5,tc=aod?'#BCCAFF':C.ink;
[...ts].forEach((c,i)=>{if(c==':'){const r=aod?5.5:L.nib*.52;tm+=`<g id="Time_Colon_InkDots"><circle id="Dot_Top" cx="${F2(x+adv[i]/2)}" cy="${F2(L.ty+h*.32)}" r="${F2(r)}" fill="${tc}"/><circle id="Dot_Bottom" cx="${F2(x+adv[i]/2)}" cy="${F2(L.ty+h*.74)}" r="${F2(r)}" fill="${tc}"/></g>`}
 else{tm+=digit(c,x,L.ty,h,mx,mn,`Time_Digit_${i+1}_${c}`,tc);
  if(!aod&&i==ts.length-1){const p=DIG[c][1].map(d=>samp(d,x,L.ty,h)).pop();tm+=`<path id="Ink_WetSheen" d="${smooth(p.slice(Math.floor(p.length*.5),Math.floor(p.length*.74)))}" fill="none" stroke="${C.sheen}" stroke-width="3" stroke-linecap="round"/>`}}
 x+=adv[i]+gap});
G.push(`<g id="Time_Digital_HandLettered">${tm}</g>`);
// steps underline + pen
const fr=Math.min(o.steps/o.goal,1),[u0,u1,uy]=L.ul,up=Array.from({length:41},(_,i)=>{const t=i/40;return[u0+(u1-u0)*t,uy+4.5*Math.sin(t*6.283)-3*t]}),n=Math.max(2,Math.round(40*fr)+1),dr=up.slice(0,n),T=dr[dr.length-1];
let st='';if(!aod)st+=`<path id="Steps_PencilGuide" d="${smooth(up)}" fill="none" stroke="${C.pencil}" stroke-width="2.5" stroke-linecap="round"/>`;
else st+=`<path id="Steps_Guide_AOD" d="${smooth(up)}" fill="none" stroke="#232E66" stroke-width="2"/>`;
st+=`<path id="Steps_InkLine" d="${smooth(dr)}" fill="none" stroke="${aod?'#5F79EE':C.ink}" stroke-width="${aod?3:8}" stroke-linecap="round"/>`;
if(!aod&&fr<1){const nib="M0 0C3.5 7 9 17 10 28L9 38L-9 38L-10 28C-9 17 -3.5 7 0 0Z";
 st+=`<g id="Steps_FountainPen" transform="translate(${F2(T[0])} ${F2(T[1])}) rotate(${L.pa}) scale(${L.ps})"><path id="Pen_Halo" d="M0 0C5 4 13 14 14 28L14 66Q15 70 15 74V104Q15 110 9 110H-9Q-15 110 -15 104V74Q-15 70 -14 66L-14 28C-13 14 -5 4 0 0Z" fill="${C.paper}"/><path id="Nib_Steel" d="${nib}" fill="#CBD4E6" stroke="${C.navy}" stroke-width="1.6" stroke-linejoin="round"/><path id="Nib_InkTip" d="M0 0C1.8 3.600 4 7.500 5.400 11L-5.400 11C-4 7.500 -1.800 3.600 0 0Z" fill="${C.ink}"/><path id="Nib_Slit" d="M0 9V24" fill="none" stroke="${C.navy}" stroke-width="1.5"/><circle id="Nib_BreatherHole" cx="0" cy="26" r="2.6" fill="${C.navy}"/><rect id="Pen_Section" x="-11" y="36" width="22" height="28" rx="5" fill="${C.navy}"/><rect id="Pen_Collar" x="-12" y="62" width="24" height="7" rx="2" fill="#CBD4E6"/><path id="Pen_Barrel" d="M-12.500 69H12.500V102Q12.500 107 7.500 107H-7.500Q-12.500 107 -12.500 102Z" fill="${C.coral}"/><rect id="Pen_Highlight" x="-8" y="73" width="4" height="28" rx="2" fill="#FF8B78"/></g>`}
if(!aod&&fr>=1){const sx=u1+L.star,sy=uy;let d='';for(let i=0;i<10;i++){const a=i*Math.PI/5-.1,r=i%2?7:16;d+=(i?'L':'M')+F2(sx+r*Math.sin(a))+' '+F2(sy-r*Math.cos(a))}st+=`<path id="Steps_GoalStar" d="${d}Z" fill="${C.coral}" stroke="${C.coral}" stroke-width="3" stroke-linejoin="round"/>`}
const foot=(x,y,c)=>`<g id="Icon_Steps_Footprints" transform="translate(${F2(x)} ${F2(y)})"><path id="Foot_Left" d="M6.5 0C10.5 0 12.4 4 12.2 9C12.1 12 11.4 14.5 10.8 17L2.2 17C1.2 14 0 11.5 0 8C0 3.5 2.5 0 6.5 0ZM2.6 19.5L10.6 19.5C10.6 23 9 25 6.5 25C4 25 2.6 23 2.6 19.5Z" fill="${c}"/><path id="Foot_Right" d="M21.5 3C25.5 3 28 6.5 28 11C28 14.5 26.8 17 25.8 20L17.2 20C16.6 17.5 15.9 15 15.8 12C15.6 7 17.5 3 21.5 3ZM17.4 22.5L25.4 22.5C25.4 26 24 28 21.5 28C19 28 17.4 26 17.4 22.5Z" fill="${c}"/></g>`;
const heart=(x,y)=>`<path id="Icon_HeartRate_Heart" transform="translate(${F2(x)} ${F2(y)})" d="M14 26C5 19 0 14 0 7.8C0 3.2 3.4 0 7.5 0C10.2 0 12.6 1.4 14 3.8C15.4 1.4 17.8 0 20.5 0C24.6 0 28 3.2 28 7.8C28 14 23 19 14 26Z" fill="${C.coral}"/>`;
const bot=(x,y,p)=>{const iy=33-20*p;return`<g id="Icon_Battery_InkBottle" transform="translate(${F2(x)} ${F2(y)})"><path id="Bottle_Glass" d="M5 10.500H27Q31 10.500 31 15V30Q31 35 26 35H6Q1 35 1 30V15Q1 10.500 5 10.500Z" fill="#FFFFFF" stroke="${C.navy}" stroke-width="2.2"/><path id="Bottle_InkLevel" d="M3.500 ${F2(iy)}Q9.500 ${F2(iy-2.2)} 16 ${F2(iy)}T28.500 ${F2(iy)}V30Q28.500 32.500 26 32.500H6Q3.500 32.500 3.500 30Z" fill="${C.ink}"/><rect id="Bottle_Shine" x="6.500" y="18" width="3" height="11" rx="1.500" fill="${C.sheen}"/><rect id="Bottle_Cap" x="8" y="1" width="16" height="9.500" rx="2.500" fill="${C.coral}"/></g>`};
const sv=o.steps.toLocaleString('en-US'),sz=aod?26:L.ss||34,sw=MW(sv,sz,'Space Grotesk',0);let sx=cx-(28+10+sw)/2;
let rd2=foot(sx,L.sy-26.5,aod?'#93A4E6':C.ink);tx('Steps_Value',sv,sz,'Space Grotesk',sx+38,L.sy,aod?'#BCCAFF':C.ink,'start');
let mark='';if(it){const a=(sw+38)/2+26,b=26,yc=L.sy-12,P=(t,k)=>[cx+a*k*Math.cos(t),yc+b*k*Math.sin(t)+(t-2)*.9],pts=[];for(let i=0;i<=34;i++){const t=-2.2+i/34*6.75;pts.push(P(t,1+.015*i/34*3))}mark=`<path id="Goal_TeacherCircle" d="${smooth(pts)}" fill="none" stroke="${C.coral}" stroke-width="3.6" stroke-linecap="round"/>`}
G.push(`<g id="Complication_Steps"><g id="Steps_Underline">${st}</g><g id="Steps_Readout">${rd2}${mark}</g></g>`);
if(!aod){const y=L.by,bw=MW('82%',24,'Space Grotesk',0),hw=MW('72',24,'Space Grotesk',0);
 if(!it){const g=28,t=32+8+bw+g+28+7+hw;let x=cx-t/2;G.push(`<g id="Complication_Battery">${bot(x,y-27,.82)}</g>`);tx('Battery_Value','82%',24,'Space Grotesk',x+40,y,C.navy,'start');x+=40+bw+g;G.push(`<g id="Complication_HeartRate">${heart(x,y-21.5)}</g>`);tx('HeartRate_Value','72',24,'Space Grotesk',x+35,y,C.navy,'start')}
 else{const cw=104,gp=10,x0=cx-gp/2-cw,x1=cx+gp/2;G.push(`<g id="Complication_Battery"><rect id="Note_Battery" x="${F2(x0)}" y="${y-32}" width="${cw}" height="48" rx="8" fill="#DCE6FF" stroke="${C.ink}" stroke-width="2.4"/>${bot(x0+(cw-40-bw)/2,y-27,.82)}</g>`);tx('Battery_Value','82%',24,'Space Grotesk',x0+(cw-40-bw)/2+40,y,C.navy,'start');
  G.push(`<g id="Complication_HeartRate"><rect id="Note_HeartRate" x="${F2(x1)}" y="${y-32}" width="${cw}" height="48" rx="8" fill="#FFE1D9" stroke="${C.coral}" stroke-width="2.4"/>${heart(x1+(cw-35-hw)/2,y-21.5)}</g>`);tx('HeartRate_Value','72',24,'Space Grotesk',x1+(cw-35-hw)/2+35,y,C.navy,'start')}}
return{W,H,name:o.name,texts,svg:`<g id="${o.name}">${G.join('')}</g>`}}
const RL={mx:53,dy:104,ty:130,th:107,nib:17.5,gap:14,ul:[98,368,262],pa:-68,ps:.82,star:25,sy:321,by:375},AL={mx:46,dy:125,ty:156,th:118,nib:19,gap:15,ul:[84,380,307],pa:-68,ps:.9,star:22,sy:370,by:399},RD={W:466,H:466,steps:6842,goal:10000};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},
{...RD,mode:'aod',name:'Always-On / Ambient State',L:AL},
{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,L:RL},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,goal:10000,L:{mx:43,dy:98,ty:128,th:95,nib:15,gap:13,ul:[66,324,258],pa:-68,ps:.8,star:16,sy:318,by:376}}];
if(typeof module!=='undefined')module.exports={INK,SPECS};
