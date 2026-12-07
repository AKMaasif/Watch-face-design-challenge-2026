const F2=v=>+(+v).toFixed(2);
const SEG={0:'abcdef',1:'bc',2:'abged',3:'abgcd',4:'fgbc',5:'afgcd',6:'afgedc',7:'abc',8:'abcdefg',9:'abcdfg'};
function segs(x,y,w,h,t,k){const g=1.5,m=y+h/2,xl=x+t/2,xr=x+w-t/2,yt=y+t/2,yb=y+h-t/2;
const H=(a,b,c)=>[[a+g,c],[a+g+t/2,c-t/2],[b-g-t/2,c-t/2],[b-g,c],[b-g-t/2,c+t/2],[a+g+t/2,c+t/2]],V=(c,a,b)=>[[c,a+g],[c+t/2,a+g+t/2],[c+t/2,b-g-t/2],[c,b-g],[c-t/2,b-g-t/2],[c-t/2,a+g+t/2]];
const S={a:H(xl,xr,yt),g:H(xl,xr,m),d:H(xl,xr,yb),f:V(xl,yt,m),b:V(xr,yt,m),e:V(xl,m,yb),c:V(xr,m,yb)},o={};
for(const n in S)o[n]='M'+S[n].map(p=>F2(p[0]+(y+h-p[1])*k)+' '+F2(p[1])).join('L')+'Z';return o}
function digit(c,x,y,w,h,t,id,lit,ghost){const P=segs(x,y,w,h,t,.07),on=SEG[c],off=[...'abcdefg'].filter(s=>!on.includes(s));
return`<g id="${id}">`+(ghost&&off.length?`<path id="Ghost_Segments" d="${off.map(s=>P[s]).join('')}" fill="${ghost}"/>`:'')+[...on].map(s=>`<path id="Segment_${s.toUpperCase()}" d="${P[s]}" fill="${lit}"/>`).join('')+'</g>'}
const ICON={
steps:(x,y,c)=>`<g id="Icon_Steps_Footprints" transform="translate(${F2(x)} ${F2(y)})"><path id="Foot_Left" d="M6.5 0C10.5 0 12.4 4 12.2 9C12.1 12 11.4 14.5 10.8 17L2.2 17C1.2 14 0 11.5 0 8C0 3.5 2.5 0 6.5 0ZM2.6 19.5L10.6 19.5C10.6 23 9 25 6.5 25C4 25 2.6 23 2.6 19.5Z" fill="${c}"/><path id="Foot_Right" d="M21.5 3C25.5 3 28 6.5 28 11C28 14.5 26.8 17 25.8 20L17.2 20C16.6 17.5 15.9 15 15.8 12C15.6 7 17.5 3 21.5 3ZM17.4 22.5L25.4 22.5C25.4 26 24 28 21.5 28C19 28 17.4 26 17.4 22.5Z" fill="${c}"/></g>`,
heart:(x,y,c)=>`<path id="Icon_HeartRate_Heart" transform="translate(${F2(x)} ${F2(y)})" d="M14 26C5 19 0 14 0 7.8C0 3.2 3.4 0 7.5 0C10.2 0 12.6 1.4 14 3.8C15.4 1.4 17.8 0 20.5 0C24.6 0 28 3.2 28 7.8C28 14 23 19 14 26Z" fill="${c}"/>`,
battery:(x,y,p)=>`<g id="Icon_Battery_Cell" transform="translate(${F2(x)} ${F2(y)})"><rect id="Cell_Case" x="1.5" y="1.5" width="34" height="23" rx="6" fill="#151515"/><rect id="Cell_Tip" x="36.5" y="8" width="4" height="10" rx="2" fill="#151515"/><rect id="Cell_Level" x="5" y="5" width="${F2(27*p)}" height="16" rx="3" fill="#3BD16A"/></g>`,
flame:(x,y,c)=>`<g id="Icon_Calories_Flame" transform="translate(${F2(x)} ${F2(y)})"><path id="Flame_Outer" d="M13 0C15 7 25 11 25 20C25 26 20 30 13 30C6 30 1 26 1 20C1 14 6 11 8 6C9 10 10 12 12 13C12 8 11 4 13 0Z" fill="${c}"/><path id="Flame_Core" d="M13 16C14 20 18 21 18 24.500C18 27 16 28.500 13 28.500C10 28.500 8 27 8 24.500C8 21.500 11 20 13 16Z" fill="#FFC61A"/></g>`,
auto:(x,y,s)=>`<g id="Auto_Rickshaw" transform="translate(${F2(x)} ${F2(y)}) scale(${s})"><circle id="Wheel_RearFar" cx="27" cy="44" r="6" fill="#3A3A3A"/><path id="Cabin_Interior" d="M8 31C8 17 13 9 25 9H55L60 31Z" fill="#2B2B2B"/><path id="Rear_Seat" d="M10 31V20Q10 17 13 17H20Q22 17 22 20V31Z" fill="#1C8B3C"/><path id="Windshield" d="M56.500 9.500L63 10L65.500 26L58.500 30Z" fill="#D6F3FA" stroke="#151515" stroke-width="2" stroke-linejoin="round"/><path id="Canopy" d="M2.500 33C1.500 13 9 2.500 25 2.500H58Q65 2.500 65 9V12H55V10H25C14 10 9 17 9 33Z" fill="#FFE27A" stroke="#151515" stroke-width="2.200" stroke-linejoin="round"/><path id="Pillar" d="M40 10V31" fill="none" stroke="#151515" stroke-width="3"/><path id="Handlebar" d="M50 23L57 21" fill="none" stroke="#D9D9D9" stroke-width="2.200" stroke-linecap="round"/><path id="Body" d="M2 31H55C60 31 62 27 66 25.500Q72 24 73.500 30L74 40H2Z" fill="#1C8B3C" stroke="#151515" stroke-width="2.200" stroke-linejoin="round"/><path id="Body_Skirt" d="M1 38H75V41.500Q75 43.500 73 43.500H1Z" fill="#151515"/><circle id="Wheel_Rear" cx="15" cy="44" r="7.400" fill="#151515"/><circle id="Wheel_Front" cx="65" cy="44.500" r="6.800" fill="#151515"/><circle id="Hub_Rear" cx="15" cy="44" r="2.800" fill="#D0D0D0"/><circle id="Hub_Front" cx="65" cy="44.500" r="2.500" fill="#D0D0D0"/><circle id="Headlamp" cx="71" cy="30" r="3.200" fill="#FFF6C8" stroke="#151515" stroke-width="1.400"/></g>`,
flag:(x,y,done)=>{let q='';if(done){q=`<rect id="Flag_Plate" x="1" y="0" width="26" height="21" fill="#FFFFFF" stroke="#151515" stroke-width="2"/><path id="Flag_Chequers" d="${[0,1,2,3,4,5,6,7,8,9,10,11].filter(i=>(i%4+(i>>2))%2==0).map(i=>`M${1+i%4*6.5} ${(i>>2)*7}h6.5v7h-6.5z`).join('')}" fill="#151515"/>`}else q='<path id="Flag_Pennant" d="M1 0L27 10L1 20Z" fill="#E3261A" stroke="#151515" stroke-width="2" stroke-linejoin="round"/>';return`<g id="Finish_Flag" transform="translate(${F2(x)} ${F2(y)})">${q}<rect id="Flag_Pole" x="-2" y="-4" width="4" height="50" rx="2" fill="#151515"/></g>`}};
function FACE(o,MW){
const C={k:'#151515',y:'#FFC61A',g:'#1C8B3C',red:'#E3261A',led:'#FF4A36',led2:'#FF6B57'},{W,H,L}=o,cx=W/2,cy=H/2,rd=W==H,aod=o.mode=='aod',it=o.mode=='int',G=[],texts=[],CP='Chakra Petch';
const tx=(host,name,s,size,x,y,col,a='middle',tr=0)=>texts.push({host,name,s,size,fam:CP,x,y,col,a,tr});
const shape=i=>rd?`<circle cx="${cx}" cy="${cy}" r="${cx-i}"`:`<rect x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" rx="${Math.max(78-i,20)}"`;
if(aod)G.push(`<g id="BG_AOD_Black">${shape(0)} fill="#000000"/></g>`);
else{
 const scr=(rd?[0,45,90,135,180,225,270,315].map(a=>[cx+218.5*Math.sin(a*Math.PI/180),cy-218.5*Math.cos(a*Math.PI/180),a]):[[cx,14.5,0],[W-14.5,cy,90],[cx,H-14.5,20],[14.5,cy,60],[33.1,33.1,45],[W-33.1,33.1,135],[33.1,H-33.1,135],[W-33.1,H-33.1,45]]).map(([x,y,a],i)=>{const r=(a+25)*Math.PI/180,dx=3.4*Math.cos(r),dy=3.4*Math.sin(r);return`<g id="Screw_${i+1}"><circle id="Screw_Head" cx="${F2(x)}" cy="${F2(y)}" r="5.2" fill="#E4E4E4" stroke="${C.k}" stroke-width="1.600"/><path id="Screw_Slot" d="M${F2(x-dx)} ${F2(y-dy)}L${F2(x+dx)} ${F2(y+dy)}" fill="none" stroke="${C.k}" stroke-width="1.600"/></g>`}).join('');
 G.push(`<g id="Outer_Ring_MeterHousing"><defs><linearGradient id="Grad_Housing" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="${H}"><stop offset="0" stop-color="#FFDC55"/><stop offset="1" stop-color="#F2AC00"/></linearGradient></defs><g id="Housing_Base">${shape(0)} fill="url(#Grad_Housing)"/></g><g id="Housing_BlackEdge">${shape(2)} fill="none" stroke="${C.k}" stroke-width="4"/></g></g>`);
 G.push(`<g id="Outer_Ring_Stripes"><g id="BG_MeterFace">${shape(30)} fill="${C.y}"/></g><g id="Stripe_Green">${shape(26)} fill="none" stroke="${C.g}" stroke-width="7"/></g><g id="Stripe_Red">${shape(31.5)} fill="none" stroke="${C.red}" stroke-width="4"/></g></g>`);
 G.push(`<g id="Housing_Screws">${scr}</g>`)}
// top rows
if(aod)tx('', 'Date_DayDate_Value','MON 23',26,cx,L.dy,'#B5B5B5','middle',2);
else{tx('', 'Date_DayDate_Value','MON 23',26,cx,L.dy,C.k,'middle',2);
 const hw=MW('72',24,CP,0),bw=MW('82%',24,CP,0),g=24,t=28+8+hw+g+41+8+bw;let x=cx-t/2,y=L.ry;
 G.push(`<g id="Complication_HeartRate">${ICON.heart(x,y-22,C.red)}</g>`);tx('Complication_HeartRate','HeartRate_Value','72',24,x+36,y,C.k,'start');x+=36+hw+g;
 G.push(`<g id="Complication_Battery">${ICON.battery(x,y-22,.82)}</g>`);tx('Complication_Battery','Battery_Value','82%',24,x+49,y,C.k,'start')}
// time
const [x0,y0,x1,y1]=L.win,{dh,dw,dt,dg}=L,ts='10:08',cw=dt*1.7,tot=4*dw+cw+4*dg;let x=cx-tot/2-dh*.035+(aod?-(dw-dt)/2+1:0),top=(y0+y1)/2-dh/2,tm='';
const t2=aod?dt*.62:dt,lit=aod?'#FF6B57':C.led;
[...ts].forEach((c,i)=>{if(c==':'){const r=aod?4:dt*.52;tm+='<g id="Time_Colon_LED">'+[.3,.7].map((f,j)=>`<circle id="${j?'Dot_Bottom':'Dot_Top'}" cx="${F2(x+cw/2+dh*(1-f)*.07)}" cy="${F2(top+dh*f)}" r="${F2(r)}" fill="${lit}"/>`).join('')+'</g>';x+=cw+dg}else{tm+=digit(c,x,top,dw,dh,t2,`Time_Digit_${i+1}_${c}`,lit,aod?null:'#31100C');x+=dw+dg}});
G.push(`<g id="Time_Digital">${aod?'':`<g id="Time_LEDWindow"><rect id="Window_Frame" x="${x0-4}" y="${y0-4}" width="${x1-x0+8}" height="${y1-y0+8}" rx="24" fill="${C.k}"/><rect id="Window_Glass" x="${x0}" y="${y0}" width="${x1-x0}" height="${y1-y0}" rx="20" fill="#0A0A0A" stroke="#4A4A4A" stroke-width="1.500"/></g>`}<g id="Time_LED_Segments">${tm}</g></g>`);
// road
const fr=Math.min(o.steps/o.goal,1),[a0,a1,ay]=L.road,n=20,lw=(a1-a0)/n,on=Math.round(fr*n);let lamps='';
for(let i=0;i<n;i++){lamps+=`<rect id="Lamp_${i+1}" x="${F2(a0+i*lw+2)}" y="${ay+5}" width="${F2(lw-4)}" height="8" rx="2" fill="${i<on?(aod?'#A83A2E':C.led):aod?'#3A1611':'#5A241D'}"/>`}
const ax=a0+fr*(a1-a0-76)-1;
G.push(`<g id="Steps_Road">${aod?'':`<rect id="Road_Bed" x="${a0-8}" y="${ay}" width="${a1-a0+16}" height="18" rx="9" fill="${C.k}"/>`}<g id="Road_Lamps">${lamps}</g>${aod?'':ICON.flag(a1+3,ay-44,fr>=1)+ICON.auto(ax,ay-51,1)}</g>`);
// readouts
const sv=o.steps.toLocaleString('en-US'),kc=''+Math.floor(o.steps*.045),km=(o.steps*.00072).toFixed(1)+' KM',y=L.wy,wh=48;
if(aod){const sw=MW(sv,26,CP,0),s0=cx-(36+sw)/2;G.push(`<g id="Complication_Steps">${ICON.steps(s0,y+7,'#B5463A')}</g>`);tx('Complication_Steps','Steps_Value',sv,26,s0+36,y+30,'#FF6B57','start')}
else{const box=(id,a,b)=>`<rect id="${id}" x="${a}" y="${y}" width="${b-a}" height="${wh}" rx="12" fill="#0A0A0A" stroke="${it?'#FFFFFF':C.k}" stroke-width="${it?3:2}"/>`,[p0,p1,q0,q1]=L.wins,sw=MW(sv,26,CP,0),kw=MW(kc,26,CP,0),s0=(p0+p1)/2-(36+sw)/2,k0=(q0+q1)/2-(34+kw)/2;
 G.push(`<g id="Complication_Steps">${box('Steps_Window',p0,p1)}${ICON.steps(s0,y+10,C.led2)}</g>`);tx('Complication_Steps','Steps_Value',sv,26,s0+36,y+33.5,C.led2,'start');
 G.push(`<g id="Complication_Calories">${box('Calories_Window',q0,q1)}${ICON.flame(k0,y+9,C.led2)}</g>`);tx('Complication_Calories','Calories_Value',kc,26,k0+34,y+33.5,C.led2,'start');
 if(it){const w=L.pill;G.push(`<g id="Trip_Complete"><rect id="Pill" x="${cx-w/2}" y="${y+wh+6}" width="${w}" height="32" rx="16" fill="#0E6B2A" stroke="${C.k}" stroke-width="2"/></g>`);tx('Trip_Complete','TripComplete_Label','TRIP COMPLETE',22,cx,y+wh+30,'#FFFFFF','middle',0)}
 else tx('Complication_Steps','Steps_Distance_Km',km,24,cx,y+wh+30,C.k,'middle',1)}
return{W,H,name:o.name,texts,svg:`<g id="${o.name}">${G.join('')}</g>`}}
const RL={dy:72,ry:108,win:[68,124,398,234],dh:90,dw:60,dt:15,dg:9,road:[80,380,298],wy:324,wins:[92,229,237,374],pill:180},RD={W:466,H:466,steps:6842,goal:10000};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},
{...RD,mode:'aod',name:'Always-On / Ambient State',L:{...RL,dy:128,win:[60,150,406,266],road:[80,386,288],wy:324,dh:100,dw:66,dg:11,dt:17}},
{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,L:RL},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,goal:10000,L:{dy:74,ry:111,win:[48,128,342,234],dh:84,dw:54,dt:13.5,dg:8,road:[58,318,296],wy:326,wins:[48,191,199,342],pill:180}}];
if(typeof module!=='undefined')module.exports={FACE,SPECS};
