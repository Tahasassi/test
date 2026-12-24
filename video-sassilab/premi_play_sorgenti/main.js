await document.fonts.load('900 100px Arc');await document.fonts.load('600 30px Arc');
const {makeWorld,THREE,rnd}=await import('./shop.js');
const $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const pr=(t,a,b)=>cl((t-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k,mv=(a,b,k)=>a.map((x,i)=>mix(x,b[i],k));
const eo=x=>1-Math.pow(1-x,4),ei=x=>x*x*x*x,eio=x=>x<.5?8*x**4:1-Math.pow(-2*x+2,4)/2,bk=x=>1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const F=[];await Promise.all([...Array(362)].map((_,i)=>new Promise(r=>{const m=new Image;m.onload=()=>m.decode().then(r,r);m.src=`foot/${String(i+1).padStart(3,'0')}.jpg`;F[i]=m})));
const fr=(s)=>F[cl(Math.round(s*24),0,361)];
const logo=await (await fetch('logo.json')).json();
const w=makeWorld(),c3=$('c3').getContext('2d'),c4=$('c4').getContext('2d'),vx=$('vid').getContext('2d');
const bl=document.createElement('canvas');bl.width=135;bl.height=240;const bx=bl.getContext('2d');
function comp(x,bloom){x.clearRect(0,0,1080,1920);x.drawImage(w.r.domElement,0,0);if(bloom){bx.globalCompositeOperation='copy';bx.filter='brightness(.8) contrast(1.9) blur(4px)';bx.drawImage(w.r.domElement,0,0,135,240);x.globalCompositeOperation='lighter';x.globalAlpha=bloom;x.imageSmoothingQuality='high';x.drawImage(bl,0,0,1080,1920);x.globalAlpha=1;x.globalCompositeOperation='source-over'}}
// foto hero per il sito
w.render({mode:'street',power:1,cam:[1.6,1.7,9.6],look:[0,2.5,0],people:[[-1.2,1.6],[.3,1.9]]});comp(c3,.2);const hero=$('c3').toDataURL('image/jpeg',.93);
// ---- sito
const siteHTML=`<div class=abs id=X style="width:604px;height:2350px;background:#f7f1e8;color:#17110e"><img src="${hero}" style="position:absolute;top:0;left:0;width:604px;height:760px;object-fit:cover;object-position:50% 62%"><div class=abs style="width:604px;height:760px;background:linear-gradient(#0009,#0000 26%,#0000 50%,#000c)"></div>
<div class=abs style="left:36px;top:52px;color:#fff;font:800 31px Arc">La Tua Attività</div><div class=abs style="left:520px;top:58px;width:48px;height:5px;background:#fff;box-shadow:0 13px #fff"></div>
<div class=abs style="left:36px;top:545px;color:#fff;font:900 78px/.95 Arc;letter-spacing:-2px">Ti aspettiamo<br>stasera.</div>
<div class=btn data-b style="top:796px">Prenota un tavolo</div>
<div class=abs style="left:36px;top:950px;font:900 56px Arc;letter-spacing:-1px">Dentro il locale</div>
<div class=abs style="left:36px;top:1036px;width:532px;height:640px;border-radius:26px;overflow:hidden"><img src="foot/140.jpg" style="width:532px;margin-top:-140px"></div>
<div class=abs style="left:36px;top:1720px;font:900 56px Arc">Orari</div></div>`;
// 36 schegge triangolari
const sh=[];const cx=5,cy=8,PW=640,PH=1290,g=[];for(let j=0;j<=cy;j++)for(let i=0;i<=cx;i++)g.push([cl(i/cx*PW+(i%cx?(rnd()-.5)*80:0),0,PW),cl(j/cy*PH+(j%cy?(rnd()-.5)*90:0),0,PH)]);
const body=`<div class=scr><div class=cr><div class=site>${siteHTML.replace('id=X','')}</div><div class="toast abs" style="left:32px;top:40px;width:540px;height:128px;border-radius:30px;background:#17110e;color:#fff;font:700 33px Arc;display:flex;align-items:center;padding-left:32px;gap:22px"><svg width=58 height=58><circle cx=29 cy=29 r=29 fill=#e0261c /><path d="M17 30l9 9 17-19" stroke=#fff stroke-width=6 fill=none /></svg>Tavolo prenotato</div></div></div>`;
let h='';for(let j=0;j<cy;j++)for(let i=0;i<cx;i++){const a=j*(cx+1)+i,q=[a,a+1,a+cx+1,a+cx+2];for(const T of rnd()>.5?[[0,1,2],[1,3,2]]:[[0,1,3],[0,3,2]]){const P=T.map(k=>g[q[k]]);const mx=(P[0][0]+P[1][0]+P[2][0])/3,my=(P[0][1]+P[1][1]+P[2][1])/3;sh.push({mx,my,r:[rnd(),rnd(),rnd(),rnd()],P});const x0=Math.min(...P.map(p=>p[0]))-1,y0=Math.min(...P.map(p=>p[1]))-1,x1=Math.max(...P.map(p=>p[0]))+1,y1=Math.max(...P.map(p=>p[1]))+1;h+=`<div class="abs shd" style="left:${x0}px;top:${y0}px;width:${x1-x0}px;height:${y1-y0}px;overflow:hidden;transform-origin:${mx-x0}px ${my-y0}px;clip-path:polygon(${P.map(p=>(p[0]-x0).toFixed(1)+'px '+(p[1]-y0).toFixed(1)+'px').join(',')})"><div class=abs style="left:${-x0}px;top:${-y0}px;width:640px;height:1290px">${body}</div></div>`}}
$('phone').innerHTML=`<div id=whole class=abs style="width:640px;height:1290px;filter:drop-shadow(-30px 50px 40px #5a0803aa)">${body}</div>`+h;
const shd=[...document.querySelectorAll('.shd')],whole=$('whole'),wsite=whole.querySelector('.site'),toast=whole.querySelector('.toast'),btn=whole.querySelector('[data-b]');document.querySelectorAll('.shd .toast').forEach(e=>e.remove());
// ---- crepe
{let s='';for(let i=0;i<17;i++){let a=i/17*6.283+rnd()*.25,x=540,y=1010,d=`M${x} ${y}`;for(let k=0;k<7;k++){const l=50+rnd()*130;a+=(rnd()-.5)*.6;x+=Math.cos(a)*l;y+=Math.sin(a)*l;d+=`L${x|0} ${y|0}`;if(rnd()>.5)s+=`<path pathLength=1 d="M${x|0} ${y|0}l${(Math.cos(a+1.1)*110)|0} ${(Math.sin(a+1.1)*110)|0}" stroke-width=2 />`}s+=`<path pathLength=1 d="${d}" stroke-width=${2+rnd()*4} />`}$('crack').innerHTML=s}
// ---- editor
const cuts=[[3.2,'g'],[.9],[6.1],[8.6],[1.9],[10.3],[7.2],[4.6],[9.4],[11.4]];
{let clips='';let x=0;cuts.concat(cuts).forEach((c,i)=>{const wd=230;clips+=`<div class=trk style="left:${x}px;top:0;width:${wd-6}px;border:3px solid ${i%3?'#3a3d49':'#e0261c'}">${[0,.3,.6,.9].map(k=>`<img src="${fr(c[0]+k).src}">`).join('')}</div>`;x+=wd});
let wav='';for(let i=0;i<640;i++){const e=(i%29<4?1:.35)*(0.35+rnd()*.65);wav+=`<rect x=${i*7.2} y=${52-e*46} width=4 height=${e*92} rx=2 />`}
$('ed').innerHTML=`<div class=abs id=tl style="top:1290px;width:5000px;height:480px"><div class=abs style="top:0">${clips}</div><svg class=abs style="top:128px" width=4700 height=104 fill=#ff6a55>${wav}</svg>${[0,1,2,3,4,5,6,7,8,9].map(i=>`<div class=trk style="left:${i*430+60}px;top:256px;width:${230+i%3*70}px;height:72px;background:${i%2?'#f1ebe2':'#23252e'};color:${i%2?'#111':'#fff'};font:800 28px/72px Arc;padding-left:22px">${['Titolo','Zoom','Colore','Whoosh','Drop'][i%5]}</div>`).join('')}</div><div class=abs style="left:537px;top:1262px;width:6px;height:400px;background:#fff"></div><div class=abs style="left:520px;top:1246px;width:40px;height:34px;background:#fff;clip-path:polygon(0 0,100% 0,100% 50%,50% 100%,0 50%)"></div>`}
// ---- card orbitanti
$('cards').innerHTML=`<div class="abs card" style="width:300px;height:605px"><div style="transform:scale(.469);transform-origin:0 0;width:640px;height:1290px;position:relative">${body.replace(/<div class="toast[\s\S]*?prenotato<\/div>/,'')}</div></div><div class="abs card" style="width:330px;height:560px;border-radius:26px;overflow:hidden;border:7px solid #fff"><canvas id=cv width=330 height=560></canvas></div>`;const cards=[...document.querySelectorAll('.card')],cv=$('cv').getContext('2d');
// ---- finale
$('end').innerHTML=`<svg id=lg class=abs viewBox="0 0 ${logo.w} ${logo.h}" style="left:110px;top:690px;width:860px;overflow:visible"><g id=lb fill=#0b0b0c><path fill-rule=evenodd d="${logo.blk}"/></g><path id=lr fill=#e0261c d="${logo.red.replace(/^[^Z]*Z/,'')}"/></svg><div class=abs id=e1 style="top:1040px;width:1080px;text-align:center;color:#0b0b0c;font:900 120px Arc;letter-spacing:-4px">Premi play.</div><div class=abs id=e2 style="top:1215px;left:190px;width:700px;height:116px;border-radius:58px;background:#e0261c;color:#fff;text-align:center;font:800 46px/114px Arc">Scrivi PLAY nei commenti</div><div class=abs id=e3 style="top:1385px;width:1080px;text-align:center;color:#0b0b0c;font:700 40px Arc">@sassilab.it</div>`;
// ---- testi cinetici: [in,out,y,size,righe,colore,allinea]
const TX=[[-1,1.0,250,176,['Bravissimo.']],[.95,1.98,250,196,['Ma chi','lo sa?']],
[6,6.48,1370,250,['Taglio.']],[6.5,6.98,1370,250,['Ritmo.']],[7,7.48,1370,250,['Colore.']],[7.5,7.98,1370,250,['Suono.']],
[8.15,9.95,215,132,['Un video che','si fa guardare.']],
[10.35,11.98,1180,205,['Lei non','esiste.']],[11.2,11.98,1590,84,['È fatta con l’AI.'],'#ff4a3c'],
[12.95,13.97,215,128,['Non puoi filmarlo?','Lo creiamo.']],
[14,15.95,215,170,['Siti web.']],[14.5,15.95,375,170,['Video.']],[15,15.95,535,170,['AI.']],
[16.3,17.45,250,176,['Ora lo','sanno tutti.']]];
$('txt').innerHTML=TX.map(x=>`<div class="t abs" style="top:${x[2]}px;font-size:${x[3]}px;color:${x[5]||'#fff'}">${x[4].map(l=>`<span>${l}</span>`).join('')}</div>`).join('');const te=[...$('txt').children];
$('tw').innerHTML='<span>Ti serve</span><span>un sito.</span>';$('tw').style.fontSize='176px';
// la larghezza massima si adatta: misura al 100% di larghezza
const fit=e=>{const m=[...e.children].map(s=>{s.style.display='inline-block';s.style.fontStretch='112%';const k=s.offsetWidth;s.style.display='block';return k});const mx=Math.max(...m);if(mx>930)e.style.fontSize=parseFloat(e.style.fontSize)*930/mx+'px'};te.forEach(fit);fit($('tw'));
function kin(e,t,a,b){const on=t>=a&&t<b;e.style.display=on?'block':'none';if(!on)return;[...e.children].forEach((s,i)=>{const k=a<0?1:eo(pr(t,a+i*.09,a+.42+i*.09)),o=ei(pr(t,b-.14,b));s.style.fontStretch=mix(62,112,k)+'%';s.style.transform=`translateY(${(1-k)*90-o*60}px) scale(${mix(1.25,1,k)+(t-a)*.012},${mix(.6,1,k)})`;s.style.opacity=cl(k*3)*(1-o)})}
const show=(id,v)=>{$(id).style.display=v?'block':'none'};
const TRI=(x,y,s,rz=0,ry=0,o=1)=>{$('tri').style.display=o>0?'block':'none';$('tri').style.opacity=o;$('tri').style.transform=`translate(${x-200}px,${y-220}px) perspective(1400px) rotateZ(${rz}deg) rotateY(${ry}deg) scale(${s})`};
function drawV(x,img,W,H,z=1,flt='none',dx=0){const s=Math.max(W/img.width,H/img.height)*z,a=img.width*s,b=img.height*s;x.filter=flt;x.drawImage(img,(W-a)/2+dx,(H-b)/2,a,b);x.filter='none'}
const FACE=fr(14.55);const FC=new THREE.Vector3(3.2,4.6,14.5),FL=new THREE.Vector3(0,2.2,-.4);
{const c=document.createElement('canvas');c.width=1080;c.height=1920;drawV(c.getContext('2d'),FACE,1080,1920,1.06);w.setFace(c,14,FC,FL)}
window.seek=t=>{
 ['c3','crack','web','vid','ed','c4','cards','end'].forEach(i=>show(i,0));$('shade').style.background='none';TRI(0,0,1,0,0,0);
 let fl=0,sx=0,sy=0;const shake=(a,p)=>{const k=t-a;if(k>=0&&k<.45){const q=p*Math.exp(-k*9);sx+=Math.sin(k*95)*q;sy+=Math.cos(k*81)*q}};
 TX.forEach((x,i)=>kin(te[i],t,x[0],x[1]));
 if(t<2.12){show('c3',1);const p=t/2;const people=[[-4+t*2.5,2.6,t*9],[4.4-t*2.1,1.9,t*8+1],[-6.2+t*2.6,1.5,t*9+2]];const im=pr(t,1.55,2);
  w.render({mode:'street',power:.02+(Math.sin(t*47)>.86&&t>.5&&t<1.3?.3:0),sign:0,cam:mv([.9,1.55,13.4],[0,1.9,9.6],p*p*.6+ei(p)*.4),look:[0,mix(3.2,3.0,p),0],people,red:120*im,redP:[0,2,mix(8,1.2,im)]});comp(c3,.45);
  $('shade').style.background='linear-gradient(#05060cc0,#05060c00 36%,#0000 80%,#0009)';
  if(t>1.5){const k=ei(pr(t,1.5,2));TRI(mix(-260,540,Math.sqrt(k)),mix(1750,1010,k),mix(2.6,.8,k),mix(-200,0,k),0,1)}
  if(t>=2){show('crack',1);const k=eo(pr(t,2,2.1));document.querySelectorAll('#crack path').forEach(e=>{e.setAttribute('stroke-dasharray',`${k} 1`)});fl=.9*(1-pr(t,2,2.1));}
  shake(2,34)}
 if(t>=2.12&&t<6){show('web',1);const as=t<3.05;fl=Math.max(fl,.7*(1-pr(t,2.12,2.24)));
  kin($('tw'),t,2.55,5.2);
  const scr=eio(pr(t,4.75,5.25))*790;wsite.style.transform=`translateY(${-scr}px)`;
  const z=ei(pr(t,5.3,6)),pk=eo(pr(t,2.9,4));const ry=mix(-26,-9,pk)*(1-pr(t,4.6,5.4))+Math.sin(t*1.5)*2*(1-z),rx=mix(14,5,pk)*(1-pr(t,4.6,5.4));
  // il blocco video nel sito: centro (302+18, 1036+320-790+18)
  const S=mix(1,2.14,z);const px=320,py=584;$('phone').style.transformOrigin=`${px}px ${py}px`;$('phone').style.transform=`translate(${mix(0,0,z)}px,${mix(0,960-590-py,z)}px) scale(${S}) rotateX(${rx}deg) rotateY(${ry}deg)`;
  whole.style.display=as?'none':'block';shd.forEach((e,i)=>{e.style.display=as?'block':'none';if(!as)return;const s=sh[i],r=s.r,k=eio(pr(t,2.12+r[3]*.12,2.72+r[3]*.32)),q=1-k;const ex=1+.5*eo(pr(t,2.12,2.4));e.style.transform=`translate3d(${((s.mx-320)*.95*ex+(r[0]-.5)*420)*q}px,${((s.my-500)*.55*ex+(r[1]-.5)*380)*q}px,${(r[2]*620-260)*q}px) rotateX(${(r[0]-.5)*250*q}deg) rotateY(${(r[1]-.5)*250*q}deg)`});
  // il triangolo diventa cursore
  if(t>3.1&&t<4.95){const a=eio(pr(t,3.2,4.35)),c=t>4.4&&t<4.6?.8:1;TRI(mix(1180,640,a),mix(1700,1490,a)-Math.sin(a*3.14)*160,.36*c,-125,0,1-pr(t,4.8,4.95))}
  const pb=t>4.42&&t<4.62;btn.style.transform=`scale(${pb?.94:1})`;btn.style.background=t>4.5?'#17110e':'#d2281f';toast.style.transform=`translateY(${mix(-240,0,bk(pr(t,4.5,4.85)))}px)`;shake(4.5,7);
  if(z>.55){show('vid',1);$('vid').style.opacity=pr(z,.55,.95);drawV(vx,fr(3.3),1080,1920,1.05)}else $('vid').style.opacity=1}
 if(t>=6&&t<8){show('vid',1);$('vid').style.opacity=1;const i=Math.floor((t-6)/.5),u=(t-6)%.5;const src=[3.3,8.2,.95,5.5][[0,1,2,3][i]];const s0=[3.4,8.0,10.9,5.6][i];const im=fr(s0+u*1.4),z=1.05+.2*Math.exp(-u*14)+u*.12;
  if(i==2){drawV(vx,im,1080,1920,z,'saturate(.12) contrast(.7) brightness(1.15)');const X=1080*eio(pr(u,.06,.34));vx.save();vx.beginPath();vx.rect(0,0,X,1920);vx.clip();drawV(vx,im,1080,1920,z,'saturate(1.25) contrast(1.1)');vx.restore();vx.fillStyle='#fff';vx.fillRect(X-4,0,8,1920)}
  else{drawV(vx,im,1080,1920,z);if(u<.1){vx.globalCompositeOperation='lighter';vx.globalAlpha=.35;drawV(vx,im,1080,1920,z,'none',36*(1-u*10)*(i%2?1:-1));vx.globalAlpha=1;vx.globalCompositeOperation='source-over'}}
  if(i==3){vx.fillStyle='#fff';for(let k=0;k<40;k++){const e=Math.abs(Math.sin(k*1.7+t*31)*Math.cos(k*.6-t*17))*230*Math.exp(-u*2)+8;vx.fillRect(30+k*26,1250-e/2,12,e)}}
  $('shade').style.background='linear-gradient(#0000 55%,#000b)';fl=.35*Math.exp(-u*30)}
 if(t>=8&&t<10){show('ed',1);show('vid',1);$('vid').style.opacity=1;const q=eo(pr(t,8,8.55)),ex=ei(pr(t,9.55,10));const n=Math.floor((t-8)/.25)%cuts.length,u=(t-8)%.25;
  const im=t>9.5?fr(13.55+(t-9.5)*2):fr(cuts[n][0]+u);drawV(vx,im,1080,1920,1.06);
  const sc=mix(mix(1,.37,q),1,ex);$('vid').style.transform=`translateY(${mix(mix(0,-58,q),0,ex)}px) scale(${sc})`;$('vid').style.borderRadius=40*q*(1-ex)+'px';
  $('tl').style.transform=`translateX(${540-(t-8)*920-760}px)`;$('ed').style.transform='none';if(t<8.1)fl=.3*(1-pr(t,8,8.1))}else{$('vid').style.transform='none';$('vid').style.borderRadius=0}
 if(t>=10&&t<12.06){show('vid',1);$('vid').style.opacity=1;const k=pr(t,10,12);const z=1.06;drawV(vx,FACE,1080,1920,z,`saturate(${mix(1,.0,eo(pr(t,10,10.3)))+pr(t,11.2,11.4)}) brightness(${mix(1,.72,pr(t,10,10.3))+.28*pr(t,11.7,12)})`);
  if(t>11.2){const y=mix(-80,1980,pr(t,11.2,11.9));const gr=vx.createLinearGradient(0,y-220,0,y);gr.addColorStop(0,'#ff3a2a00');gr.addColorStop(1,'#ff3a2a88');vx.fillStyle=gr;vx.fillRect(0,y-220,1080,220);vx.fillStyle='#fff';vx.fillRect(0,y,1080,5);vx.strokeStyle='#ffffff50';vx.lineWidth=1.5;for(let gy=0;gy<y;gy+=60){vx.beginPath();vx.moveTo(0,gy);vx.lineTo(1080,gy);vx.stroke()}for(let gx=0;gx<1080;gx+=60){vx.beginPath();vx.moveTo(gx,0);vx.lineTo(gx,Math.max(0,y));vx.stroke()}}
  $('shade').style.background='linear-gradient(#0000 50%,#000c)'}
 if(t>=12&&t<16.35){show('c4',1);const m=pr(t,12,13.25);const bg=eo(pr(t,12.1,12.9));$('c4').style.background=`radial-gradient(circle at 50% 56%,rgb(${mix(20,240,bg)},${mix(8,62,bg)},${mix(8,44,bg)}),rgb(${mix(5,150,bg)},${mix(4,14,bg)},${mix(4,10,bg)}) 75%)`;
  const solid=t>13.1,al=1-pr(t,13.15,13.45);const an=eio(pr(t,12.2,16.2))*6.283+.0;const dive=ei(pr(t,15.6,16.3));const rad=mix(mix(14.85,22,eio(pr(t,12.2,13.2))),7,dive);const a0=Math.atan2(3.2,14.9);const ang=mix(a0,0,pr(t,12.2,15.8))+.72*Math.sin(eio(pr(t,12.3,13.4))*Math.PI/2+pr(t,13.4,16.2)*Math.PI*1.5+0)*(1-pr(t,15.6,16.2));const cy=mix(mix(4.6,7.6,eio(pr(t,12.2,13.2))),1.8,dive);
  const c=t<12.05?[3.2,4.6,14.5]:[Math.sin(ang)*rad,cy,Math.cos(ang)*rad-.4];
  const pp=[0,1,2,3,4,5].map(i=>{const a=i/6*6.283+t*.55;return[Math.sin(a)*3.05,1.0+Math.cos(a)*1.0+.3,t*8+i]}).map(p=>[p[0]*.85,Math.max(p[1],.8),p[2]]);
  w.render({mode:'mini',power:.9,cam:c,look:[0,mix(mix(2.2,4.15,eio(pr(t,12.2,13.2))),2.3,dive),-.4],p:al>0?eio(m)*1:null,pa:al,solid,sz:mix(1.75,1.3,m),people:t>13.4?pp:null});comp(c4,.12);
  fl=.6*(1-pr(t,12,12.12));shake(12,30);
  $('shade').style.background='linear-gradient(#7a0a0688,#0000 38%)';
  if(t>14){show('cards',1);const d=(1-dive);cards.forEach((e,i)=>{const k=bk(pr(t,14+i*.5,14.45+i*.5));const x=i?700:80,y=i?1130+Math.sin(t*2)*18:860+Math.sin(t*2+2)*18;e.style.transform=`translate3d(${x+(i?1:-1)*((1-k)*700+(1-d)*900)}px,${y}px,0) rotateY(${(i?-24:24)+(1-k)*(i?90:-90)}deg) rotateZ(${i?5:-5}deg)`;e.style.filter='drop-shadow(0 40px 40px #3a040299)'});drawV(cv,fr(8+((t-14)%2)),330,560)}
  if(t>16.1)fl=Math.max(fl,pr(t,16.1,16.3)*.95)}
 if(t>=16.3&&t<17.95){show('c3',1);const p=pr(t,16.3,17.9);const pp=[[mix(-3.2,-1.3,eo(p)),1.5,t*9*(1-p)],[mix(3.6,1.2,eo(p)),1.2,t*8*(1-p)],[-.5,1.7,0],[.35,1.35,0],[mix(-4.5,-2,eo(p)),2.2,t*9*(1-p)],[mix(4.5,2,eo(p)),2,t*9*(1-p)]].map((q,i)=>[q[0],q[1],p>.85?0:q[2]+i]);
  w.render({mode:'street',power:1,sign:1,cam:mv([0,1.7,9.8],[.9,1.55,13.2],eo(p)),look:[0,mix(2.3,2.95,eo(p)),0],people:pp});comp(c3,.26);fl=Math.max(fl,.95*(1-pr(t,16.3,16.5)));$('shade').style.background='linear-gradient(#05060ca0,#0000 38%)'}
 if(t>=17.4){const k=pr(t,17.4,17.95);if(t<17.95){const e=ei(k);TRI(540,mix(1010,960,k),mix(.02,13,e),mix(-120,0,eo(k)),0,1)}
  else{show('end',1);const z=eio(pr(t,17.95,18.5));const s0=860/logo.w;const tx=110+(426+166*1.262)*s0,ty=690+323*s0;TRI(mix(540,tx,z),mix(960,ty,z),mix(13,1.262*0+ (411/408)*s0,z),mix(0,360,z),0,1);
   const lb=eo(pr(t,18.3,18.75));$('lb').style.opacity=$('lr').style.opacity=lb;$('lg').style.clipPath='none';$('lb').style.transform=`translateY(${(1-lb)*160}px)`;$('lr').style.transform=`translateY(${(lb-1)*200}px)`;
   const a=eo(pr(t,18.5,18.9));$('e1').style.opacity=a;$('e1').style.fontStretch=mix(62,110,a)+'%';$('e2').style.transform=`scale(${bk(pr(t,18.9,19.2))*(1+.025*Math.sin(t*12))})`;$('e2').style.opacity=pr(t,18.9,19);$('e3').style.opacity=pr(t,19.1,19.3)}}
 $('flash').style.opacity=cl(fl);$('flash').style.display=fl>0?'block':'none';$('s').style.transform=`translate(${sx}px,${sy}px) scale(${1+Math.min(.05,(Math.abs(sx)+Math.abs(sy))/900)})`;
};
window.seek(0);window.ready=1;
