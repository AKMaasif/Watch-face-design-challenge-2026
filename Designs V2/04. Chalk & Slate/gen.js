const F2=n=>(+n).toFixed(2).replace(/\.?0+$/,'');
// original school-hand skeletons, unit height
const E=(x,y,a,b)=>{const k=.5523;return`M${x} ${y-b}C${x-a*k} ${y-b} ${x-a} ${y-b*k} ${x-a} ${y}C${x-a} ${y+b*k} ${x-a*k} ${y+b} ${x} ${y+b}C${x+a*k} ${y+b} ${x+a} ${y+b*k} ${x+a} ${y}C${x+a} ${y-b*k} ${x+a*k} ${y-b} ${x} ${y-b}`};
const LN=(a,b,c,d)=>`M${a} ${b}C${a+(c-a)/3} ${b+(d-b)/3} ${a+(c-a)*2/3} ${b+(d-b)*2/3} ${c} ${d}`;
const DIG={0:[.56,["M.28 0C.06 0 0 .2 0 .5C0 .8 .06 1 .28 1C.5 1 .56 .8 .56 .5C.56 .2 .5 0 .28 0"]],
1:[.3,["M.02 .2C.1 .16 .17 .09 .2 0C.2 .33 .2 .66 .2 1"]],
2:[.54,["M.02 .24C.02 .08 .13 0 .27 0C.42 0 .52 .09 .52 .24C.52 .5 .2 .68 .02 1C.2 1 .36 1 .54 1"]],
3:[.54,["M.02 .14C.07 .04 .16 0 .26 0C.41 0 .5 .09 .5 .23C.5 .37 .41 .46 .22 .46C.43 .46 .54 .57 .54 .73C.54 .9 .42 1 .26 1C.14 1 .04 .95 0 .85"]],
4:[.58,["M.42 1C.42 .66 .42 .33 .42 0C.28 .24 .14 .48 0 .7C.2 .7 .4 .7 .58 .7"]],
5:[.54,["M.5 0C.36 0 .22 0 .08 0C.07 .15 .06 .29 .04 .44C.11 .38 .18 .36 .27 .36C.44 .36 .54 .48 .54 .67C.54 .88 .42 1 .25 1C.13 1 .04 .95 0 .86"]],
6:[.54,["M.44 .02C.18 .1 0 .36 0 .68C0 .88 .11 1 .27 1C.43 1 .54 .88 .54 .69C.54 .52 .43 .4 .28 .4C.14 .4 .04 .49 .01 .62"]],
7:[.54,["M0 0C.18 0 .36 0 .54 0C.4 .32 .24 .64 .18 1"]],
8:[.56,["M.28 .46C.12 .44 .04 .35 .04 .23C.04 .09 .14 0 .28 0C.42 0 .52 .09 .52 .23C.52 .35 .44 .44 .28 .46C.1 .49 0 .59 0 .73C0 .9 .11 1 .28 1C.45 1 .56 .9 .56 .73C.56 .59 .46 .49 .28 .46"]],
9:[.54,["M.53 .36C.5 .52 .4 .6 .27 .6C.11 .6 0 .48 0 .31C0 .12 .11 0 .27 0C.43 0 .54 .12 .54 .32C.54 .64 .36 .9 .1 .98"]]};
function samp(d,ox,oy,s){const t=d.match(/[MC]|-?[\d.]+/g);let i=0,cur,out=[];while(i<t.length){if(t[i]=='M'){cur=[+t[i+1],+t[i+2]];out.push(cur);i+=3;continue}if(t[i]=='C')i++;const a=cur,n=t.slice(i,i+6).map(Number);i+=6;for(let k=1;k<=14;k++){const u=k/14,v=1-u;out.push([0,1].map(j=>v*v*v*a[j]+3*v*v*u*n[j]+3*v*u*u*n[2+j]+u*u*u*n[4+j]))}cur=[n[4],n[5]]}return out.map(([x,y])=>[ox+x*s,oy+y*s])}
function even(p,st){const o=[p[0]];let acc=0;for(let i=1;i<p.length;i++){let a=p[i-1],b=p[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]);while(l>0&&acc+l>=st){const t=(st-acc)/l;a=[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];o.push(a);l=Math.hypot(b[0]-a[0],b[1]-a[1]);acc=0}acc+=l}const e=p[p.length-1],q=o[o.length-1];if(Math.hypot(e[0]-q[0],e[1]-q[1])>.5)o.push(e);return o}
function RNG(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const poly=p=>'M'+p.map(q=>F2(q[0])+' '+F2(q[1])).join('L')+'Z';
const line=p=>'M'+p.map(q=>F2(q[0])+' '+F2(q[1])).join('L');
// chalk stroke: rough edged ribbon, slate grain showing through, loose dust
function chalk(pts,w,R,col,id,slate,grain=1){const p=even(pts,2),n=p.length,cl=Math.hypot(p[0][0]-p[n-1][0],p[0][1]-p[n-1][1])<3;
 const N=p.map((q,i)=>{const a=p[i>0?i-1:cl?n-2:0],b=p[i<n-1?i+1:cl?1:n-1],dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1;return[-dy/l,dx/l,dx/l,dy/l]});
 const rough=Math.min(1.1,w*.09),A=[],B=[];let ja=0,jb=0;
 p.forEach((q,i)=>{ja=ja*.35+(R()-.5)*2*rough;jb=jb*.35+(R()-.5)*2*rough;const a=w/2+ja,b=w/2+jb,m=N[i];A.push([q[0]+m[0]*a,q[1]+m[1]*a]);B.push([q[0]-m[0]*b,q[1]-m[1]*b])});
 const cap=(i,s)=>{const q=p[i],m=N[i],o=[];for(let k=1;k<8;k++){const t=k/8*Math.PI,c=Math.cos(t)*s,e=Math.sin(t)*s,r=w/2*(.9+R()*.16);o.push([q[0]+m[0]*r*c+m[2]*r*e,q[1]+m[1]*r*c+m[3]*r*e])}return o};
 const d=cl?poly([...A,A[0],B[0],...B.slice().reverse()]):poly([...A,...cap(n-1,1),...B.slice().reverse(),...cap(0,-1)]);
 let fl='',du='';if(grain){const k=Math.round(n*w*.085*grain);for(let z=0;z<k;z++){const i=Math.floor(R()*n),u=(R()*2-1),off=(Math.abs(u)**.65)*Math.sign(u)*(w/2-.4),m=N[i],x=p[i][0]+m[0]*off,y=p[i][1]+m[1]*off,l=.5+R()*1.7,t=.3+R()*.5,an=.5+R()*.7,c=Math.cos(an),s=Math.sin(an);fl+=poly([[x-l*c,y-l*s],[x+t*s,y-t*c],[x+l*c,y+l*s],[x-t*s,y+t*c]])}
  const e=Math.round(n*.07*grain);for(let z=0;z<e;z++){const i=Math.floor(R()*n),s=R()<.5?-1:1,off=(w/2+1+R()*R()*5)*s,m=N[i],x=p[i][0]+m[0]*off,y=p[i][1]+m[1]*off,r=.4+R()*.6;du+=poly([[x-r,y],[x,y-r],[x+r,y],[x,y+r]])}}
 return`<g id="${id}"><path id="Chalk_Body" d="${d}" fill="${col}"/>`+(fl?`<path id="Chalk_Grain" d="${fl}" fill="${slate}" fill-opacity="0.62"/>`:'')+(du?`<path id="Chalk_Dust" d="${du}" fill="${col}" fill-opacity="0.6"/>`:'')+'</g>'}
function digit(c,x,y,h,w,R,id,col,slate){return`<g id="${id}">`+DIG[c][1].map((d,i)=>chalk(samp(d,x,y,h),w,R,col,'Stroke_'+(i+1),slate)).join('')+'</g>'}
function CHALK(o,MW){
const C={sl:'#1D2A24',ch:'#F6F3E8',pk:'#FF78B4',pk2:'#FFB3D4',wd:'#6A411F',wl:'#DDAA72'},{W,H,L}=o,cx=W/2,cy=H/2,rd=W==H,aod=o.mode=='aod',it=o.mode=='int',R=RNG(17),G=[],texts=[],FN='Mali';
const tx=(host,name,s,size,x,y,col,a='middle',tr=0)=>texts.push({host,name,s,size,fam:FN,x,y,col,a,tr});
const shape=i=>rd?`<circle cx="${cx}" cy="${cy}" r="${cx-i}"`:`<rect x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" rx="${Math.max(78-i,20)}"`;
const bord=(i,n)=>{const p=[];if(rd){for(let k=0;k<=n;k++){const a=k/n*6.2832;p.push([cx+(cx-i)*Math.sin(a),cy-(cx-i)*Math.cos(a),a])}return p}const r=78-i,a=W/2-78,b=H/2-78,q=r*Math.PI/2,tot=4*(a+b+q);for(let k=0;k<=n;k++){let d=k/n*tot;const S=[[a,0],[q,1],[2*b,2],[q,3],[2*a,4],[q,5],[2*b,6],[q,7],[a+1,8]];for(const[l,j]of S){if(d<=l){if(j==0)p.push([cx+d,i]);else if(j==2)p.push([W-i,cy-b+d]);else if(j==4)p.push([cx+a-d,H-i]);else if(j==6)p.push([i,cy+b-d]);else if(j==8)p.push([cx-a+d,i]);else{const th=d/r+(j-1)/2*Math.PI/2;p.push([cx+(j<4?a:-a)+r*Math.sin(th),cy+(j==1||j==7?-b:b)-r*Math.cos(th)])}break}d-=l}}return p};
if(aod)G.push(`<g id="BG_AOD_Black">${shape(0)} fill="#000000"/></g>`);
else{
 G.push(`<g id="BG_Slate"><defs><linearGradient id="Grad_Slate" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="${W*.5}" y2="${H}"><stop offset="0" stop-color="#2C3E35"/><stop offset="1" stop-color="#15201A"/></linearGradient><linearGradient id="Grad_Wood" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="${W}" y2="${H}"><stop offset="0" stop-color="#D39A5E"/><stop offset="0.5" stop-color="#B27A43"/><stop offset="1" stop-color="#87562B"/></linearGradient></defs><g id="Slate_Base">${shape(20)} fill="url(#Grad_Slate)"/></g></g>`);
 let sm='';for(const[x,y,l,op]of[[-120,-128,150,.05],[-10,-146,120,.035],[-150,62,180,.04],[20,96,130,.045],[-70,150,140,.035]]){const p=[];for(let k=0;k<=12;k++)p.push([cx+(x+k*l/12)*(rd?1:.85),cy+y+4*Math.sin(k/2+x)]);sm+=`<path id="Smudge_${sm.split('<path').length}" d="${line(p)}" fill="none" stroke="#F6F3E8" stroke-opacity="${op}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>`}
 let du='';for(let k=0;k<70;k++){const a=R()*6.283,r=(cx-32)*Math.sqrt(R()),x=cx+r*Math.cos(a),y=cy+r*Math.sin(a)*(rd?1:H/W),s=.4+R()*.8;du+=poly([[x-s,y],[x,y-s],[x+s,y],[x,y+s]])}
 G.push(`<g id="Slate_EraserSmudges">${sm}</g><path id="Slate_ChalkDust" d="${du}" fill="#F6F3E8" fill-opacity="0.35"/>`);
 let gr=['',''],ph;[5,8.5,12,15,18.5,22].forEach((i,j)=>{ph=R()*6;const n=180,p=bord(i,n).map((q,k)=>{const v=1.3*Math.sin(k/n*6.2832*4+ph)+.5*Math.sin(k/n*6.2832*11+ph*2),dx=q[0]-cx,dy=q[1]-cy,l=Math.hypot(dx,dy);return[q[0]-dx/l*v,q[1]-dy/l*v]});gr[j%2]+=line(p.slice(0,-1))+'Z'});
 const at=rd?[45,135,225,315].map(a=>[cx+218.5*Math.sin(a*Math.PI/180),cy-218.5*Math.cos(a*Math.PI/180)]):[[32.5,32.5],[W-32.5,32.5],[32.5,H-32.5],[W-32.5,H-32.5]],kn=rd?[70,196,292].map(a=>[cx+219*Math.sin(a*Math.PI/180),cy-219*Math.cos(a*Math.PI/180),a]):[[265,14,0],[130,H-14,0],[14,250,90]];
 G.push(`<g id="Outer_Ring_WoodenFrame"><g id="Frame_Wood">${shape(14)} fill="none" stroke="url(#Grad_Wood)" stroke-width="28"/></g><path id="Frame_Grain_Dark" d="${gr[0]}" fill="none" stroke="${C.wd}" stroke-opacity="0.5" stroke-width="1.1"/><path id="Frame_Grain_Light" d="${gr[1]}" fill="none" stroke="${C.wl}" stroke-opacity="0.6" stroke-width="1.1"/><g id="Frame_Knots">${kn.map(([x,y,a],i)=>`<g id="Knot_${i+1}" transform="rotate(${a} ${F2(x)} ${F2(y)})"><ellipse id="Knot_Ring" cx="${F2(x)}" cy="${F2(y)}" rx="8" ry="3.4" fill="#9A6533" stroke="${C.wd}" stroke-width="1.200"/><ellipse id="Knot_Core" cx="${F2(x)}" cy="${F2(y)}" rx="3.600" ry="1.400" fill="${C.wd}"/></g>`).join('')}</g><g id="Frame_OuterEdge">${shape(1.5)} fill="none" stroke="${C.wd}" stroke-width="3"/></g><g id="Frame_InnerLip">${shape(28)} fill="none" stroke="#55331A" stroke-width="4"/></g><g id="Frame_InnerShadow">${shape(31.5)} fill="none" stroke="#000000" stroke-opacity="0.28" stroke-width="4"/></g><g id="Frame_BrassPegs">${at.map(([x,y],i)=>`<g id="Peg_${i+1}"><circle id="Peg_Head" cx="${F2(x)}" cy="${F2(y)}" r="5.400" fill="#D9B262" stroke="#55331A" stroke-width="1.400"/><circle id="Peg_Shine" cx="${F2(x-1.5)}" cy="${F2(y-1.5)}" r="1.700" fill="#FFF0C0"/></g>`).join('')}</g></g>`)}
const ln=(x0,x1,y,w,col,id,wb=1.5)=>chalk(Array.from({length:24},(_,k)=>[x0+(x1-x0)*k/23,y+wb*Math.sin(k/4)]),w,R,col,id,C.sl,.8);
// date
const dw=MW('Mon 23',28,FN,1);
tx(aod?'':'Date_DayDate','Date_DayDate_Value','Mon 23',28,cx,L.dy,aod?'#B9BCB2':C.ch,'middle',1);
if(!aod)G.push(`<g id="Date_DayDate">${ln(cx-dw/2-4,cx+dw/2+4,L.dy+11,4.6,C.pk,'Date_PinkUnderline')}</g>`);
// time
const ts='10:08',h=L.th,w=aod?6:L.w,adv=[...ts].map(c=>c==':'?w*1.1:DIG[c][0]*h),tot=adv.reduce((a,b)=>a+b)+L.gap*4;let x=cx-tot/2,tm='';
[...ts].forEach((c,i)=>{const col=i>2?(aod?'#E87BAF':C.pk):(aod?'#D9D7CC':C.ch);
 if(c==':')tm+=`<g id="Time_Colon_ChalkDots">${[.31,.71].map((f,j)=>{const X=x+adv[i]/2,Y=L.ty+h*f;return chalk(Array.from({length:25},(_,k)=>[X+(aod?2.6:w*.3)*Math.cos(k/12*Math.PI),Y+(aod?2.6:w*.3)*Math.sin(k/12*Math.PI)]),aod?5.4:w*.64,R,col,j?'Dot_Bottom':'Dot_Top',C.sl,aod?0:1)}).join('')}</g>`;
 else tm+=aod?`<g id="Time_Digit_${i+1}_${c}">${DIG[c][1].map((d,j)=>chalk(samp(d,x,L.ty,h),w,R,col,'Stroke_'+(j+1),'#000000',.5)).join('')}</g>`:digit(c,x,L.ty,h,w,R,`Time_Digit_${i+1}_${c}`,col,C.sl);
 x+=adv[i]+L.gap});
G.push(`<g id="Time_Digital_Chalk">${tm}</g>`);
// tallies: 20 marks, 500 steps each
const n=Math.min(o.steps/500,20),nf=Math.floor(n),pt=n-nf,gw=L.gw,gg=L.gg,th=L.tht,t0=cx-(4*gw+3*gg)/2;let gh='',tl='',tip=null;
for(let k=0;k<20;k++){const g=k/5|0,m=k%5,gx=t0+g*(gw+gg),a=m<4?[gx+5+m*(gw-10)/3+(R()-.5)*2,L.tal+(R()-.5)*3]:[gx-5,L.tal+th*.78],b=m<4?[a[0]+(R()-.5)*4,L.tal+th+(R()-.5)*3]:[gx+gw+5,L.tal+th*.2],on=k<nf,part=k==nf&&pt>0;
 const f=on?1:part?pt:0,p=Array.from({length:8},(_,q)=>[a[0]+(b[0]-a[0])*q/7*f,a[1]+(b[1]-a[1])*q/7*f]);
 if(f<1)gh+=line([a,b]);
 if(f){const cur=it?k>14:g==(nf/5|0);tl+=chalk(p,aod?3:m<4?6:6.4,R,cur?(aod?'#A85A80':C.pk):(aod?'#8F9189':C.ch),'Tally_'+(k+1),C.sl,aod?0:1);if(part)tip=p[7]}}
let ex='';if(tip&&!aod)ex=`<g id="Steps_ChalkStick_Pink" transform="translate(${F2(tip[0]+1)} ${F2(tip[1])}) rotate(${L.sa||52})"><path id="Stick_Body" d="M3 -6L46 -8Q49.500 0 46 8L3 6Q-1.500 0 3 -6Z" fill="${C.pk}"/><path id="Stick_Shade" d="M4 1.500L47.500 2.500Q47.500 5.500 46 8L3 6Q1.500 4 4 1.500Z" fill="#DB4F8E"/><path id="Stick_WornTip" d="M3 -6Q-1.500 0 3 6Q7 0 3 -6Z" fill="${C.pk2}"/><path id="Stick_Highlight" d="M9 -3.400L42 -4.600" fill="none" stroke="${C.pk2}" stroke-width="2.200" stroke-linecap="round"/></g>`;
if(it){const p=[];for(let k=0;k<=64;k++){const a=-2+k/64*6.6,c=Math.cos(a),e=Math.sin(a),q=.42;p.push([cx+(162+k*.06)*Math.sign(c)*Math.abs(c)**q,L.tal+th/2+(31+k*.03)*Math.sign(e)*Math.abs(e)**q])}ex+=chalk(p.map((q,k)=>[q[0],q[1]+(k/64-.5)*3]),4,R,C.pk,'Goal_TeacherCircle',C.sl,.6)}
// steps
const sv=o.steps.toLocaleString('en-US'),sw=MW(sv,L.ss,FN,0),sx=cx-(37+sw)/2+(L.sx||0);
const foot=(x,y,c)=>`<g id="Icon_Steps_Footprints" transform="translate(${F2(x)} ${F2(y)})"><path id="Foot_Left" d="M6.5 0C10.5 0 12.4 4 12.2 9C12.1 12 11.4 14.5 10.8 17L2.2 17C1.2 14 0 11.5 0 8C0 3.5 2.5 0 6.5 0ZM2.6 19.5L10.6 19.5C10.6 23 9 25 6.5 25C4 25 2.6 23 2.6 19.5Z" fill="${c}"/><path id="Foot_Right" d="M21.5 3C25.5 3 28 6.5 28 11C28 14.5 26.8 17 25.8 20L17.2 20C16.6 17.5 15.9 15 15.8 12C15.6 7 17.5 3 21.5 3ZM17.4 22.5L25.4 22.5C25.4 26 24 28 21.5 28C19 28 17.4 26 17.4 22.5Z" fill="${c}"/></g>`,
heart=(x,y)=>`<path id="Icon_HeartRate_Heart" transform="translate(${F2(x)} ${F2(y)})" d="M14 26C5 19 0 14 0 7.8C0 3.2 3.4 0 7.5 0C10.2 0 12.6 1.4 14 3.8C15.4 1.4 17.8 0 20.5 0C24.6 0 28 3.2 28 7.8C28 14 23 19 14 26Z" fill="${C.pk}"/>`,
bat=(x,y)=>`<g id="Icon_Battery_Cell" transform="translate(${F2(x)} ${F2(y)})"><rect id="Cell_Case" x="1.500" y="1.500" width="34" height="23" rx="6" fill="none" stroke="${C.ch}" stroke-width="3"/><rect id="Cell_Tip" x="37" y="8" width="4" height="10" rx="2" fill="${C.ch}"/><rect id="Cell_Level" x="5.500" y="5.500" width="${F2(26*.82)}" height="15" rx="2.500" fill="${C.pk}"/></g>`;
G.push(`<g id="Complication_Steps"><g id="Steps_Tallies">${gh?`<path id="Tally_Guides" d="${gh}" fill="none" stroke="${C.ch}" stroke-opacity="${aod?.2:.24}" stroke-width="2.200" stroke-linecap="round"/>`:''}${tl}${ex}</g>${foot(sx,L.sy-25,aod?'#8F9189':C.ch)}</g>`);
tx('Complication_Steps','Steps_Value',sv,L.ss,sx+37,L.sy,aod?'#D9D7CC':C.ch,'start');
if(!aod){const bw=MW('82%',26,FN,0),hw=MW('72',26,FN,0),g=it?44:28,t=49+bw+g+36+hw,y=L.by;let x=cx-t/2;
 const bx=(id,x0,x1)=>it?chalk([[x0,y-34],[x1,y-35],[x1+1,y+9],[x0+1,y+10],[x0,y-34]],3.4,R,C.ch,id,C.sl,.5):'';
 G.push(`<g id="Complication_Battery">${bx('Battery_ChalkBox',x-11,x+49+bw+11)}${bat(x,y-22.5)}</g>`);tx('Complication_Battery','Battery_Value','82%',26,x+49,y,C.ch,'start');x+=49+bw+g;
 G.push(`<g id="Complication_HeartRate">${bx('HeartRate_ChalkBox',x-11,x+36+hw+11)}${heart(x,y-22.5)}</g>`);tx('Complication_HeartRate','HeartRate_Value','72',26,x+36,y,C.ch,'start');
 if(it){G.push(`<g id="Goal_Done"></g>`);tx('','Goal_Label','Goal done!',24,cx,L.gy,C.pk,'middle',0)}}
return{W,H,name:o.name,texts,svg:`<g id="${o.name}">${G.join('').replace('<g id="Goal_Done"></g>','')}</g>`}}
const RL={sa:40,dy:90,ty:125,th:110,w:15,gap:22,tal:262,tht:46,gw:52,gg:22,sy:347,ss:30,sx:-14,by:396},RD={W:466,H:466,steps:6842,goal:10000};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},
{...RD,mode:'aod',name:'Always-On / Ambient State',L:{...RL,dy:112,ty:146,th:116,tal:290,tht:42,sy:378,sx:0}},
{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,L:{...RL,dy:76,ty:102,th:92,w:14,gap:21,tal:226,tht:40,sx:0,sy:316,ss:28,by:365,gy:411}},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,goal:10000,L:{...RL,dy:86,ty:122,th:96,w:14,gap:18,tal:254,gw:46,gg:19,sy:340,by:392}}];
if(typeof module!=='undefined')module.exports={CHALK,SPECS};
