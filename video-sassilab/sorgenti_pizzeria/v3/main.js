const $=s=>document.getElementById(s),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k
const p=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,4),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,back=k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)
const T=await(await fetch('timeline.json')).json(); window.TOTAL=T.total
await Promise.all([document.fonts.load('100px DM'),document.fonts.load('italic 100px DM'),document.fonts.load('600 40px "Inter Display"')])
const svN=['Siti web','Montaggio video','Media buying','AI video'];$('sv').innerHTML=svN.map((s,i)=>`<div style="display:flex;align-items:center;gap:22px;height:78px;border-top:2px solid #130d0c22"><svg width=22 height=24 viewBox="0 0 22 24"><path d="M1 1L21 12L1 23Z" fill=#c81e1e /></svg>${s}</div>`).join('')
const vis=(id,o)=>{$(id).style.visibility=o?'visible':'hidden'}
const rise=(id,t,a,o={})=>{const q=eo(p(t,a,.35));vis(id,q>0);$(id).style.opacity=cl(q*1.6);$(id).style.transform=`translateY(${(1-q)*(o.y??90)}px) scale(${mix(o.s??1,1,q)})`;$(id).style.filter=q<.98?`blur(${(1-q)*16}px)`:'none'}


await Promise.all([...document.images].map(i=>i.decode()));for(const u of['full.jpg','empty.jpg','forno.jpg','pizza.jpg','cameriere.jpg']){const i=new Image;i.src=u;await i.decode()}
const mk=(host,ic,a,b,tm)=>{const d=document.createElement('div');d.className='no';d.innerHTML=`<span class=ic>${ic}</span><span>${a}<small>${b}</small></span><em>${tm}</em>`;$(host).append(d);return d}
const N=T.b.map(([,tm,n,s])=>mk('ns2','P','Nuovo ordine',n,tm)),MA=mk('ns1','M','Mamma','Com’è andata stasera?','22:47')
MA.querySelector('.ic').style.cssText='background:#7d7269;border-radius:50%'
const hm=s=>{const[a,b]=s.split(':');return a*60+ +b},KT=[[0,1140],[T.b[0][0]-.2,1140],...T.b.map(x=>[x[0],hm(x[1])]),[T.zoom+.05,1330],[T.vib,1367],[99,1367]]
const clock=t=>{let i=0;while(t>=KT[i+1][0])i++;const m=Math.round(mix(KT[i][1],KT[i+1][1],(t-KT[i][0])/(KT[i+1][0]-KT[i][0])));return Math.floor(m/60)+':'+String(m%60).padStart(2,'0')}
const out=(id,t,b)=>{$(id).style.opacity*=1-p(t,b,.18)}
const draw=t=>{
 const sas=t>=T.sassi,df=t>=T.diff&&!sas;$('sassi').style.display=sas?'block':'none';$('diff').style.display=df?'block':'none'
 const sh=[['s1',T.forno,T.cam],['s2',T.cam,T.pizza],['s3',T.pizza,T.diff]];let any=sas||df;for(const[i,a,b]of sh){const o=t>=a&&t<b;any||=o;$(i).style.display=o?'block':'none';if(o)$(i).querySelector('img').style.transform=`scale(${mix(i=='s3'?1.22:1.16,1.03,eo(p(t,a,b-a+.4)))}) translateX(${i=='s1'?mix(-30,10,p(t,a,b-a)):0}px)`}
 $('world').style.display=any?'none':'block'
 for(const i of['h1','h2','h3','h4','h5','q1','q2','mam','mam2','sa','sb','z1','z2','d1','d2','e1','e2','g1','g2'])vis(i,0)
 if(!any){
  let x=1080*io(p(t,T.wipe,.8))-540*io(p(t,T.half,.6));if(t<T.wipe)x=0;const z=io(p(t,T.zoom,.55)),b=io(p(t,T.back,.5));x+=540*z-1080*b
  $('F').style.clipPath=`inset(0 0 0 ${x}px)`;$('bar').style.left=(x<=1?-20:x>=1079?1100:x)+'px'
  const ph=eo(p(t,T.ph,.45)),S=mix(1.3,1.16,eo(p(t,-.3,2.4)))+.004*t;for(const i of['E','F'])$(i).style.transform=`scale(${S})`
  $('E').style.filter=`grayscale(${.55*p(t,T.half,.7)}) brightness(${1-.12*p(t,T.half,.7)})`;$('dim').style.opacity=.5*ph;$('gr').style.opacity=1
  // clip in the picture's own space so the edge stays under the line
  $('F').style.clipPath=`inset(-10% -10% -10% ${(x-561.6)/S+561.6}px)`;if(x<=1)$('F').style.clipPath='none'
  if(t<T.wipe+.3){rise('h1',t,-.3,{y:60});out('h1',t,T.wipe-.1)}
  if(t>=T.wipe&&t<T.half+.3){rise('h3',t,T.wipe+.3,{y:120});out('h3',t,T.half)}
  if(t>=T.half&&t<T.ph+.3){rise('h4',t,T.half+.2);rise('h5',t,T.half+.4,{s:1.3});out('h4',t,T.ph);out('h5',t,T.ph)}
  const fL=z*(1-b),fR=b,va=t-T.vib,vb=(va>0&&va<.55)||(va>.8&&va<1.35)?Math.sin(t*170)*7:0
  const place=(id,cx,f,r,vb)=>{const s=1.02+.4*f;$(id).style.visibility=ph>0?'visible':'hidden';$(id).style.transform=`translate(${cx-234+vb}px,${585+(1-ph)*1400+f*150}px) scale(${s}) rotate(${r+vb*.12}deg)`}
  place('p1',x>540||b>0?x-(x-540)*.5-270*(1-z)*(1-b)-(b>0?0:0)+(b>0?-1080*b*.6:0):270,fL,-1.6*(1-fL),vb);if(z>0||b>0)$('p1').style.transform=`translate(${mix(270,540,z)-1100*b-234+vb}px,${585+fL*150}px) scale(${1.02+.4*z}) rotate(${-1.6*(1-z)+vb*.12}deg)`
  const rx=mix(mix(810,1500,z),540,b);place('p2',b>0||z<1?rx:3000,fR,1.6*(1-fR),0)
  document.querySelectorAll('.ck').forEach(e=>e.textContent=clock(t));$('bt1').textContent='98%';$('bt2').textContent=Math.round(mix(96,31,p(t,T.b[0][0],1.3)))+'%'
  const hz=1-p(t,T.zoom-.05,.25);for(const[i,a]of[['lbL',T.labL+.55],['lbR',T.labR+.7],['cL',T.labL+.8],['cR',T.labR+.75]]){const v=eo(p(t,a,.35));$(i).style.opacity=v*hz;$(i).style.transform=i[0]=='c'?`translateY(${(1-v)*90+20}px)`:`translateY(${(1-v)*60-60}px) scale(1.2)`}
  $('p2').style.filter=`brightness(1)`;$('p1').style.filter=`brightness(${mix(1,.62,eo(p(t,T.b[0][0],.3))*(1-z))})`
  const cnt=T.b.filter(e=>t>=e[0]).length;$('nR').textContent=cnt;const la=cnt?T.b[cnt-1][0]:-9;$('cR').firstChild.style.transform=`scale(${1+.16*Math.exp(-(t-la)*9)})`
  $('nn1').style.display=t<T.msg?'block':'none';$('nn2').style.display=cnt?'none':'block'
  N.forEach((d,i)=>{const a=T.b[i][0];if(t<a){d.style.display='none';return}let y=0;for(let j=i+1;j<N.length;j++)y+=eo(p(t,T.b[j][0],.12));const c=p(t,a,.18);d.style.display=y>4.2?'none':'flex';d.style.top=290+y*122+'px';d.style.opacity=cl(c*3)*cl(4.2-y);d.style.transform=`scale(${Math.max(.01,back(c))})`})
  const c=p(t,T.msg,.35);MA.style.display=c>0?'flex':'none';MA.style.top='400px';MA.style.transform=`scale(${Math.max(.01,1.06*back(c))})`
  if(t>=T.zoom&&t<T.j){rise('q1',t,T.vib-.05);rise('q2',t,T.vib+.75);out('q1',t,T.j-.2);out('q2',t,T.j-.2)}
  if(t>=T.j&&t<T.back+.2){rise('mam',t,T.j+.3,{y:200});rise('mam2',t,T.j+.5,{y:260});out('mam',t,T.back);out('mam2',t,T.back)}
  if(t>=T.back){rise('sa',t,T.back+.15,{y:200});rise('sb',t,T.back+.3,{y:260})}
 }
 if(t>=T.pizza&&t<T.diff){rise('z1',t,T.pizza+.1,{y:60});rise('z2',t,T.pizza+.75,{y:80})}
 if(df){const u=t-T.diff,q=eo(p(u,-.1,.8));rise('d1',t,T.diff+.1,{y:50});rise('d2',t,T.sito,{y:330});out('d1',t,T.on-.08);out('d2',t,T.on-.08);if(t>T.on){rise('e1',t,T.on,{y:60});rise('e2',t,T.on+.55,{y:300});out('e1',t,T.tr-.08);out('e2',t,T.tr-.08)}if(t>T.tr){rise('g1',t,T.tr+.1,{y:60});rise('g2',t,T.tr+1.15,{y:300})}
 const off=1-p(t,T.ord-.12,.15);for(const[i,a]of[['se',T.tr+.1],['re',T.tr+1.1]]){const v=p(t,a,.3);$(i).style.display=v>0&&off>0?'flex':'none';$(i).style.opacity=off;$(i).style.transform=`scale(${Math.max(.01,back(v))})`}$('sq').textContent='pizzeria vicino a me'.slice(0,Math.round(20*p(t,T.tr+.3,.7)));$('dz').style.transform=`translateY(${(1-q)*500}px) scale(${1.0+.01*u})`;const k=io(p(t,T.on+.1,.8))-io(p(t,T.tr-.1,.5));$('pg').style.transform=`translateY(${-340*k}px)`;$('ord').style.transform=`scale(${1+.05*Math.sin(Math.max(0,t-T.sito)*8)*(1-k)})`;const od=p(t,T.ord,.3);$('mo').style.display=od>0?'flex':'none';$('mo').style.transform=`scale(${Math.max(.01,back(od))})`}
 if(sas){const u=(t-T.sassi)*1.35,q=eo(p(u,.0,.4));$('lg').style.clipPath=`inset(-5% ${(1-q)*100}% -5% 0)`;$('ln').style.width=eo(p(u,.1,.6))*912+'px';$('hd').style.opacity=p(u,.1,.3);['f1','f2'].forEach((id,i)=>rise(id,u,.35+i*.22));[...$('sv').children].forEach((d,i)=>{const r=eo(p(u,.8+i*.1,.4));d.style.opacity=r;d.style.transform=`translateX(${(1-r)*-60}px)`});const c=back(p(u,1.4,.35));$('cta').style.transform=`scale(${Math.max(.01,c)*(1+.025*Math.sin(Math.max(0,u-1.8)*7))})`;$('cta').style.opacity=cl(c*3)}
 const f=Math.floor(t*30);$('grain').style.transform=`translate(${(f*73)%190}px,${(f*131)%190}px)`}
window.seek=async t=>{draw(t);await new Promise(r=>requestAnimationFrame(()=>r()))}
const seek=window.seek
await seek(0);window.READY=1