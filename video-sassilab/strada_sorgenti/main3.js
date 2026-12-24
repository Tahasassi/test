await Promise.all(['100px An','700 50px In','300 50px In','italic 50px Pl'].map(f=>document.fonts.load(f)));
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),pr=(t,a,b)=>cl((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k,eo=x=>1-(1-x)**4,ei=x=>x**4,eio=x=>x<.5?8*x**4:1-(-2*x+2)**4/2,bk=x=>1+2.2*(x-1)**3+1.2*(x-1)**2;
let sd=11;const R=()=>(sd=sd*16807%2147483647)/2147483647;
const $=q=>document.querySelector(q);
// ombra: due copie nere sfocate + oggetto
const ob=(id,src,w,x,y,o={})=>`<div id=${id} style="left:${x}px;top:${y}px;width:${w}px;transform-origin:${o.org||'50% 50%'}">${o.ns?'':`<img src="as/${src}.png" style="width:${w}px;left:${o.sx??70}px;top:${o.sy??84}px;filter:brightness(0) blur(34px);opacity:${o.so??.5}"><img src="as/${src}.png" style="width:${w}px;left:12px;top:15px;filter:brightness(0) blur(8px);opacity:.42">`}<img src="as/${src}.png" style="width:${w}px;left:0;top:0;${o.f||''}"></div>`;
const tx=(id,cls,x,y,s,col,t,o='')=>`<div id="${id}" class="${cls}" style="left:${x}px;top:${y}px;font-size:${s}px;color:${col};${o}">${t}</div>`;
const cross=(x,y,c)=>`<svg style="left:${x-18}px;top:${y-18}px" width=36 height=36 stroke=${c} stroke-width=2.5><path d="M18 0V36M0 18H36"/></svg>`;
const br=(x,y,w,h,c,l=46)=>`<svg style="left:${x}px;top:${y}px;overflow:visible" width=${w} height=${h} fill=none stroke=${c} stroke-width=5><path d="M0 ${l}V0H${l}M${w-l} 0H${w}V${l}M${w} ${h-l}V${h}H${w-l}M${l} ${h}H0V${h-l}"/></svg>`;
const bp=(x,y,r,c,o)=>{let q='';for(let i=0;i<72;i++){const a=i/72*6.283,l=i%6?12:28;q+=`M${(Math.cos(a)*r).toFixed(1)} ${(Math.sin(a)*r).toFixed(1)}L${(Math.cos(a)*(r-l)).toFixed(1)} ${(Math.sin(a)*(r-l)).toFixed(1)}`}return`<svg class=rot style="left:${x-r-40}px;top:${y-r-40}px;opacity:${o}" width=${2*r+80} height=${2*r+80} viewBox="${-r-40} ${-r-40} ${2*r+80} ${2*r+80}" fill=none stroke=${c} stroke-width=2><circle r=${r} /><circle r=${r*.72} stroke-dasharray="26 20"/><path d="${q}M${-r-40} 0H${r+40}M0 ${-r-40}V${r+40}"/></svg>`};
const RD='#8c0f0b',CR='#f4ead9',IK='#1b1919';
const rul=(y,c,o)=>`<svg style="left:0;top:${y}px;opacity:${o}" width=1080 height=60 stroke=${c} stroke-width=2 fill=none><path d="M60 30H1020${[...Array(49)].map((_,i)=>`M${60+i*20} 30v${i%5?10:22}`).join('')}"/></svg>`;
// cartello: file 863x2010 => scala
const SW=840,sk=SW/863*(1718/1334);const quad=(P)=>P.map(([a,b])=>[(a-180)*sk,(b-440)*sk]);
const Q=[quad([[540,703],[750,667],[750,763],[538,794]]),quad([[440,816],[740,792],[740,893],[425,904]]),quad([[300,920],[727,918],[727,1022],[300,1022]])];
function m3(w,h,q){ // omografia rettangolo->quad
 const [[x0,y0],[x1,y1],[x2,y2],[x3,y3]]=q,dx1=x1-x2,dx2=x3-x2,sx=x0-x1+x2-x3,dy1=y1-y2,dy2=y3-y2,sy=y0-y1+y2-y3,d=dx1*dy2-dx2*dy1,g=(sx*dy2-dx2*sy)/d,k=(dx1*sy-sx*dy1)/d;
 return`matrix3d(${[(x1-x0+g*x1)/w,(y1-y0+g*y1)/w,0,g/w,(x3-x0+k*x3)/h,(y3-y0+k*y3)/h,0,k/h,0,0,1,0,x0,y0,0,1].join(',')})`}
const arrows=(p,T,c,f)=>Q.map((q,i)=>{const w=[210,300,430][i]*1.3,h=[92,105,104][i]*1.3;return`<div id=${p}${i} class=an style="left:0;top:0;width:${w}px;height:${h}px;transform-origin:0 0;transform:${m3(w,h,q)};color:${c};font-size:${f[i]}px;text-align:center;line-height:${h}px;mix-blend-mode:multiply">${T[i]}</div>`}).join('');
const sign=(id,x,y,p,T,c,f)=>`<div id=${id} style="left:${x}px;top:${y}px;width:${SW}px;height:1960px;transform-origin:72% 90%">${ob(id+'o','sign',SW,0,0,{sx:80,sy:60,so:.6})}${arrows(p,T,c,f)}</div>`;
// ---- busto a schegge
const BW=900,BH=Math.round(900*1961/1165),bn=[];let shards='';{const nx=6,ny=8,g=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++)g.push([i%nx?i/nx*BW+(R()-.5)*95:i/nx*BW,j%ny?j/ny*BH+(R()-.5)*110:j/ny*BH]);
for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i;for(const T of R()>.5?[[a,a+1,a+nx+1],[a+1,a+nx+2,a+nx+1]]:[[a,a+1,a+nx+2],[a,a+nx+2,a+nx+1]]){const P=T.map(k=>g[k]),x0=Math.min(...P.map(p=>p[0]))-1,y0=Math.min(...P.map(p=>p[1]))-1,x1=Math.max(...P.map(p=>p[0]))+1,y1=Math.max(...P.map(p=>p[1]))+1,mx=(P[0][0]+P[1][0]+P[2][0])/3,my=(P[0][1]+P[1][1]+P[2][1])/3;bn.push({mx,my,r:[R(),R(),R(),R()]});
shards+=`<div class=bs style="left:${x0}px;top:${y0}px;width:${x1-x0}px;height:${y1-y0}px;overflow:hidden;transform-origin:${mx-x0}px ${my-y0}px;clip-path:polygon(${P.map(p=>`${p[0]-x0}px ${p[1]-y0}px`)})"><img src="as/bust.png" style="width:${BW}px;left:${-x0}px;top:${-y0}px"></div>`}}}
let crk='';for(let i=0;i<13;i++){let a=i/13*6.283+R()*.3,x=470,y=430,d=`M${x} ${y}`;for(let k=0;k<6;k++){a+=(R()-.5)*.9;x+=Math.cos(a)*(45+R()*75);y+=Math.sin(a)*(45+R()*75);d+=`L${x|0} ${y|0}`}crk+=`<path pathLength=1 d="${d}" stroke-width=${(2+R()*4).toFixed(1)} />`}
const CHH=Math.round(980*482/876),PC=[[0,0,1,.12],[.45,.12,.55,.88],[0,.12,.45,.54],[0,.66,.45,.34]];
const paperHalf=(id,cp)=>`<div id=${id} class=L style="filter:drop-shadow(0 0 26px #000a)"><div style="inset:0;clip-path:${cp}"><div style="inset:-220px;background:url(as/p_w.jpg);background-size:cover"></div>${rul(300,IK,.4)}${tx('','in',70,520,150,IK,'Tagliamo','font-weight:300')}${tx('','an',62,690,365,RD,'il noioso')}<div class=mi style="left:70px;top:1180px;width:380px;color:${IK}"><b>Montaggio —</b> Togliere tutto quello che fa scorrere via chi guarda. Quello che resta è ritmo.</div>${cross(960,1250,RD)}${rul(1560,IK,.4)}</div></div>`;
const zig=(()=>{let p=[];for(let i=0;i<=40;i++)p.push([540+(R()-.5)*7,1920-i*48]);return p})();
const cpL=`polygon(-220px -220px,${zig[40][0]}px -220px,${zig.slice().reverse().map(p=>`${p[0]}px ${p[1]}px`).join(',')},${zig[0][0]}px 2140px,-220px 2140px)`,cpR=`polygon(1300px -220px,${zig[40][0]}px -220px,${zig.slice().reverse().map(p=>`${p[0]}px ${p[1]}px`).join(',')},${zig[0][0]}px 2140px,1300px 2140px)`;
const lg=await(await fetch('logo.json')).json();
$('#w').innerHTML=`
<div class=sc style="left:0;top:0"><div class=bg style="background-image:url(as/p_r.jpg)"></div>
 <div class=L id=a1>${bp(330,720,300,CR,.2)}${rul(180,CR,.35)}<div class=mi style="left:74px;top:640px;width:290px;color:${CR};opacity:.8"><b>Strada —</b> Quello che porta le persone fino a te. Se non c'è, passano dal tuo vicino.</div>${cross(92,600,CR)}</div>
 <div class=L id=a2>${tx('t1','in',70,262,138,CR,'Sei bravo.','font-weight:650')}${tx('t2','in',70,408,92,CR,'Ma online','font-weight:300')}${tx('t3','pl',478,398,100,CR,'nessuno')}${tx('t4','in',830,408,92,CR,'ti','font-weight:300')}${tx('t5','an',56,1315,455,CR,'trova')}</div>
 <div class=L id=a3>${sign('sg',215,505,'q',['?','?','?'],RD,[112,128,128])}</div><div class=L id=a4></div></div>
<div class=sc style="left:1080px;top:0"><div class=bg style="background-image:url(as/p_w.jpg)"></div>
 <div class=L id=b1>${bp(640,800,430,IK,.2)}${rul(170,IK,.4)}${br(60,250,960,1260,IK)}</div>
 <div class=L id=b2>${tx('k1','in',70,262,150,IK,'Costruiamo','font-weight:300')}<div class=mi id=k4 style="left:76px;top:450px;width:330px;color:${IK}"><b>Sito —</b> Ogni pezzo al suo posto: titolo, foto, pulsante. Fatto per te, non preso da un modello.</div>${cross(1000,470,RD)}</div>
 <div class=L id=b3><svg id=pl style="left:50px;top:620px;overflow:visible" width=980 height=${CHH} fill=none stroke=${RD} stroke-width=3 stroke-dasharray="16 12"><path d="M0 0H980V${CHH}H0ZM0 ${CHH*.12}H980M441 ${CHH*.12}V${CHH}M0 ${CHH*.66}H441"/></svg>${PC.map(([x,y,w,h],i)=>{const X=x*980,Y=y*CHH,W=w*980,H=h*CHH;return`<div class=pc style="left:${50+X}px;top:${620+Y}px;width:${W}px;height:${H}px;transform-origin:50% -900px"><svg class=cb style="left:0;top:-1500px;overflow:visible" width=${W} height=1500 fill=none stroke=#1b1919 stroke-width=5><path d="M${W/2} 0V${1500-W*.28}M${W/2} ${1500-W*.28}L14 1504M${W/2} ${1500-W*.28}L${W-14} 1504"/><circle cx=${W/2} cy=${1500-W*.28} r=13 fill=#1b1919 /></svg><div class=ph style="inset:0;overflow:hidden;box-shadow:0 0 0 2px #fbfaf8,30px 40px 44px #0007,6px 9px 10px #0005"><img src="as/s2.jpg" style="width:980px;left:${-X}px;top:${-Y}px"></div></div>`}).join('')}</div>
 <div class=L id=b4>${tx('kw','an',0,1225,300,RD,'siti web','width:1080px;text-align:center')}</div></div>
<div class=sc style="left:1080px;top:1920px;background:#0c0b0b">
 <div class=L id=c0><canvas id=cv1 width=1080 height=1920 style="left:0;top:0"></canvas><div style="inset:0;background:linear-gradient(#0008,#0000 30%,#0000 55%,#000b)"></div></div>
 <div class=L id=c1>${br(70,250,940,1290,'#fff',80)}<div id=rec style="left:110px;top:292px;width:30px;height:30px;border-radius:50%;background:#e0261c"></div>${tx('tc','in',156,286,42,'#fff','','font-weight:600;letter-spacing:0;font-variant-numeric:tabular-nums')}${tx('vd','an',0,1090,430,'#fff','video','width:1080px;text-align:center')}${tx('v2','pl',0,985,104,'#fff','Montiamo i tuoi','width:1080px;text-align:center')}</div>
 ${paperHalf('pL',cpL)}${paperHalf('pR',cpR)}
 <div id=sci style="left:0;top:0;width:620px;height:1162px"><div id=sB style="inset:0;transform-origin:50.6% 49.6%"><img src="as/sciB.png" style="width:620px;left:38px;top:46px;filter:brightness(0) blur(20px);opacity:.42"><img src="as/sciB.png" style="width:620px"></div><div id=sA style="inset:0;transform-origin:50.6% 49.6%"><img src="as/sciA.png" style="width:620px;left:38px;top:46px;filter:brightness(0) blur(20px);opacity:.42"><img src="as/sciA.png" style="width:620px"></div></div></div>
<div class=sc style="left:2160px;top:1920px"><div class=bg style="background-image:url(as/p_w.jpg)"></div>
 <div class=L id=d1>${bp(540,1000,470,IK,.2)}${rul(170,IK,.4)}${cross(980,1560,RD)}</div>
 <canvas id=cv2 width=1080 height=1920 style="left:0;top:0;filter:drop-shadow(16px 22px 18px #0006)"></canvas>
 <div class=L id=d3><div id=dg style="left:0;top:1100px;width:1080px;height:840px;background:linear-gradient(#0000,#000c 75%)"></div>${tx('e1','in',70,245,118,IK,'E quello che','font-weight:300')}${tx('e2','in',70,362,118,IK,'non esiste?','font-weight:700')}${tx('e3','pl',0,1240,130,'#fff','Lo creiamo con','width:1080px;text-align:center')}${tx('e4','an',0,1365,300,'#fff',"l'ai",'width:1080px;text-align:center')}</div></div>
<div class=sc style="left:2160px;top:0"><div class=bg style="background-image:url(as/p_r.jpg)"></div>
 <div class=L id=f1>${bp(330,720,300,CR,.2)}${rul(180,CR,.35)}</div>
 <div class=L id=f2>${tx('g1','in',70,262,138,CR,'Ora la strada','font-weight:300')}${tx('g2','an',62,455,250,CR,"c'è.")}</div>
 <div class=L id=f3>${sign('sh',215,385,'z',['Siti web','Video','AI'],RD,[72,104,116])}</div>
 <div class=L id=f4><div id=lb style="left:0;top:1235px;width:1080px;height:460px;background:#f6f3ee;box-shadow:0 -20px 60px #0007"></div><svg id=lo viewBox="0 0 ${lg.w} ${lg.h}" style="left:255px;top:1275px;width:570px;overflow:visible"><path fill-rule=evenodd fill=#0b0b0c d="${lg.blk}"/><path fill=#c8221a d="${lg.red}"/></svg>${tx('g3','in',0,1500,54,IK,'Scrivi <b style="position:static;color:'+RD+'">STRADA</b> nei commenti','width:1080px;text-align:center;font-weight:500')}${tx('g4','in',0,1590,38,IK,'@sassilab.it','width:1080px;text-align:center;font-weight:500')}</div></div>`;
const seqL=(d,n)=>Promise.all([...Array(n)].map(async(_,i)=>{const m=new Image;m.src=`as/${d}/${String(i+1).padStart(3,'0')}.jpg`;await m.decode();return m}));const[C1,C3]=await Promise.all([seqL('c1',143),seqL('c3',162)]);const g1=$('#cv1').getContext('2d'),g2=$('#cv2').getContext('2d'),at=(C,q)=>C[Math.max(0,Math.min(C.length-1,Math.floor(q*30+1e-4)))];
await Promise.all([...document.images].map(i=>i.decode().catch(e=>console.error('img',i.src))));
// adatta larghezze delle parole giganti
const fit=(id,w)=>{const e=$('#'+id),r=document.createRange();r.selectNodeContents(e);const k=w/(r.getBoundingClientRect().width);e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*k+'px'};fit('t5',850);fit('kw',960);fit('vd',900);document.querySelectorAll('#pL .an,#pR .an').forEach(e=>e.style.fontSize='262px');
const word=(id,t,a,o={})=>{const e=$('#'+id),k=eo(pr(t,a,a+(o.d||.32)));e.style.opacity=k;e.style.filter=k<1?`blur(${(1-k)*(o.b||18)}px)`:'none';e.style.transform=`translate(${(1-k)*(o.x||0)}px,${(1-k)*(o.y??46)}px) scale(${mix(o.s||1,1,k)},${mix(o.sy||o.s||1,1,k)})`};
const lay=(ids,t,a,b,z=[.02,.04,.075,.16])=>{const p=t-a;ids.forEach((i,n)=>{$('#'+i).style.transform=`scale(${1+z[n]*(p/(b-a))*1.6}) translate(${Math.sin(p*.9+n)*3*n}px,${-p*4*n}px)`})};
// camera: [t, x, y]
const K=[[3.05,1080,0],[6.15,1080,1920],[10.1,2160,1920],[14.05,2160,0]];
const SH=[[1.5,16],[3.97,8],[4.27,10],[4.57,8],[4.87,8],[5.25,16],[7.02,6],[8.02,18],[11,16],[12.45,14],[14.85,9],[15.2,9],[15.55,12]];
window.seek=t=>{let x=0,y=0,v=0,px=0,py=0;for(const[a,X,Y]of K){const k=eio(pr(t,a-.24,a+.24));x=mix(px,X,k);y=mix(py,Y,k);const f=k>0&&k<1;if(f)v=Math.sin(k*3.14159);if(k<1)break;px=X;py=Y}
 let sx=0,sy=0;for(const[a,p]of SH){const q=t-a;if(q>=0&&q<.4){const e=p*Math.exp(-q*10);sx+=Math.sin(q*90)*e;sy+=Math.cos(q*77)*e}}
 let am=0;for(const[a,p]of SH){const q=t-a;if(q>=0&&q<.4)am+=p*Math.exp(-q*10)}const zz=1+am/540*1.25;$('#w').style.transformOrigin='0 0';$('#w').style.transform=`translate(540px,960px) scale(${zz}) translate(${-540-x+sx}px,${-960-y+sy}px)`;$('#s').style.transform=`scale(${1+v*.05})`;$('#s').style.filter=v>.02?`blur(${v*13}px)`:'none';
 const act=[[0,3.3],[2.8,6.4],[5.9,10.36],[9.85,14.3],[13.8,99]];document.querySelectorAll('.sc').forEach((e,i)=>e.style.display=t>=act[i][0]&&t<act[i][1]?'block':'none');document.querySelectorAll('.rot').forEach(e=>e.style.transform=`rotate(${(t>=13.8?t-1.9:t)*7}deg)`);
 // 1
 if(t<3.3){lay(['a1','a2','a3','a4'],t,0,3.2);word('t2',t,.62);word('t3',t,.92);word('t4',t,1.2);word('t5',t,1.45,{s:1.5,b:40,y:0,d:.28});const s=eo(pr(t,-.35,.5));$('#sg').style.transform=`translateY(${(1-s)*520}px) rotate(${(1-s)*9+Math.sin(t*2)*.5+(t>1.5?Math.sin((t-1.5)*26)*3*Math.exp(-(t-1.5)*4):0)}deg)`;for(let i=0;i<3;i++)$('#q'+i).style.opacity=pr(t,1.75+i*.17,1.8+i*.17)}
 // 2
 if(t>=2.8&&t<6.4){lay(['b1','b2','b3','b4'],t,3,6.2,[.015,.02,.02,.03]);word('k1',t,3.2);word('k4',t,3.45);$('#pl').style.opacity=eo(pr(t,3.15,3.5))*(1-pr(t,4.9,5));
  document.querySelectorAll('.pc').forEach((e,i)=>{const L=3.97+i*.3,k=pr(t,L-.62,L),q=t-L,y=-1750*(1-(k<.8?eo(k/.8)*.93:.93+.07*ei((k-.8)/.2))),sw=(1-k)*[5,-7,7,-6][i]*Math.cos(k*5)+(q>0?Math.sin(q*40)*.5*Math.exp(-q*12):0);e.style.opacity=k>0?1:0;e.style.transform=`translateY(${y}px) rotate(${sw}deg)`;const u=ei(pr(t,L+.12,L+.55));e.querySelector('.cb').style.transform=`translateY(${-1900*u}px)`;e.style.zIndex=9-i});
  word('kw',t,5.2,{s:1.5,b:34,y:0,d:.26})}
 // 3
 if(t>=5.9&&t<10.4){const c=pr(t,6.95,7.95),snip=Math.abs(Math.sin(c*3.14159*3)),Y=mix(2050,-1500,c*c*(3-2*c));const inn=eo(pr(t,6.25,6.8));const yy=t<6.95?mix(2300,1500,inn):mix(1500,-1500,eio(c)*.999);
  $('#sci').style.transform=`translate(226px,${yy}px)`;const an=t<6.95?mix(0,7,inn)+Math.sin(t*9)*1.2:7-13*snip;$('#sA').style.transform=`rotate(${-an*.5}deg)`;$('#sB').style.transform=`rotate(${an*.5}deg)`;
  const tip=yy+330,o=pr(t,7.35,8.15),op=ei(o)*0+eio(o);const w=t<7?0:1;
  $('#pL').style.transform=`translateX(${-op*760-w*pr(t,7.05,7.5)*14}px) rotate(${op*13+w*pr(t,7.05,7.6)*1.1}deg)`;$('#pR').style.transform=`translateX(${op*760+w*pr(t,7.05,7.5)*14}px) rotate(${-op*13-w*pr(t,7.05,7.6)*1.1}deg)`;$('#pL').style.transformOrigin=$('#pR').style.transformOrigin='50% 0%';$('#pL').style.display=$('#pR').style.display=o<1?'block':'none';
  g1.drawImage(at(C1,.05+Math.max(0,t-7.05)*1.42),0,0,1080,1920);$('#c0').style.transform=`scale(${1.1-.1*eo(pr(t,7.1,8.6))})`;$('#rec').style.opacity=(t*2%1)<.6?1:.15;const fr=Math.floor((t-6)*25);$('#tc').textContent=`REC 00:00:${String(Math.floor(fr/25)).padStart(2,'0')}:${String(fr%25).padStart(2,'0')}`;word('v2',t,7.85);word('vd',t,8.02,{s:1.6,b:40,y:0});const gv=pr(t,9.05,9.3);for(const i of['v2','vd'])if(gv>0){$('#'+i).style.opacity=1-gv;$('#'+i).style.filter=`blur(${gv*22}px)`}}
 // 4
 if(t>=9.85&&t<14.3){lay(['d1','d3'],t,10,14.2,[.03,.012]);word('e1',t,10.28);word('e2',t,10.58);
  const a=eo(pr(t,10.95,11.3)),z=pr(t,11.95,12.5),Z=mix(.5,1,a)*(1+(t-11)*.03)*Math.pow(60,z*z*z);g2.setTransform(1,0,0,1,0,0);g2.clearRect(0,0,1080,1920);
  if(t>10.95){const im=at(C3,1.55+(t-10.95)*1.17),v=1.12-.1*pr(t,11,14.2);g2.globalAlpha=pr(t,10.95,11.05);g2.drawImage(im,540-540*v,960-960*v,1080*v,1920*v);if(z<1){g2.globalCompositeOperation='destination-in';g2.font='1180px An';g2.textBaseline='alphabetic';const m=g2.measureText('A').width,n=g2.measureText('AI').width,ix=(m+n)/2,px=540-n/2+ix,ox=mix(px,540,ei(z)),oy=1060;g2.setTransform(Z,0,0,Z,ox,oy);g2.fillStyle='#000';g2.fillText('AI',-ix,500);g2.setTransform(1,0,0,1,0,0);g2.globalCompositeOperation='source-over'}g2.globalAlpha=1}
  $('#cv2').style.filter=z<.9?'drop-shadow(16px 22px 18px #0006)':'none';const f=pr(t,11.95,12.2);for(const i of['e1','e2'])if(f>0)$('#'+i).style.opacity=1-f;$('#dg').style.opacity=pr(t,12.45,12.8);word('e3',t,12.62);word('e4',t,12.85,{s:1.5,b:34,y:0})}
 // 5
 if(t>=13.8){t-=1.9;lay(['f1','f2','f3','f4'],t,12,16.2,[.02,.03,.045,.015]);word('g1',t,12.3);word('g2',t,12.6,{s:1.4,b:30,y:0});const s=eo(pr(t,11.95,12.6));$('#sh').style.transform=`translateY(${(1-s)*400}px) rotate(${(1-s)*-8+[12.95,13.3,13.65].reduce((a,b)=>a+(t>b?Math.sin((t-b)*30)*1.6*Math.exp(-(t-b)*7):0),0)}deg)`;
  for(let i=0;i<3;i++){const e=$('#z'+i),k=pr(t,12.95+i*.35,13.07+i*.35);e.style.opacity=k;e.style.filter=k<1?`blur(${(1-k)*10}px)`:'none'}
  const l=eo(pr(t,14.05,14.5));$('#lb').style.transform=`translateY(${(1-l)*800}px) rotate(${mix(6,-1.2,l)}deg) scaleX(1.12)`;$('#lo').style.transform=`translateY(${(1-l)*800}px)`;word('g3',t,14.5);word('g4',t,14.72)}
};seek(0);window.ready=1;
