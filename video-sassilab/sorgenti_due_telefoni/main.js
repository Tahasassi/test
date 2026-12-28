const $=s=>document.getElementById(s),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k
const p=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,4),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,back=k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)
const T=await(await fetch('timeline.json')).json(); window.TOTAL=T.total
await Promise.all([document.fonts.load('100px DM'),document.fonts.load('italic 100px DM'),document.fonts.load('600 40px "Inter Display"')])
const cache=new Map(),miss=new Set(),dummy=document.createElement('canvas');dummy.width=dummy.height=1
const load=async n=>new Proxy({},{get:(_,i)=>{if(typeof i!='string'||isNaN(i))return;const u=`f/${n}_${String(+i+1).padStart(3,'0')}.${n.endsWith('M')?'png':'jpg'}`;if(cache.has(u))return cache.get(u);miss.add(u);return dummy}})
const barb=await load('barb')
const svN=['Siti web','Montaggio video','Media buying','AI video'];$('sv').innerHTML=svN.map((s,i)=>`<div style="display:flex;align-items:center;gap:22px;height:78px;border-top:2px solid #130d0c22"><svg width=22 height=24 viewBox="0 0 22 24"><path d="M1 1L21 12L1 23Z" fill=#c81e1e /></svg>${s}</div>`).join('')
const vis=(id,o)=>{$(id).style.visibility=o?'visible':'hidden'}
const rise=(id,t,a,o={})=>{const q=eo(p(t,a,.35));vis(id,q>0);$(id).style.opacity=cl(q*1.6);$(id).style.transform=`translateY(${(1-q)*(o.y??90)}px) scale(${mix(o.s??1,1,q)})`;$(id).style.filter=q<.98?`blur(${(1-q)*16}px)`:'none'}

const mk=(host,ic,a,b,tm)=>{const d=document.createElement('div');d.className='no';d.innerHTML=`<span class=ic>${ic}</span><span>${a}<small>${b}</small></span><em>${tm}</em>`;$(host).append(d);return d}
const N=T.b.map(([,tm,n,s])=>mk('ns2','BN','Nuova prenotazione',n+' · '+s.split(' · ')[0],tm)),MA=mk('ns1','M','Mamma','Com’è andata oggi?','18:47')
MA.querySelector('.ic').style.cssText='background:#7d7269;border-radius:50%'
const hm=s=>{const[a,b]=s.split(':');return a*60+ +b},KT=[[0,540],[T.run,540],...T.b.map(x=>[x[0],hm(x[1])]),[T.zoom-.1,1105],[T.vib,1127],[99,1127]]
const clock=t=>{let i=0;while(t>=KT[i+1][0])i++;const m=Math.round(mix(KT[i][1],KT[i+1][1],(t-KT[i][0])/(KT[i+1][0]-KT[i][0])));return Math.floor(m/60)+':'+String(m%60).padStart(2,'0')}
const wall=(id,im,f)=>{const c=$(id).getContext('2d');c.filter=f;c.drawImage(im,350,0,188,402,0,0,440,940);c.filter='none'}
const draw=t=>{
 const sas=t>=T.sassi,df=t>=T.diff&&!sas;$('world').style.display=sas||df?'none':'block';$('sassi').style.display=sas?'block':'none';$('diff').style.display=df?'block':'none'
 for(const i of['q1','q2','mam','mam2','sa','sb','d1','d2'])vis(i,0)
 if(!sas&&!df){
  wall('w1',barb[36],'grayscale(1) brightness(.55)');wall('w2',barb[36],'sepia(.25) brightness(.85)')
  const z=io(p(t,T.zoom,.55)),b=io(p(t,T.back,.5)),x=540+540*z-1080*b;
  $('L').style.left=0;$('L').style.width=Math.max(0,x)+'px';$('R').style.left=x+'px';$('R').style.width=Math.max(0,1080-x)+'px';$('bar').style.left=(x<=0?-20:x>=1080?1100:x)+'px'
  const q=eo(p(t,-.25,.7)),lab=io(p(t,2.15,.4))
  const fL=cl((x-540)/540),fR=cl((540-x)/540),place=(id,w,f,r,vb)=>{const s=(1+.012*Math.min(t,9)/3)+.42*f;$(id).style.transform=`translate(${w/2-234+vb}px,${mix(560,590,lab)+(1-q)*240+f*130}px) scale(${s}) rotate(${r+vb*.12}deg)`}
  const va=t-T.vib,vb=(va>0&&va<.55)||(va>.8&&va<1.35)?Math.sin(t*170)*7:0
  place('p1',Math.max(x,x<540?540:0),fL,-1.6*(1-fL),vb);place('p2',Math.max(1080-x,540),fR,1.6*(1-fR),0)
  document.querySelectorAll('.ck').forEach(e=>e.textContent=clock(t));$('bt1').textContent='98%';$('bt2').textContent=Math.round(mix(96,31,p(t,T.run,T.zoom-T.run)))+'%'
  const h=1-io(p(t,2.05,.3)),hz=1-p(t,T.zoom-.05,.25);$('top').style.opacity=h;$('top').style.transform=`translateY(${(1-h)*-90}px)`;
  const a2=eo(p(t,.75,.3));$('t2').style.opacity=a2;$('t2').style.transform=`translateY(${(1-a2)*50}px)`;$('t2').style.display='inline-block'
  for(const i of['lbL','lbR','cL','cR']){const v=eo(p(t,i[0]=='c'?2.7:2.25,.35));$(i).style.opacity=v*hz;$(i).style.transform=i[0]=='c'?`translateY(${(1-v)*90}px)`:`translateY(${(1-v)*60-130}px) scale(1.25)`}
  // bookings
  const cnt=T.b.filter(e=>t>=e[0]).length;$('nR').textContent=cnt;const la=cnt?T.b[cnt-1][0]:-9;$('cR').firstChild.style.transform=`scale(${1+.16*Math.exp(-(t-la)*9)})`
  $('nn1').style.display=t<T.msg?'block':'none';$('nn2').style.display=cnt?'none':'block'
  N.forEach((d,i)=>{const a=T.b[i][0];if(t<a){d.style.display='none';return}let y=0;for(let j=i+1;j<N.length;j++)y+=eo(p(t,T.b[j][0],.28));const c=p(t,a,.3);d.style.display=y>4.2?'none':'flex';d.style.top=290+y*122+'px';d.style.opacity=cl(c*3)*cl(4.2-y);d.style.transform=`scale(${Math.max(.01,back(c))})`})
  const c=p(t,T.msg,.35);MA.style.display=c>0?'flex':'none';MA.style.top='420px';MA.style.transform=`scale(${Math.max(.01,1.06*back(c))})`
  if(t>=T.zoom+.2&&t<T.msg+.55){const o=1-p(t,T.msg+.3,.2);rise('q1',t,T.zoom+.4);rise('q2',t,T.vib+.35);$('q1').style.opacity*=o;$('q2').style.opacity*=o}
  if(t>=T.msg+.55&&t<T.back+.3){rise('mam',t,T.msg+.6,{y:200});rise('mam2',t,T.msg+.85,{y:260})}
  if(t>=T.back){rise('sa',t,T.back+.3,{y:200});rise('sb',t,T.back+.55,{y:260});$('cR').style.opacity=0}
 }
 if(df){const u=t-T.diff;rise('d1',t,T.diff+.05,{y:60});rise('d2',t,T.sito,{y:300});const q=eo(p(t,T.sito-.1,.7));$('br').style.opacity=cl(q*3);$('br').style.transform=`translateY(${(1-q)*1000-u*10}px) rotateX(${mix(40,8,q)}deg) rotateY(${mix(-25,-7,q)+u*2.5}deg) rotateZ(${mix(6,-1.5,q)}deg)`;$('st').getContext('2d').drawImage(barb[cl(Math.floor((t-T.sito+.1)*24),0,71)],0,0,1440,804)}
 if(sas){const u=t-T.sassi,q=eo(p(u,.0,.4));$('lg').style.clipPath=`inset(-5% ${(1-q)*100}% -5% 0)`;$('ln').style.width=eo(p(u,.1,.6))*912+'px';$('hd').style.opacity=p(u,.1,.3);['f1','f2'].forEach((id,i)=>rise(id,u,.35+i*.22));[...$('sv').children].forEach((d,i)=>{const r=eo(p(u,.8+i*.1,.4));d.style.opacity=r;d.style.transform=`translateX(${(1-r)*-60}px)`});const c=back(p(u,1.4,.35));$('cta').style.transform=`scale(${Math.max(.01,c)*(1+.025*Math.sin(Math.max(0,u-1.8)*7))})`;$('cta').style.opacity=cl(c*3)}
 const f=Math.floor(t*30);$('grain').style.transform=`translate(${(f*73)%190}px,${(f*131)%190}px)`}
window.seek=async t=>{miss.clear();draw(t);if(miss.size){if(cache.size>14){for(const b of cache.values())b.close();cache.clear();miss.clear();draw(t)}for(const u of[...miss])cache.set(u,await createImageBitmap(await(await fetch(u)).blob()));miss.clear();draw(t);if(miss.size)throw Error('frame mancanti')}}
const seek=window.seek
await seek(0);window.READY=1