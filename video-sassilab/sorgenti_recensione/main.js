const $=s=>document.getElementById(s),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k
const p=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,4),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,back=k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)
const T=await(await fetch('timeline.json')).json(); window.TOTAL=T.total
await Promise.all([document.fonts.load('100px DM'),document.fonts.load('italic 100px DM'),document.fonts.load('600 40px "Inter Display"')])
const cache=new Map(),miss=new Set(),dummy=document.createElement('canvas');dummy.width=dummy.height=1
const load=async n=>new Proxy({},{get:(_,i)=>{if(typeof i!='string'||isNaN(i))return;const u=`f/${n}_${String(+i+1).padStart(3,'0')}.${n.endsWith('M')?'png':'jpg'}`;if(cache.has(u))return cache.get(u);miss.add(u);return dummy}})
const [cafe,uomo,cafeM,uomoM]=await Promise.all(['cafe','uomo','cafeM','uomoM'].map(load))
const svN=['Siti web','Montaggio video','Media buying','AI video'];$('sv').innerHTML=svN.map((s,i)=>`<div style="display:flex;align-items:center;gap:22px;height:78px;border-top:2px solid #130d0c22"><svg width=22 height=24 viewBox="0 0 22 24"><path d="M1 1L21 12L1 23Z" fill=#c81e1e /></svg>${s}</div>`).join('')
const lay=(id,f,grads,op)=>{const c=$(id).getContext('2d');c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.clearRect(0,0,1080,1920);f(c);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none';c.globalCompositeOperation='source-atop';for(const[y0,y1,st]of grads){const g=c.createLinearGradient(0,y0,0,y1);st.forEach(([o,k])=>g.addColorStop(o,k));c.fillStyle=g;c.fillRect(0,0,1080,1920)}}
const sign=c=>{c.fillStyle='#2a1c3a';c.font='27px DM';c.textAlign='center';c.textBaseline='middle';c.fillText('La tua attività',570,917)}
const G=(a,b,d,e)=>[0,1920,[[0,`rgba(7,6,14,${a})`],[.22,`rgba(7,6,14,${b})`],[.4,`rgba(7,6,14,${d})`],[.75,`rgba(7,6,14,${d})`],[1,`rgba(7,6,14,${e})`]]]
const man=(uu,dim)=>{const i=cl(Math.floor(uu*30),0,95),z=1.3+.05*uu,tf=c=>{c.setTransform(z,0,0,z,620*(1-z)-70,1150*(1-z)+170);c.filter='brightness(1.35)'},v=[[0,1920,[[0,'rgba(10,6,5,.95)'],[.24,'rgba(10,6,5,.85)'],[.42,`rgba(10,6,5,${.4+dim})`],[.8,`rgba(10,6,5,${.05+dim})`],[1,'rgba(10,6,5,.7)']]]]
 $('bg').style.filter='none';$('fg').style.display='block';lay('bg',c=>{c.fillStyle='#050304';c.fillRect(0,0,1080,1920);tf(c);c.drawImage(uomo[i],0,0)},v);lay('fg',c=>{tf(c);c.drawImage(uomoM[i],400,860)},v)}
const base=(c,fr,al)=>{const i=cl(Math.floor(fr),0,175),f=fr-i;const d=(im,a)=>{if(a<=.02)return;c.globalAlpha=a;c.save();c.translate(0,285);c.scale(1,-1);c.drawImage(im,0,0,1080,64,0,0,1080,286);c.restore();c.drawImage(im,0,285)};d(cafe[i],al);d(cafe[i+1],al*cl(f));c.globalAlpha=1}
const LP=150
const cafeS=(t,z,gr,mask)=>{const tf=c=>c.setTransform(z,0,0,z,540*(1-z),1150*(1-z)),x=t*22,a=x%LP,b=x>=LP&&a<24
 $('bg').style.filter='none';lay('bg',c=>{tf(c);base(c,a,1);if(b)base(c,LP+a,1-a/24);sign(c)},gr)
 $('fg').style.display=mask?'block':'none';if(mask)lay('fg',c=>{tf(c);c.drawImage(cafeM[cl(Math.floor(a),0,176)],0,285);c.clearRect(0,980,1080,10);sign(c)},gr)}
const esc=s=>s.replace(/(niente\.|due anni fa\.|sei\.|altrove\.)/g,'<i>$1</i>')
const last=(L,t)=>{let r='';for(const[a,s]of L)if(t>=a)r=s;return r}
const S=[...$('ss').children],vis=(id,o)=>{$(id).style.visibility=o?'visible':'hidden'}
const rise=(id,t,a,o={})=>{const q=eo(p(t,a,.35));vis(id,q>0);$(id).style.opacity=cl(q*1.6);$(id).style.transform=`translateY(${(1-q)*(o.y??90)}px) scale(${mix(o.s??1,1,q)})`;$(id).style.filter=q<.98?`blur(${(1-q)*16}px)`:'none'}
const draw=t=>{
 const sas=t>=T.sassi;$('world').style.display=sas?'none':'block';$('sassi').style.display=sas?'block':'none'
 for(const i of['nes','bas','h1','h2','dir','van','card','n4','tp'])vis(i,0)
 $('tp').style.opacity=0;const C=$('card');C.style.filter='none'
 if(t<T.off){ // first review
  const k=t/T.off,del=t>=T.dele;cafeS(t,1.02+.1*k,[G(.78,.64,.08,.35)],false)
  vis('h1',1);$('h1').style.opacity=1
  const out=io(p(t,T.off-.28,.28));vis('card',1);C.style.transform=`translateY(${out*-160}px) scale(${(1+.03*k)*(1-.25*out)}) rotate(${-.8+.5*k}deg)`;C.style.opacity=1-out;$('h1').style.opacity=1-out
  C.style.background='#fffaf2';$('who').textContent='Un cliente che non hai mai visto';$('sub').textContent=del?'eliminazione…':'sta scrivendo…';$('av').textContent='?'
  const n=t>=T.d[T.d.length-1][0]?0:t>=.3?1:0;S.forEach((s,i)=>{const q=i<n?back(p(t,.3,.25)):0;s.style.fill=i<n?'#c81e1e':'#e2d9cd';s.style.transform=i<n?`scale(${.6+.4*q})`:'none'})
  $('tt').innerHTML=esc(del?last(T.d,t):last(T.a,t));$('cur').style.opacity=(t<T.pub&&t>.45)||t>T.dele||Math.floor(t*2.4)%2?1:0
  $('pb').textContent='Pubblica';$('pb').style.background=t>T.ea[5]&&!del?'#c81e1e':'#cdbfb0';$('pb').style.transform='none';$('ann').style.color=t>T.dele-.12?'#c81e1e':'#8b7f76';$('ann').style.transform=`scale(${1-.1*Math.sin(p(t,T.dele-.1,.2)*Math.PI)})`
  if(t>T.pub-.3){vis('tp',1);const q=io(p(t,T.pub+.62,.38)),h=Math.sin((t-T.pub)*13)*5*(1-q);$('tp').style.left=mix(790,540,q)+h+'px';$('tp').style.top=mix(792,794,q)+'px';$('tp').style.opacity=p(t,T.pub-.3,.2)*(1-p(t,T.dele+.1,.2));$('tp').style.transform=`scale(${1-.25*Math.sin(p(t,T.dele-.1,.2)*Math.PI)})`}
 }else if(t<T.man){const u=t-T.off,o=u<.05?.55:u<.1?.25:.8;cafeS(t,1.05+.03*u,[G(.7,.35,0,.5),[690,990,[[0,`rgba(5,6,13,${o*.45})`],[1,`rgba(5,6,13,${o})`]]]],true);rise('nes',t,T.off+.22,{y:260});rise('dir',t,T.off+.75)
 }else if(t<T.on){const u=t-T.man;man(u,0);rise('van',t,T.man+.1);rise('bas',t,T.man+.7,{y:160});$('bg').style.opacity=1
 }else if(!sas){const u=t-T.on,fl=u<.05?.7:u<.1?.2:u<.14?.5:0;cafeS(u+.6,Math.max(1.02,1.09-.012*u),[G(.78,.62,.12+fl,.4)],false);rise('h2',t,T.on+.05,{y:40})
  const q=eo(p(t,T.on+.25,.45));vis('card',1);C.style.opacity=cl(q*2);C.style.transform=`translateY(${(1-q)*700}px) rotate(${(1-q)*5+.7}deg)`;$('who').textContent='Lo stesso cliente';$('sub').textContent=t>T.ok?'pubblicata adesso':'sta scrivendo…';$('av').textContent=':)'
  S.forEach((s,i)=>{const z=back(p(t,T.on+.5+i*.09,.26)),v=t>T.on+.5+i*.09;s.style.fill=v?'#c81e1e':'#e2d9cd';s.style.transform=v?`scale(${.5+.5*z})`:'none'})
  $('tt').textContent=last(T.b,t);$('cur').style.opacity=t<T.ok?1:0;$('ann').style.color='#8b7f76';$('ann').style.transform='none'
  const dn=t>=T.ok;$('pb').textContent=dn?'Pubblicata ✓':'Pubblica';$('pb').style.background=dn?'#1d8a4b':'#c81e1e';$('pb').style.transform=`scale(${1-.1*Math.sin(p(t,T.ok-.08,.2)*Math.PI)})`
  const z=p(t,T.ok+.22,.32);vis('n4',z>0);$('n4').style.transform=`scale(${Math.max(.01,back(z))}) rotate(-2deg)`
 }
 if(sas){const u=t-T.sassi,q=eo(p(u,.0,.4));$('lg').style.clipPath=`inset(-5% ${(1-q)*100}% -5% 0)`;$('ln').style.width=eo(p(u,.1,.6))*912+'px';$('hd').style.opacity=p(u,.1,.3);['f1','f2'].forEach((id,i)=>rise(id,u,.35+i*.22));[...$('sv').children].forEach((d,i)=>{const r=eo(p(u,.8+i*.1,.4));d.style.opacity=r;d.style.transform=`translateX(${(1-r)*-60}px)`});const c=back(p(u,1.4,.35));$('cta').style.transform=`scale(${Math.max(.01,c)*(1+.025*Math.sin(Math.max(0,u-1.8)*7))})`;$('cta').style.opacity=cl(c*3)}
 const f=Math.floor(t*30);$('grain').style.transform=`translate(${(f*73)%190}px,${(f*131)%190}px)`}
window.seek=async t=>{miss.clear();draw(t);if(miss.size){if(cache.size>14){for(const b of cache.values())b.close();cache.clear();miss.clear();draw(t)}for(const u of[...miss])cache.set(u,await createImageBitmap(await(await fetch(u)).blob()));miss.clear();draw(t);if(miss.size)throw Error('frame mancanti')}}
const seek=window.seek
await seek(0);window.READY=1