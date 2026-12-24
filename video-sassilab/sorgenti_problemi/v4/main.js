const $=s=>document.getElementById(s),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k
const p=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,4),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,back=k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)
const T=await(await fetch('timeline.json')).json(); window.TOTAL=T.total
await Promise.all([document.fonts.load('100px DM'),document.fonts.load('italic 100px DM'),document.fonts.load('600 40px "Inter Display"')])
const O=['posto','cerco','insta','post','chiuso','altro','tu','oppure','bello','sassi']
const C={posto:0,cerco:2.4,insta:6.24,post:7.52,chiuso:10.62,altro:12.3,tu:14.98,oppure:17.42,bello:18.8,sassi:22.2}
const LOST=T.altro.words[4]+.32
const WS=[]
document.querySelectorAll('[data-w]').forEach(el=>{const[n,a,b]=el.dataset.w.split(' ');for(let i=+a;i<+b;i++){const s=document.createElement('span');s.className='w';let x=T[n].text[i].replace(/'/g,'’').replace('...','…');if(n=='altro'&&i==3)x='quest’altro';if(n=='chiuso'&&i==0)x='Ma';s.textContent=x;el.append(s,' ');WS.push([s,T[n].words[i]])}})
const cache=new Map(),miss=new Set(),dummy=document.createElement('canvas');dummy.width=dummy.height=1
const load=async n=>new Proxy({},{get:(_,i)=>{if(typeof i!='string'||isNaN(i))return;const u=`f/${n}_${String(+i+1).padStart(3,'0')}.${n.endsWith('M')?'png':'jpg'}`;if(cache.has(u))return cache.get(u);miss.add(u);return dummy}})
const [cafe,uomo,cafeM,uomoM,pzz]=await Promise.all(['cafe','uomo','cafeM','uomoM','pzz'].map(load))
for(let i=0;i<9;i++){const d=document.createElement('div');d.className='g';d.style.cssText=`left:${(i%3)*201}px;top:${Math.floor(i/3)*201}px;width:197px;height:197px;background:${i<6?['#b9aea2','#a89c90','#c4bab0','#9d9287','#b3a89c','#aca195'][i]:'#e6dfd6'}`;d.innerHTML=i<6?`<svg width=197 height=197 viewBox="0 0 100 100" stroke=#f3efe9 stroke-width=3 fill=none opacity=.75>${['<circle cx=50 cy=50 r=20 /><path d="M36 64L64 36"/>','<path d="M20 74l22-28 14 16 10-12 16 24z"/>','<rect x=28 y=34 width=44 height=34 rx=5 /><circle cx=50 cy=51 r=9 />','<path d="M28 40h44M28 52h44M28 64h26"/>','<path d="M20 74l22-28 14 16 10-12 16 24z"/>','<circle cx=50 cy=50 r=20 />'][i]}</svg>`:'';$('grid').append(d)}
const svN=['Siti web','Montaggio video','Media buying','AI video'];$('sv').innerHTML=svN.map((s,i)=>`<div style="display:flex;align-items:center;gap:22px;height:78px;border-top:2px solid #130d0c22"><svg width=22 height=24 viewBox="0 0 22 24"><path d="M1 1L21 12L1 23Z" fill=#c81e1e /></svg>${s}</div>`).join('')
const lay=(id,f,grads,op)=>{const c=$(id).getContext('2d');c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.clearRect(0,0,1080,1920);f(c);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none';c.globalCompositeOperation='source-atop';for(const[y0,y1,st]of grads){const g=c.createLinearGradient(0,y0,0,y1);st.forEach(([o,k])=>g.addColorStop(o,k));c.fillStyle=g;c.fillRect(0,0,1080,1920)}}
const TXT=[...document.querySelectorAll('[data-s]')],Q='la tua attività'
const sign=c=>{c.fillStyle='#2a1c3a';c.font='27px DM';c.textAlign='center';c.textBaseline='middle';c.fillText('La tua attività',570,917)}
const G=(a,b,d,e)=>[0,1920,[[0,`rgba(7,6,14,${a})`],[.22,`rgba(7,6,14,${b})`],[.4,`rgba(7,6,14,${d})`],[.75,`rgba(7,6,14,${d})`],[1,`rgba(7,6,14,${e})`]]]
const cafeS=(fr,z,gr,blur)=>{const i=cl(Math.floor(fr),0,176),tf=c=>c.setTransform(z,0,0,z,540*(1-z),1150*(1-z))
 lay('bg',c=>{tf(c);c.save();c.translate(0,285);c.scale(1,-1);c.drawImage(cafe[i],0,0,1080,64,0,0,1080,286);c.restore();c.drawImage(cafe[i],0,285);sign(c)},gr)
 $('bg').style.filter=blur?`blur(${blur}px)`:'none'
 if(blur)$('fg').style.display='none';else{$('fg').style.display='block';lay('fg',c=>{tf(c);c.drawImage(cafeM[i],0,285);c.clearRect(0,980,1080,10);sign(c)},gr)}}
const img=async u=>{const i=new Image;i.src=u;await i.decode();return i},[VU,VM]=await Promise.all([img('vuoto.jpg'),img('vuotoM.png')])
const OFF=T.tu.words[5]-.04
const vuoto=(u,t)=>{const z=1.02+.035*u,o=t>=OFF?1:0,fl=t>=OFF-.16&&t<OFF-.09?.5:0,k=Math.max(o,fl),tf=c=>c.setTransform(z,0,0,z,540*(1-z),1150*(1-z)),v=[[0,1920,[[0,'rgba(7,6,14,.9)'],[.2,'rgba(7,6,14,.78)'],[.36,`rgba(7,6,14,${.12+.62*k})`],[.8,`rgba(7,6,14,${.12+.6*k})`],[1,'rgba(7,6,14,.75)']]]]
 $('bg').style.filter='none';$('fg').style.display='block';lay('bg',c=>{tf(c);c.drawImage(VU,0,0);c.fillStyle='#2a1c3a';c.font='43px DM';c.textAlign='center';c.textBaseline='middle';c.fillText('La tua attività',921,508)},v);lay('fg',c=>{tf(c);c.drawImage(VM,0,0)},v)}
const flat=(a,b)=>{$('bg').style.filter='none';$('fg').style.display='none';lay('bg',c=>{const g=c.createRadialGradient(540,1000,0,540,1000,1250);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(0,0,1080,1920)},[])}
const show=(id,o)=>{$(id).style.visibility=o?'visible':'hidden'}
const pop=(id,t,a,r=0)=>{const q=p(t,a,.32);$(id).style.visibility=q>0?'visible':'hidden';$(id).style.transform=`scale(${Math.max(.01,back(q))}) rotate(${r}deg)`}
const tap=(t,b,at)=>{const q=p(t,at-.12,.4);$(t==null?'':b[0]).style.opacity=q>0&&q<1?Math.sin(q*Math.PI):0;$(b[0]).style.transform=`scale(${1.5-.7*q})`;$(b[1]).style.transform=`scale(${1-.07*Math.sin(p(t,at,.22)*Math.PI)})`}
function frame(t){
 let n=O[0];for(const i of O)if(t>=C[i])n=i
 const j=O.indexOf(n),D=(O[j+1]?C[O[j+1]]:T.total)-C[n],u=t-C[n],k=u/D,W=T[n].words
 $('world').style.display=n=='sassi'?'none':'block';$('sassi').style.display=n=='sassi'?'block':'none'
 for(const e of TXT)e.style.display=e.dataset.s==n&&!(e.dataset.out&&t>+e.dataset.out)?'block':'none'
 for(const[s,a]of WS){const h=a<.2,q=h?1:eo(p(t,a-.06,.26));s.style.opacity=cl(q*1.6);s.style.transform=`translateY(${(1-q)*56}px) rotate(${(1-q)*3}deg)`;s.style.filter=q<.98?`blur(${(1-q)*12}px)`:'none'}
 for(const i of['op','n3','n4','n5','n6'])show(i,0)
 // backgrounds
 const punch=1+.05*(1-eo(p(u,0,.3)))
 if(n=='posto')cafeS(t*30,1.03+.07*k,[G(.8,.55,0,.6)],0)
 if(n=='cerco'||n=='insta'||n=='post')cafeS(t*18,1.16,[G(.86,.74,.62,.8)],16)
 if(n=='chiuso'){cafeS(100+u*30,(1.03+.05*k)*punch,[G(.8,.5,0,.5)],0);pop('op',t,W[2]+.38,-2)}
 if(n=='altro')flat('#5a0c0f','#120304')
 if(n=='tu')vuoto(u,t)
 if(n=='bello')cafeS(u*30,1.03+.04*k,[G(.7,.36,0,.25)],0)
 const wc='#f4eee2';$('world').style.color=wc;for(const e of TXT)if(e.classList.contains('l'))e.style.textShadow=''
 // phone
 const P=$('ph'),on=['cerco','insta','post','altro','bello'].includes(n);P.style.display=on?'block':'none'
 if(on){const t0=n=='insta'||n=='post'?t-C.cerco:u,q=eo(p(t0,0,.55));let rx=mix(34,11,q),ry=mix(-30,-12,q)+t0*2.2,rz=mix(9,3.5,q),y=(1-q)*1100,x=0,s=1
  if(n=='altro'||n=='bello'){ry=mix(30,12,q)-u*3;rz=mix(-9,-3.5,q)}
  if(n=='insta')s=1+.02*k;if(n=='post')s=1.02+.05*eo(p(t,W[2]-.1,.35))
  P.style.transform=`translate(${x}px,${y}px) scale(${s}) rotateX(${rx}deg) rotateY(${ry}deg) rotateZ(${rz}deg)`
  const sw=io(p(t,T.insta.words[2]-.12,.34)),bk=n=='cerco'||n=='insta'||n=='post'
  $('s1').style.display=bk?'block':'none';$('s1').style.transform=`translateX(${-sw*35}%)`
  $('s2').style.display=bk?'block':'none';$('s2').style.transform=`translateX(${(1-sw)*100}%)`
  $('s3').style.display=n=='altro'?'block':'none';$('s4').style.display=n=='bello'?'block':'none'
  P.style.filter=n=='post'?`grayscale(${p(t,W[2]-.1,.3)}) brightness(${1-.28*p(t,W[2]-.1,.3)})`:'none'
  const c=Math.floor(p(t,2.75,.95)*Q.length);$('ty').textContent=Q.slice(0,c)+(c<Q.length||Math.floor(t*3)%2?'|':'')
  ;[...$('rs').children].forEach((d,i)=>{const r=eo(p(t,4.0+i*.16,.35));d.style.opacity=r;d.style.transform=`translateY(${(1-r)*120}px)`})
 }
 if(n=='altro'){const c=$('pz').getContext('2d'),i=cl(Math.floor(u*18),0,49);c.drawImage(pzz[i],600,20,820,875,0,0,600,640);tap(t,['t3','b3'],W[4]+.12);pop('n3',t,LOST,3)}
 if(n=='bello'){const c=$('hr').getContext('2d'),i=cl(Math.floor(u*30)+20,0,176);c.drawImage(cafe[i],210,390,720,912,0,0,600,760);c.fillStyle='#2a1c3a';c.font='23px DM';c.textAlign='center';c.textBaseline='middle';c.fillText('La tua attività',300,202);tap(t,['t4','b4'],W[5]+.05);pop('n4',t,W[5]+.18,-3);pop('n5',t,W[6]-.02,2);pop('n6',t,W[6]+.3,-1.5)}
 // countdown
 const H=$('hud'),lost=t>=LOST&&n!='bello',won=n=='bello'&&t>=W[5]+.18,left=Math.max(0,Math.ceil(LOST-t))
 H.style.display=n=='bello'&&!won?'none':'flex'
 $('ht').textContent=won?'Cliente conquistato':lost?'Cliente perso':'Stai perdendo un cliente'
 $('hn').textContent=won?'+3':lost?'0':left;H.style.background=won?'#1d8a4b':lost?'#c81e1e':'#120808e6';$('hn').style.background=won?'#fff6ea':lost?'#120808':'#c81e1e';$('hn').style.color=won?'#1d8a4b':'#fff6ea'
 $('hbar').style.width=won||lost?'0':cl(t/LOST)*100+'%'
 const beat=lost?Math.exp(-(t-LOST)*9):won?Math.exp(-(t-W[5]-.18)*9):.28*Math.exp(-((LOST-t<4?1:.5)*0+(1-((LOST-t)%1+1)%1))*8);$('hn').style.transform=`scale(${1+.35*beat})`;H.style.transform=`scale(${1+(lost||won?.1*beat:0)})`
 if(n=='sassi'){const q=eo(p(u,.0,.4));$('lg').style.clipPath=`inset(-5% ${(1-q)*100}% -5% 0)`;$('ln').style.width=eo(p(u,.1,.6))*912+'px';$('hd').style.opacity=p(u,.1,.3);[...$('sv').children].forEach((d,i)=>{const r=eo(p(u,.7+i*.12,.4));d.style.opacity=r;d.style.transform=`translateX(${(1-r)*-60}px)`});const c=back(p(u,1.9,.35));$('cta').style.transform=`scale(${Math.max(.01,c)*(1+.025*Math.sin(Math.max(0,u-2.3)*7))})`;$('cta').style.opacity=cl(c*3)}
}
const draw=t=>{
 const u=t-C.oppure,rw=u>=0&&t<C.bello,RW=$('rw');RW.style.display=rw?'block':'none'
 if(rw){const q=p(u,.0,1.0),src=mix(C.tu-.2,1.9,io(q));frame(src);const v=1-p(u,.95,.15);$('rl').style.opacity=v;$('world').style.transform=v>0?`translateX(${Math.sin(u*97)*16*v}px) skewX(${Math.sin(u*61)*1.6*v}deg)`:'none';$('world').style.filter=`brightness(${mix(.62,1,0)}) saturate(${.55})`
  const o=eo(p(t,T.oppure.words[0]-.05,.25));$('opw').style.opacity=o;$('opw').style.transform=`scale(${1.25-.25*o+.05*u})`}
 else{frame(t);$('world').style.transform='none';$('world').style.filter='none'}
 const f=Math.floor(t*30);$('grain').style.transform=`translate(${(f*73)%190}px,${(f*131)%190}px)`}
window.seek=async t=>{miss.clear();draw(t);if(miss.size){if(cache.size>14){for(const b of cache.values())b.close();cache.clear();miss.clear();draw(t)}for(const u of[...miss])cache.set(u,await createImageBitmap(await(await fetch(u)).blob()));miss.clear();draw(t);if(miss.size)throw Error('frame mancanti')}}
const seek=window.seek
await seek(0);window.READY=1