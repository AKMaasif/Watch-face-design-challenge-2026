const F2=n=>(+n).toFixed(2).replace(/\.?0+$/,'');
const line=p=>'M'+p.map(q=>F2(q[0])+' '+F2(q[1])).join('L');
const K={nv:'#0E2358',nv2:'#1C3F8C',wh:'#FFFFFF',mg:'#FF2D87',or:'#FF8A00',ye:'#FFD23F',rg:'#0A45B4',sk:'#9FD4FF'};
// patang: 44 wide x 46 high at s=1
function kite(id,x,y,s,rot,a,b,m='full'){const t=`transform="translate(${F2(x)} ${F2(y)}) rotate(${F2(rot)}) scale(${F2(s)})"`;
 if(m=='mini')return`<g id="${id}" ${t}><path id="${id}_Sail_Left" d="M0 -23L-21 -3L0 23Z" fill="${a}"/><path id="${id}_Sail_Right" d="M0 -23L21 -3L0 23Z" fill="${b}"/><path id="${id}_Tail" d="M0 20L7 31H-7Z" fill="${a}"/></g>`;
 if(m=='aod')return`<g id="${id}" ${t}><path id="${id}_Outline" d="M0 -23L22 -2L0 23L-22 -2ZM0 23L6 32H-6Z" fill="#000000" stroke="${a}" stroke-width="${F2(3.2/s)}" stroke-linejoin="round"/><path id="${id}_Bamboo" d="M0 -23V23M-22 -2Q0 -17 22 -2" fill="none" stroke="${b}" stroke-width="${F2(2.2/s)}"/></g>`;
 return`<g id="${id}" ${t}><path id="${id}_Sail_Left" d="M0 -23L-22 -2L0 23Z" fill="${a}"/><path id="${id}_Sail_Right" d="M0 -23L22 -2L0 23Z" fill="${b}"/><path id="${id}_Corner_Left" d="M-22 -2L-13.600 -10.020L-13.600 7.550Z" fill="${K.ye}"/><path id="${id}_Corner_Right" d="M22 -2L13.600 -10.020L13.600 7.550Z" fill="${K.ye}"/><path id="${id}_Tail" d="M0 19L8 32H-8Z" fill="${K.ye}"/><path id="${id}_Tail_Fringe" d="M-4 32L-1.800 25M4 32L1.800 25M0 32V24" fill="none" stroke="${K.or}" stroke-width="1.400" stroke-linecap="round"/><circle id="${id}_Centre" cx="0" cy="2" r="6.500" fill="#FFFFFF"/><path id="${id}_Bamboo_Spine" d="M0 -23V23" fill="none" stroke="${K.nv}" stroke-width="1.500"/><path id="${id}_Bamboo_Bow" d="M-22 -2Q0 -17 22 -2" fill="none" stroke="${K.nv}" stroke-width="1.500"/><path id="${id}_Edge" d="M0 -23L22 -2L0 23L-22 -2Z" fill="none" stroke="${K.nv}" stroke-width="1.300" stroke-linejoin="round"/></g>`}
const spool=(x,y,s,r)=>`<g id="Deco_Charkhi_Spool" transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><rect id="Charkhi_Handle" x="-3" y="-33" width="6" height="66" rx="3" fill="${K.ye}"/><rect id="Charkhi_Drum" x="-13" y="-13" width="26" height="26" fill="${K.mg}"/><path id="Charkhi_Thread" d="M-13 -7L13 -5M-13 -1L13 1M-13 5L13 7" fill="none" stroke="#FF9CC8" stroke-width="1.800"/><rect id="Charkhi_Flange_Top" x="-18" y="-18" width="36" height="7" rx="3.500" fill="${K.or}"/><rect id="Charkhi_Flange_Bottom" x="-18" y="11" width="36" height="7" rx="3.500" fill="${K.or}"/></g>`;
const cloud=(id,x,y,s)=>`<path id="${id}" transform="translate(${x} ${y}) scale(${s})" d="M6 18C-3 18 -3 6 6 6C7 -4 20 -6 25 1C32 -6 44 -1 43 7C52 6 53 18 44 18Z" fill="#FFFFFF" fill-opacity="0.85"/>`;
const foot=(x,y,c,s=1)=>`<g id="Icon_Steps_Footprints" transform="translate(${F2(x)} ${F2(y)}) scale(${s})"><path id="Foot_Left" d="M6.5 0C10.5 0 12.4 4 12.2 9C12.1 12 11.4 14.5 10.8 17L2.2 17C1.2 14 0 11.5 0 8C0 3.5 2.5 0 6.5 0ZM2.6 19.5L10.6 19.5C10.6 23 9 25 6.5 25C4 25 2.6 23 2.6 19.5Z" fill="${c}"/><path id="Foot_Right" d="M21.5 3C25.5 3 28 6.5 28 11C28 14.5 26.8 17 25.8 20L17.2 20C16.6 17.5 15.9 15 15.8 12C15.6 7 17.5 3 21.5 3ZM17.4 22.5L25.4 22.5C25.4 26 24 28 21.5 28C19 28 17.4 26 17.4 22.5Z" fill="${c}"/></g>`,
heart=(x,y)=>`<path id="Icon_HeartRate_Heart" transform="translate(${F2(x)} ${F2(y)})" d="M14 26C5 19 0 14 0 7.8C0 3.2 3.4 0 7.5 0C10.2 0 12.6 1.4 14 3.8C15.4 1.4 17.8 0 20.5 0C24.6 0 28 3.2 28 7.8C28 14 23 19 14 26Z" fill="${K.mg}"/>`,
bat=(x,y)=>`<g id="Icon_Battery_Cell" transform="translate(${F2(x)} ${F2(y)})"><rect id="Cell_Case" x="1.500" y="1.500" width="34" height="23" rx="6" fill="none" stroke="#FFFFFF" stroke-width="3"/><rect id="Cell_Tip" x="37" y="8" width="4" height="10" rx="2" fill="#FFFFFF"/><rect id="Cell_Level" x="5.500" y="5.500" width="21.300" height="15" rx="2.500" fill="${K.ye}"/></g>`;
function KITE(o,MW){const{W,H,L}=o,cx=W/2,cy=H/2,rd=W==H,aod=o.mode=='aod',it=o.mode=='int',G=[],texts=[],FN='Baloo 2';
const tx=(host,name,s,size,x,y,col,a='middle',tr=0,wt=700)=>texts.push({host,name,s,size,fam:FN,x,y,col,a,tr,wt});
const shape=i=>rd?`<circle cx="${cx}" cy="${cy}" r="${cx-i}"`:`<rect x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" rx="${Math.max(78-i,20)}"`;
// perimeter, clockwise from top centre, evenly spaced
const bord=(i,n)=>{const p=[];if(rd){for(let k=0;k<=n;k++){const a=k/n*6.28319;p.push([cx+(cx-i)*Math.sin(a),cy-(cx-i)*Math.cos(a),k/n*360])}return p}const r=Math.max(78-i,28),a=W/2-i-r,b=H/2-i-r,q=r*Math.PI/2,tot=4*(a+b+q);for(let k=0;k<=n;k++){let d=k/n*tot;for(const[l,j]of[[a,0],[q,1],[2*b,2],[q,3],[2*a,4],[q,5],[2*b,6],[q,7],[a+1,8]]){if(d<=l){if(j==0)p.push([cx+d,i,0]);else if(j==2)p.push([W-i,cy-b+d,90]);else if(j==4)p.push([cx+a-d,H-i,180]);else if(j==6)p.push([i,cy+b-d,270]);else if(j==8)p.push([cx-a+d,i,0]);else{const th=d/r+(j-1)/2*Math.PI/2;p.push([cx+(j<4?a:-a)+r*Math.sin(th),cy+(j==1||j==7?-b:b)-r*Math.cos(th),th*57.2958])}break}d-=l}}return p};
// flight path: top centre (goal) down the right side to the spool
const fp=bord(L.pi,720),end=fp.findIndex(p=>p[1]>=L.sy0&&p[0]>cx),fr=Math.min(o.steps/o.goal,1),path=fp.slice(0,end+1).reverse(),ki=Math.round(fr*(path.length-1)),kp=path[ki];
const done=path.slice(0,ki+1),rest=path.slice(ki);
if(aod)G.push(`<g id="BG_AOD_Black">${shape(0)} fill="#000000"/></g>`);
else{
 G.push(`<g id="BG_WinterSky"><defs><linearGradient id="Grad_Sky" gradientUnits="userSpaceOnUse" x1="0" y1="20" x2="0" y2="${L.ry+30}"><stop offset="0" stop-color="#0B5FE0"/><stop offset="0.6" stop-color="#2E97F5"/><stop offset="1" stop-color="#8FDCFF"/></linearGradient></defs><g id="Sky_Gradient">${shape(22)} fill="url(#Grad_Sky)"/></g></g>`);
 G.push(`<g id="Sky_Clouds">${L.cl.map((c,i)=>cloud('Cloud_'+(i+1),...c)).join('')}</g>`);
 G.push(`<g id="Sky_DistantKites">${L.fk.map((k,i)=>kite('FarKite_'+(i+1),...k,'mini')).join('')}</g>`)}
// sun = the goal
const[gx,gy]=fp[0];
if(aod)G.push(`<g id="Steps_GoalSun"><circle id="Sun_Outline" cx="${gx}" cy="${gy}" r="13" fill="none" stroke="#8F7A35" stroke-width="3"/></g>`);
else{let ry='';for(let k=0;k<12;k++){const a=k*Math.PI/6,f=it?[40,k%2?45:48]:[22,28.5];ry+=`M${F2(gx+f[0]*Math.cos(a))} ${F2(gy+f[0]*Math.sin(a))}L${F2(gx+f[1]*Math.cos(a))} ${F2(gy+f[1]*Math.sin(a))}`}
 G.push(`<g id="Steps_GoalSun"><path id="Sun_Rays" d="${ry}" fill="none" stroke="${K.ye}" stroke-width="4" stroke-linecap="round"/><circle id="Sun_Disc" cx="${gx}" cy="${gy}" r="${it?34:16.5}" fill="${K.ye}"/></g>`)}
if(!aod){ // rooftops, two layers
 const inset=24,clipRoof=(pts)=>pts;const half=y=>rd?Math.sqrt(Math.max(0,(cx-inset)**2-(y-cy)**2)):W/2-inset;
 const base=(y)=>rd?`M${F2(cx-half(y))} ${y}A${cx-inset} ${cx-inset} 0 0 0 ${F2(cx+half(y))} ${y}Z`:`M${inset} ${y}V${H-78}A54 54 0 0 0 78 ${H-inset}H${W-78}A54 54 0 0 0 ${W-inset} ${H-78}V${y}Z`;
 const sky=(y,bl)=>{let s='';for(const[x,w,h]of bl)s+=`M${x} ${y+1}V${y-h}H${x+w}V${y+1}Z`;return s};
 const u=W/466,m=x=>F2(x*u),bk=[[70,44,20],[128,52,30],[196,40,16],[252,58,34],[322,44,22]].map(([x,w,h])=>[x*u,w*u,h]),ft=[[58,56,8],[108,40,16],[168,66,6],[250,44,14],[300,90,8]].map(([x,w,h])=>[x*u,w*u,h]);
 const tank=(i,x,y)=>`<g id="Rooftop_WaterTank_${i}"><path id="Tank_Legs" d="M${F2(x+4)} ${y+12}V${y+20}M${F2(x+16)} ${y+12}V${y+20}" fill="none" stroke="${K.nv2}" stroke-width="2.500"/><rect id="Tank_Body" x="${F2(x)}" y="${y}" width="20" height="13" rx="3" fill="${K.nv2}"/><rect id="Tank_Lid" x="${F2(x+6)}" y="${y-3}" width="8" height="4" rx="1.500" fill="${K.nv2}"/></g>`;
 const y=L.ry,win=[[140,-20],[156,-20],[264,-24],[280,-24]].map(([x,d])=>`M${m(x)} ${y+d}h7v9h-7Z`).join('');
 G.push(`<g id="Deco_Rooftops"><path id="Rooftops_Back" d="${sky(y,bk)}" fill="${K.nv2}"/><path id="Rooftops_LitWindows" d="${win}" fill="${K.ye}"/>${tank(1,202*u,y-35)}${tank(2,82*u,y-39)}<path id="Rooftops_Front" d="${sky(y,ft)}" fill="${K.nv}"/><path id="Rooftops_Terrace" d="${base(y)}" fill="${K.nv}"/></g>`);
 const bx0=L.bx[0],bx1=L.bx[1],by=y+4,n=9;let fl='';const C3=[K.mg,K.ye,K.or],qy=t=>by+13*4*t*(1-t);
 for(let k=0;k<n;k++){const t=(k+.5)/n,x=bx0+(bx1-bx0)*t,w=(bx1-bx0)/n*.4;fl+=`<path id="Flag_${k+1}" d="M${F2(x-w)} ${F2(qy(t-.4/n))}L${F2(x+w)} ${F2(qy(t+.4/n))}L${F2(x)} ${F2(qy(t)+15)}Z" fill="${C3[k%3]}"/>`}
 if(!it) G.push(`<g id="Deco_FestiveBunting"><path id="Bunting_String" d="M${bx0} ${by}Q${(bx0+bx1)/2} ${by+26} ${bx1} ${by}" fill="none" stroke="#FFFFFF" stroke-width="1.600"/>${fl}</g>`);
 // outer ring
 const rk=bord(13.5,24).slice(0,24),pal=[[K.mg,K.or],[K.ye,K.mg],[K.or,K.ye]];
 G.push(`<g id="Outer_Ring_KiteBezel"><g id="Ring_Base">${shape(14)} fill="none" stroke="${K.rg}" stroke-width="28"/></g><g id="Ring_OuterEdge">${shape(1.2)} fill="none" stroke="#06307F" stroke-width="2.400"/></g><g id="Ring_ManjaThread">${shape(28)} fill="none" stroke="${K.ye}" stroke-width="2.400"/></g><g id="Ring_Kites">${rk.map((p,i)=>i%2?`<circle id="Ring_Dot_${(i+1)/2}" cx="${F2(p[0])}" cy="${F2(p[1])}" r="2.600" fill="${K.sk}"/>`:kite('Ring_Kite_'+(i/2+1),p[0]+Math.sin(p[2]/57.2958)*1.8,p[1]-Math.cos(p[2]/57.2958)*1.8,.43,p[2],...pal[i/2%3],'mini')).join('')}</g></g>`);
}
// string + dots + kite
let dots='';{let acc=0,last=rest[0],nx=aod||!it?40:999;for(const p of rest){acc+=Math.hypot(p[0]-last[0],p[1]-last[1]);last=p;if(acc>=nx&&Math.hypot(p[0]-gx,p[1]-gy)>(aod?20:36)){dots+=`<circle id="Dot_${dots.split('<').length}" cx="${F2(p[0])}" cy="${F2(p[1])}" r="${aod?1.8:2.6}" fill="${aod?'#6B7CA0':'#FFFFFF'}"/>`;nx=acc+11.5}}}
const smp=done.filter((_,i)=>i%6==0||i==done.length-1);
G.push(`<g id="Complication_Steps_Kite">${dots?`<g id="Steps_FlightPath_Dots">${dots}</g>`:''}<path id="Steps_ManjaString" d="${line(smp)}" fill="none" stroke="${aod?'#B83A74':K.mg}" stroke-width="${aod?2.2:3}" stroke-linecap="round" stroke-linejoin="round"/>${aod?`<circle id="Spool_End" cx="${F2(path[0][0])}" cy="${F2(path[0][1])}" r="6" fill="none" stroke="#B83A74" stroke-width="3"/>`:spool(F2(path[0][0]-3),F2(path[0][1]+14),L.sp[2],14)}${kite('Steps_Kite_Patang',kp[0],kp[1],it?1.22:L.ks,it?0:L.kr,aod?'#FF5FA6':K.mg,aod?'#E08A30':K.or,aod?'aod':'full')}</g>`);
if(it){let c='';const P=[[148,72,20,0],[166,96,70,1],[130,104,-30,2],[176,58,120,3],[300,62,35,1],[306,98,-50,0],[334,86,15,2],[324,118,80,3],[112,82,50,1],[352,116,-20,1],[144,132,10,3],[290,124,65,2]];P.forEach(([x,y,r,q],i)=>c+=`<rect id="Confetti_${i+1}" x="${x-5}" y="${y-2.5}" width="10" height="5" rx="2" transform="rotate(${r} ${x} ${y})" fill="${[K.ye,K.mg,K.or,'#FFFFFF'][q]}"/>`);G.push(`<g id="Goal_Confetti">${c}</g>`)}
// text
tx('','Date_DayDate_Value','MON 23',28,cx,L.dy,aod?'#B9C8E6':K.wh,'middle',1);
if(!aod)tx('','Time_Digital_Shadow','10:08',L.ts,cx+4+L.tx,L.ty+5,K.mg,'middle',0,800);
tx('','Time_Digital_Value','10:08',L.ts,cx+L.tx,L.ty,aod?'#DCE6FF':K.wh,'middle',0,aod?500:800);
const sv=o.steps.toLocaleString('en-US'),sw=MW(sv,28,FN,0,700),hw=MW('72',28,FN,0,700),pw=MW('82%',26,FN,0,700);
if(aod){const x=cx-(36+sw)/2;G.push(`<g id="Complication_Steps">${foot(x,L.sy-25,'#7F8FB0')}</g>`);tx('Complication_Steps','Steps_Value',sv,28,x+36,L.sy,'#B9C8E6','start')}
else{const g=it?46:28,t=36+sw+g+36+hw,y=L.sy;let x=cx-t/2;const chip=(id,a,b)=>it?`<rect id="${id}" x="${F2(a-13)}" y="${y-32}" width="${F2(b-a+26)}" height="44" rx="22" fill="#FFFFFF" fill-opacity="0.08" stroke="${K.ye}" stroke-width="3"/>`:'';
 G.push(`<g id="Complication_Steps">${chip('Steps_Chip',x,x+36+sw)}${foot(x,y-24,K.wh)}</g>`);tx('Complication_Steps','Steps_Value',sv,28,x+36,y,K.wh,'start');x+=36+sw+g;
 G.push(`<g id="Complication_HeartRate">${chip('HeartRate_Chip',x,x+36+hw)}${heart(x,y-23)}</g>`);tx('Complication_HeartRate','HeartRate_Value','72',28,x+36,y,K.wh,'start');
 const bx=cx-(49+pw)/2;G.push(`<g id="Complication_Battery">${bat(bx,L.by-22)}</g>`);tx('Complication_Battery','Battery_Value','82%',26,bx+49,L.by,K.wh,'start');
 if(it){const w=MW('KAI PO CHE!',26,FN,1,800)+40;G.push(`<g id="Goal_Cheer"><rect id="Cheer_Pill" x="${F2(cx-w/2)}" y="${L.ky-29}" width="${F2(w)}" height="40" rx="20" fill="${K.mg}"/></g>`);tx('Goal_Cheer','Cheer_Label','KAI PO CHE!',26,cx,L.ky,K.wh,'middle',1,800)}}
return{W,H,name:o.name,texts,svg:`<g id="${o.name}">${G.join('')}</g>`}}
const RL={tx:-7,pi:68,sy0:300,ks:1.45,kr:24,dy:150,ty:262,ts:118,ry:322,sy:379,by:420,sp:[389,313,.82],bx:[118,308],cl:[[66,150,.8],[300,158,.62]],fk:[[164,92,.5,-16,'#8A5CFF',K.ye],[112,118,.4,12,'#2ED18A',K.wh]]},RD={W:466,H:466,steps:6842,goal:10000};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},
{...RD,mode:'aod',name:'Always-On / Ambient State',L:{...RL,dy:162,ty:274,ts:122,tx:-8,sy:346}},
{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,L:{...RL,tx:-3,pi:81,dy:163,ty:252,ts:104,ky:294,ry:342,sy:384,by:425,bx:[70,71],cl:[],fk:[]}},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,goal:10000,L:{...RL,pi:64,sy0:304,ks:1.25,dy:148,ty:256,ts:98,tx:-8,ry:322,sy:374,by:412,sp:[334,314,.74],bx:[94,256],cl:[[52,120,.85],[230,160,.5]],fk:[[112,92,.46,-16,'#8A5CFF',K.ye],[64,180,.4,12,'#2ED18A',K.wh]]}}];
if(typeof module!=='undefined')module.exports={KITE,SPECS};
