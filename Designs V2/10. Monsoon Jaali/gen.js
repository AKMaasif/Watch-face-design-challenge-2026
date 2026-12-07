// Monsoon Jaali. One scalloped arch in a wet sandstone screen: ten cusps drip the rain forecast, a creeper grows with steps. Editable vectors + live type.
const F2=n=>+(+n).toFixed(2);
const PALE='#F1FAF6',AQ='#A9E6DC',LF='#57C24A',LH='#9BE873',LD='#236B2E',STM='#3F8F3A';
const dropPath=(x,y,s)=>`M${F2(x)} ${F2(y)}C${F2(x+2*s)} ${F2(y+5*s)} ${F2(x+5*s)} ${F2(y+8*s)} ${F2(x+5*s)} ${F2(y+11.5*s)}C${F2(x+5*s)} ${F2(y+14.6*s)} ${F2(x+2.8*s)} ${F2(y+16.5*s)} ${F2(x)} ${F2(y+16.5*s)}C${F2(x-2.8*s)} ${F2(y+16.5*s)} ${F2(x-5*s)} ${F2(y+14.6*s)} ${F2(x-5*s)} ${F2(y+11.5*s)}C${F2(x-5*s)} ${F2(y+8*s)} ${F2(x-2*s)} ${F2(y+5*s)} ${F2(x)} ${F2(y)}Z`;
const drop=(id,x,y,s)=>`<g id="${id}"><path id="Drop_Body" d="${dropPath(x,y,s)}" fill="#BFF3EA" stroke="#0E2A30" stroke-width="1.200"/><path id="Drop_Shade" d="M${F2(x+3.4*s)} ${F2(y+9*s)}C${F2(x+4*s)} ${F2(y+13.5*s)} ${F2(x+1*s)} ${F2(y+15.6*s)} ${F2(x-1.5*s)} ${F2(y+15*s)}" stroke="#4FB5B0" stroke-width="${F2(1.5*s)}" stroke-linecap="round" fill="none"/><circle id="Drop_Glint" cx="${F2(x-1.8*s)}" cy="${F2(y+9.6*s)}" r="${F2(1.3*s)}" fill="#FFFFFF"/></g>`;
const leaf=(id,x,y,s,a,line)=>{const B='M0 0C-11 -3 -15 -14 -10 -22C-7 -27 -3 -29 0 -35C3 -29 7 -27 10 -22C15 -14 11 -3 0 0Z',H='M0 0C11 -3 15 -14 10 -22C7 -27 3 -29 0 -35Z',R='M0 0V-27M0 -8L-6.500 -14M0 -8L6.500 -14M0 -15L-5 -20M0 -15L5 -20';return`<g id="${id}" transform="translate(${F2(x)} ${F2(y)}) rotate(${F2(a)}) scale(${s})">`+(line?`<path id="Leaf_Outline" d="${B}" fill="none" stroke="#4C8A57" stroke-width="2.600"/>`:`<path id="Leaf_Blade" d="${B}" fill="${LF}" stroke="#123A1B" stroke-width="1.600"/><path id="Leaf_Light" d="${H}" fill="${LH}"/><path id="Leaf_Veins" d="${R}" stroke="${LD}" stroke-width="1.700" stroke-linecap="round" fill="none"/>`)+'</g>'};
const bloom=(id,x,y,s)=>`<g id="${id}" transform="translate(${F2(x)} ${F2(y)}) scale(${s})">${[0,72,144,216,288].map((a,i)=>`<path id="Jasmine_Petal_${i+1}" transform="rotate(${a})" d="M0 0C-9 -5 -10 -17 0 -22C10 -17 9 -5 0 0Z" fill="#FFFDF4" stroke="#C9DDBE" stroke-width="1.200"/>`).join('')}<circle id="Jasmine_Heart" r="4.600" fill="#F2C94C"/></g>`;
function MONSOON(o,MW){const{W,H,L}=o,cx=W/2,rd=W==H,aod=o.mode=='aod',it=o.mode=='int',G=[],D=[],texts=[],FT='Unbounded',FS='Sora';
let seed=77;const R=(a,b)=>{seed=(seed*16807)%2147483647;return a+(b-a)*seed/2147483647};
const tx=(host,name,s,size,x,y,col,a='middle',x2={})=>texts.push({host,name,s,size,fam:FS,wt:600,x,y,col,a,tr:0,...x2});
// ---- scalloped arch
const nodes=[...Array(12)].map((_,k)=>{const t=Math.PI*(1-k/11);return[cx+L.rx*Math.cos(t),L.sp-L.ryA*Math.sin(t)]});
const archP=(e)=>{let d=`M${F2(cx-L.rx-e)} ${F2(L.sill)}V${F2(L.sp)}`;const N=nodes.map(([x,y])=>{const q=Math.hypot(x-cx,y-L.sp)||1;return[x+(x-cx)/q*e,y+(y-L.sp)/q*e]});
 for(let k=1;k<12;k++){const[a,b]=N[k-1],[x,y]=N[k],c=Math.hypot(x-a,y-b);if(k==6){d+=`C${F2(a-3)} ${F2(b-14)} ${F2(cx-9)} ${F2(b-15)} ${F2(cx)} ${F2(b-30)}C${F2(cx+9)} ${F2(b-15)} ${F2(x+3)} ${F2(b-14)} ${F2(x)} ${F2(y)}`}else d+=`A${F2(c*.54)} ${F2(c*.54)} 0 0 1 ${F2(x)} ${F2(y)}`}
 return d+`V${F2(L.sill)}Z`};
const inArch=(x,y,m)=>{if(y>L.sill+m)return false;if(y>L.sp)return Math.abs(x-cx)<L.rx+m;const q=Math.hypot((x-cx)/(L.rx+m+L.bul),(y-L.sp)/(L.ryA+m+L.bul));return q<1||(Math.abs(x-cx)<13+m&&y>L.sp-L.ryA-24-m)};
const inFace=(x,y,m)=>{if(rd)return Math.hypot(x-cx,y-H/2)<cx-m;const r=78-m,dx=Math.max(Math.abs(x-cx)-(cx-m-r),0),dy=Math.max(Math.abs(y-H/2)-(H/2-m-r),0);return Math.hypot(dx,dy)<r};
const inSlab=(x,y,m)=>y>L.sill-m&&y<L.slab+m;
const shape=(id,i,fill,ex='')=>rd?`<circle id="${id}" cx="${cx}" cy="${cx}" r="${F2(cx-i)}" fill="${fill}" ${ex}/>`:`<rect id="${id}" x="${i}" y="${i}" width="${W-2*i}" height="${H-2*i}" rx="${F2(Math.max(78-i,10))}" fill="${fill}" ${ex}/>`;
const per=(i,n)=>{if(rd)return[...Array(n)].map((_,k)=>{const a=k*2*Math.PI/n;return[cx+(cx-i)*Math.sin(a),cx-(cx-i)*Math.cos(a)]});const r=78-i,w=W-2*i,h=H-2*i,sx=w-2*r,sy=h-2*r,q=Math.PI*r/2,T=2*sx+2*sy+4*q;return[...Array(n)].map((_,k)=>{let s=k*T/n;const S=[[sx/2,u=>[cx+u,i]],[q,u=>[W-i-r+r*Math.sin(u/r),i+r-r*Math.cos(u/r)]],[sy,u=>[W-i,i+r+u]],[q,u=>[W-i-r+r*Math.cos(u/r),H-i-r+r*Math.sin(u/r)]],[sx,u=>[W-i-r-u,H-i]],[q,u=>[i+r-r*Math.sin(u/r),H-i-r+r*Math.cos(u/r)]],[sy,u=>[i,H-i-r-u]],[q,u=>[i+r-r*Math.cos(u/r),i+r-r*Math.sin(u/r)]],[sx/2+1,u=>[i+r+u,i]]];for(const[l,f]of S){if(s<=l)return f(s);s-=l}})};
// ---- jaali holes: six-petal rosettes + triangles on a star lattice
const holes=[],A=L.a;
const ok=(x,y)=>inFace(x,y,15)&&!inArch(x,y,8)&&!inSlab(x,y,6)&&(rd||y<L.sp-20||y>L.slab);
const hx=2*A,hy=A*Math.sqrt(3);
for(let j=-8;j<14;j++)for(let i=-10;i<12;i++){const x=cx+i*hx+(j%2?A:0),y=L.ly+j*hy;
 for(let k=0;k<6;k++){const a=(k+.5)*Math.PI/3,s=Math.sin(a),c=-Math.cos(a),q=(t,w)=>[x+s*t-c*w,y+c*t+s*w];const P=[q(A*.2,0),q(A*.36,A*.27),q(A*.66,A*.27),q(A*.86,0),q(A*.66,-A*.27),q(A*.36,-A*.27)];if(P.every(p=>ok(...p))){const f=p=>F2(p[0])+' '+F2(p[1]);holes.push(`M${f(P[0])}C${f(P[1])} ${f(P[2])} ${f(P[3])}C${f(P[4])} ${f(P[5])} ${f(P[0])}Z`)}}
 for(const v of[1,-1]){const X=x+A,Y=y+v*A*.577*1,t=A*.38;const P=[0,1,2].map(m=>{const a=m*2*Math.PI/3+(v>0?0:Math.PI);return[X+t*Math.sin(a)*1,Y+t*Math.cos(a)*1]});if(P.every(p=>ok(...p)))holes.push('M'+P.map(p=>F2(p[0])+' '+F2(p[1])).join('L')+'Z')}}
const HP=holes.join(''),arch=archP(0);
const n=Math.round(o.rain*10);
if(aod){G.push(`<g id="BG_AOD_Black"><rect id="AOD_Black" width="${W}" height="${H}" fill="#000000"/></g>`);
 G.push(`<g id="Bezel_CarvedStoneFrame">${shape('Frame_Line',9,'none','stroke="#4A352C" stroke-width="1.600"')}</g>`);
 G.push(`<g id="Jaali_ArchWindow"><path id="Arch_Outline" d="${arch}" fill="none" stroke="#3D625F" stroke-width="1.800"/></g>`)}
else{
 D.push(`<linearGradient id="Grad_Sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0D1D26"/><stop offset=".4" stop-color="#17343D"/><stop offset=".6" stop-color="#2B5F62"/><stop offset=".72" stop-color="#6FAE9F"/><stop offset="1" stop-color="#2F7A3A"/></linearGradient><linearGradient id="Grad_Garden" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F8C45"/><stop offset="1" stop-color="#8ED75A"/></linearGradient><linearGradient id="Grad_Stone" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#A9634A"/><stop offset=".45" stop-color="#7A4434"/><stop offset="1" stop-color="#4A281F"/></linearGradient><linearGradient id="Grad_Slab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A211A"/><stop offset="1" stop-color="#2A1712"/></linearGradient>`);
 const S0=L.sill;
 const hill=(y,amp,ph,k)=>{let d=`M0 ${H}V${F2(y)}`;for(let x=0;x<=W;x+=12)d+=`L${x} ${F2(y-amp*Math.sin(x/k+ph)-amp*.4*Math.sin(x/(k*.43)+ph*2))}`;return d+`V${H}Z`};
 const can=(y,r0,r1,st)=>{let d='';for(let x=-10;x<W+30;x+=st){const r=R(r0,r1),yy=y+R(-6,6);d+=`M${F2(x-r)} ${F2(yy)}A${F2(r)} ${F2(r)} 0 1 1 ${F2(x+r)} ${F2(yy)}A${F2(r)} ${F2(r)} 0 1 1 ${F2(x-r)} ${F2(yy)}Z`}return d};
 G.push(`<g id="Beyond_MonsoonSky"><rect id="Sky_Storm" width="${W}" height="${H}" fill="url(#Grad_Sky)"/><path id="Sky_CloudBank_Back" d="${can(L.sp-L.ryA+4,30,46,38)}" fill="#22434C"/><path id="Sky_CloudBank_Front" d="${can(L.sp-L.ryA-18,26,40,34)}" fill="#2F5660"/></g>`);
 G.push(`<g id="Beyond_WetGarden"><path id="Hills_Far" d="${hill(S0-42,9,1,64)}" fill="#3F7F7C"/><path id="Hills_Near" d="${hill(S0-26,9,3,47)}" fill="#21585A"/><path id="Canopy_Back" d="${can(S0+4,15,22,19)}" fill="#17503F"/><rect id="Garden_Glow" y="${S0+8}" width="${W}" height="${H-S0-8}" fill="url(#Grad_Garden)"/></g>`);
 const rs=(c,l0,l1,y0,y1)=>{let d='';for(let i=0;i<c;i++){const l=R(l0,l1);d+=`M${F2(R(20,W+20))} ${F2(R(y0,y1))}l${F2(-l*.2)} ${F2(l)}`}return d};
 G.push(`<g id="Beyond_RainStreaks"><path id="Rain_Far" d="${rs(150*o.rain,8,16,0,S0-10)}" stroke="#CDEDE7" stroke-opacity="0.300" stroke-width="1" stroke-linecap="round" fill="none"/><path id="Rain_Near" d="${rs(48*o.rain,20,34,20,S0-30)}" stroke="#E3F8F3" stroke-opacity="0.380" stroke-width="1.600" stroke-linecap="round" fill="none"/></g>`);
 const stone=`M0 0H${W}V${H}H0Z${HP}${arch}`;
 let gr='';for(let i=0;i<70;i++){const x=R(0,W),y=R(0,H);if(!inArch(x,y,6))gr+=`M${F2(x)} ${F2(y)}h${F2(R(2,7))}`}
 G.push(`<g id="Jaali_WetSandstone"><path id="Screen_CutShadow" transform="translate(1.200 2)" d="${HP}" fill="none" stroke="#1A0D09" stroke-width="2.200"/><path id="Screen_Stone" d="${stone}" fill="url(#Grad_Stone)" fill-rule="evenodd"/><path id="Screen_CutEdge" d="${HP}" fill="none" stroke="#2A140E" stroke-width="1.300"/><path id="Screen_WetLight" transform="translate(0.500 1.100)" d="${HP}" fill="none" stroke="#F0B697" stroke-opacity="0.340" stroke-width="0.800"/></g>`);
 G.push(`<g id="Jaali_ArchWindow"><path id="Arch_ReturnFace" d="${archP(5)}${arch}" fill="#4A281E" fill-rule="evenodd"/><path id="Arch_OuterLight" d="${archP(5)}" fill="none" stroke="#DB9A7C" stroke-width="1.600"/><path id="Arch_InnerEdge" d="${arch}" fill="none" stroke="#170B08" stroke-width="2.200"/></g>`);
 // original bezel: carved stone ring with beads
 G.push(`<g id="Bezel_CarvedStoneFrame">${shape('Frame_Stone',5,'none','stroke="#3A2219" stroke-width="10"')}${shape('Frame_Edge',1,'none','stroke="#1A0F0B" stroke-width="2"')}${shape('Frame_Highlight',10.5,'none','stroke="#C98A6E" stroke-width="1.400"')}<g id="Frame_Beads">${per(5,36).map(([x,y],i)=>`<circle id="Bead_${i+1}" cx="${F2(x)}" cy="${F2(y)}" r="2.700" fill="#8F5B46"/>`).join('')}</g><g id="Frame_BeadGlints">${per(5,36).map(([x,y],i)=>`<circle id="Glint_${i+1}" cx="${F2(x-.8)}" cy="${F2(y-.8)}" r="1" fill="#DDF3EE"/>`).join('')}</g></g>`);
 // sill slab
 const hw=y=>{const dy=Math.abs(y-H/2);return rd?Math.sqrt((cx-11)**2-dy*dy):cx-11};
 G.push(`<g id="Sill_StoneSlab"><path id="Slab_Body" d="M${F2(cx-hw(S0))} ${S0}H${F2(cx+hw(S0))}L${F2(cx+hw(L.slab))} ${L.slab}H${F2(cx-hw(L.slab))}Z" fill="url(#Grad_Slab)"/><path id="Slab_WetLip" d="M${F2(cx-hw(S0)+1)} ${S0}H${F2(cx+hw(S0)-1)}" stroke="#E7AE90" stroke-width="2.400" fill="none"/><path id="Slab_LowerLip" d="M${F2(cx-hw(L.slab)+1)} ${L.slab}H${F2(cx+hw(L.slab)-1)}" stroke="#9B614A" stroke-width="1.600" fill="none"/></g>`)}
// ---- forecast drops: one per cusp, 10% each
G.push(`<g id="Forecast_CuspDrops_${n}of10">${nodes.slice(1,11).map(([x,y],i)=>i<n?(aod?`<path id="Drop_${i+1}" d="${dropPath(x,y+2,.95)}" fill="none" stroke="#7FB8B0" stroke-width="1.800"/>`:drop('Drop_'+(i+1),x,y+1,1.15)):`<circle id="Drop_${i+1}_Dry" cx="${F2(x)}" cy="${F2(y+4)}" r="${aod?2:3}" fill="${aod?'#33504E':'#C98A6E'}"/>`).join('')}</g>`);
// ---- weather
const rv=Math.round(o.rain*100)+'%',ws=34,rw=MW(rv,ws,FT,0,600),tot=46+10+rw,wx=cx-tot/2,wy=L.wy,c1=aod?'#8FC4BC':PALE,c2=aod?'#6FA59E':AQ;
G.push(`<g id="Complication_Weather"><g id="Icon_Weather_RainCloud"><path id="Cloud_Shape" d="${'M10 24C4.8 24 1.5 20.8 1.5 16.8C1.5 12.8 4.8 10 9.2 10.2C10.6 4.8 15.2 1.5 20.8 1.5C27 1.5 31.6 5.6 32.4 11C38 10.8 43 14 43 18C43 21.6 40 24 36.4 24Z'.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(wx+ +a)} ${F2(wy-34+ +b)}`)}" fill="${c1}"/><path id="Cloud_Rain" d="M${F2(wx+13)} ${wy-5}l-3 8M${F2(wx+23.5)} ${wy-5}l-3 8M${F2(wx+34)} ${wy-5}l-3 8" stroke="${c2}" stroke-width="3.600" stroke-linecap="round" fill="none"/></g><!--T:Complication_Weather--></g>`);
tx('Complication_Weather','Weather_RainChance_Value',rv,ws,wx+54,wy-2,c1,'start',{fam:FT});
// ---- time
G.push('<g id="Time_Digital"><!--T:Time_Digital--></g>');
if(aod)texts.push({host:'Time_Digital',name:'Time_Value',s:'10:08',size:L.ts,fam:FT,wt:600,x:cx,y:L.ty,col:'#A9D6CE',a:'middle',tr:0,outline:2.2});
else texts.push({host:'Time_Digital',name:'Time_Shadow',s:'10:08',size:L.ts,fam:FT,wt:600,x:cx+2,y:L.ty+3,col:'#08161B',a:'middle',tr:0},{host:'Time_Digital',name:'Time_Value',s:'10:08',size:L.ts,fam:FT,wt:600,x:cx,y:L.ty,col:PALE,a:'middle',tr:0});
// ---- date + battery
const ds=26,yy=L.dy-9.3;
if(aod)tx('','Date_DayDate_Value','MON 23',ds,cx,L.dy,'#8FC4BC','middle',{tr:1});
else{const dw=MW('MON 23',ds,FS,1,600),pw=MW('82%',ds,FS,0,600),t=dw+22+42+6+pw,xx=cx-t/2,bx=xx+dw+22;
 G.push(`<g id="DataRow_MistShade"><rect id="Row_Shade" x="${F2(xx-16)}" y="${L.dy-30}" width="${F2(t+32)}" height="41" rx="20.500" fill="#0E2A2E" fill-opacity="0.780"/></g>`);
 tx('','Date_DayDate_Value','MON 23',ds,xx,L.dy,PALE,'start',{tr:1});
 G.push(`<g id="Complication_Battery"><g id="Icon_Battery_Cell"><rect id="Battery_Case" x="${F2(bx+1.2)}" y="${F2(yy-12.5)}" width="34" height="25" rx="6" fill="none" stroke="${PALE}" stroke-width="2.600"/><path id="Battery_Cap" d="M${F2(bx+38.5)} ${F2(yy-4)}V${F2(yy+4)}" stroke="${PALE}" stroke-width="3.400" stroke-linecap="round" fill="none"/><rect id="Battery_Level" x="${F2(bx+5)}" y="${F2(yy-8.7)}" width="21.700" height="17.400" rx="3" fill="${LH}"/></g><!--T:Complication_Battery--></g>`);tx('Complication_Battery','Battery_Value','82%',ds,bx+48,L.dy,PALE,'start')}
// ---- steps + heart on the sill
const foot=(x,y,k,c)=>`<path id="Steps_Shape" d="${'M7.2 1C10.2 1 11.6 4.2 11.4 8.2C11.2 11.4 10.2 13.6 7.4 13.6C4.4 13.6 3.2 11.4 3.2 8.2C3.2 4.4 4.4 1 7.2 1ZM4.2 15.6H10.6C10.8 18.6 9.6 20.6 7.4 20.6C5.2 20.6 4 18.6 4.2 15.6ZM21.8 6.4C24.8 6.4 26 9.8 25.8 13.6C25.6 16.8 24.6 19 21.6 19C18.8 19 17.8 16.8 17.6 13.6C17.4 9.6 18.8 6.4 21.8 6.4ZM18.4 21H24.8C25 24 23.8 26 21.6 26C19.4 26 18.2 24 18.4 21Z'.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(x+(a-14.5)*k)} ${F2(y+(b-13.5)*k)}`).replace(/H([\d.]+)/g,(_,a)=>`H${F2(x+(a-14.5)*k)}`)}" fill="${c}"/>`;
const HT='M13 24C11.6 22.7 1 15.8 1 8.2C1 4 4 1 7.6 1C10 1 11.9 2.3 13 4.3C14.1 2.3 16 1 18.4 1C22 1 25 4 25 8.2C25 15.8 14.4 22.7 13 24Z',PL='M2 11.6L8.6 11.6L10.6 7.4L13.4 15.4L15.6 10.2L24 10.2';
const trp=(d,x,y,k)=>d.replace(/(-?[\d.]+) (-?[\d.]+)/g,(_,a,b)=>`${F2(x+(a-13)*k)} ${F2(y+(b-12.5)*k)}`);
const sv=o.steps.toLocaleString('en-US'),ps=29,sw=MW(sv,ps,FS,0,600),hw2=MW('72',ps,FS,0,600),iy=L.ry-10.3;
const tt=aod?38+sw:38+sw+32+38+hw2;let x0=cx-tt/2;
G.push(`<g id="Complication_Steps"><g id="Icon_Steps_Footprints">${foot(x0+14,iy,1.2,aod?'#6FA59E':LH)}</g><!--T:Complication_Steps--></g>`);tx('Complication_Steps','Steps_Value',sv,ps,x0+38,L.ry,c1,'start');
if(!aod){const x=x0+38+sw+32;G.push(`<g id="Complication_HeartRate"><g id="Icon_HeartRate_Heart"><path id="Heart_Shape" d="${trp(HT,x+15,iy,1.18)}" fill="#FF8468"/><path id="Heart_Pulse" d="${trp(PL,x+15,iy,1.18)}" fill="none" stroke="#2A1712" stroke-width="2.200" stroke-linejoin="round" stroke-linecap="round"/></g><!--T:Complication_HeartRate--></g>`);tx('Complication_HeartRate','HeartRate_Value','72',ps,x+38,L.ry,PALE,'start')}
// ---- creeper: one leaf per 1,000 steps, jasmine at goal
const pr=Math.min(o.steps/10000,1),cp=u=>{if(rd){const a=(-L.ca+2*L.ca*u)*Math.PI/180;return[cx+L.cr*Math.sin(a),cx+L.cr*Math.cos(a)+3*Math.sin(u*31),-a*180/Math.PI]}return[L.cx0+(W-2*L.cx0)*u,L.cy-L.cb*(2*u-1)**2+3*Math.sin(u*31),-(2*u-1)*-16]};
const line=(u0,u1)=>{let d='';const m=Math.max(2,Math.round((u1-u0)*60));for(let k=0;k<=m;k++){const[x,y]=cp(u0+(u1-u0)*k/m);d+=(k?'L':'M')+F2(x)+' '+F2(y)}return d};
const full=Math.floor(pr*10+1e-6),C=[];
if(!aod)C.push(`<path id="Creeper_Bed" d="${line(0,1)}" fill="none" stroke="#2A140E" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>`);
C.push(`<path id="Creeper_Path" d="${line(0,1)}" fill="none" stroke="${aod?'#24402B':'#8F5B46'}" stroke-width="${aod?1.6:2.4}" stroke-linecap="round"/><path id="Creeper_Stem" d="${line(0,pr)}" fill="none" stroke="${aod?'#4C8A57':STM}" stroke-width="${aod?2:4}" stroke-linecap="round" stroke-linejoin="round"/>`);
for(let k=0;k<10;k++){const u=(k+.5)/10,[x,y,a]=cp(u);if(k<full)C.push(leaf('Creeper_Leaf_'+String(k+1).padStart(2,'0'),x,y,L.ls,a+(k%2&&k<9?28:152),aod));else C.push(`<circle id="Creeper_Bud_${String(k+1).padStart(2,'0')}" cx="${F2(x)}" cy="${F2(y)}" r="${aod?2:3.6}" fill="${aod?'#3A5A41':'#E7AE90'}"/>`)}
if(pr<1&&!aod){const[x,y]=cp(pr);C.push(`<path id="Creeper_Tendril" d="M${F2(x)} ${F2(y)}c8 -2 14 -10 8 -14c-5 -3 -9 3 -4 6" fill="none" stroke="${LH}" stroke-width="2.800" stroke-linecap="round"/>`)}
if(it)[.1,.3,.5,.7,.9].forEach((u,i)=>{const[x,y]=cp(u);C.push(bloom('Creeper_Jasmine_'+(i+1),x,y,u==.5?1:.72))});
G.push(`<g id="Progress_Creeper">${C.join('')}</g>`);
return{W,H,name:o.name,texts,svg:`<defs>${D.join('')}</defs><g id="${o.name}">${G.join('')}</g>`}}
const RL={rx:174,ryA:128,sp:196,bul:7,sill:314,slab:364,a:17,ly:58,wy:140,ts:88,ty:248,dy:293,ry:350,ca:43,cr:178,ls:.74};
const RD={W:466,H:466,steps:6842,rain:.7};
const SPECS=[{...RD,mode:'active',name:'Active Display',L:RL},{...RD,mode:'aod',name:'Always-On / Ambient State',L:RL},{...RD,mode:'int',name:'Interactive / Complications Active',steps:10248,L:RL},
{W:390,H:450,mode:'active',name:'Active Display - 390x450 Variant',steps:6842,rain:.7,L:{...RL,rx:154,ryA:112,sp:180,sill:298,slab:347,wy:137,ts:80,ty:232,dy:277,ry:333,cx0:56,cy:402,cb:14}}];
if(typeof module!=='undefined')module.exports={MONSOON,SPECS,drop,leaf,bloom};
