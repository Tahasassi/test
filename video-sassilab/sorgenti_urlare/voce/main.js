const $=s=>document.getElementById(s),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k
const p=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,4),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,back=k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)
const T=await(await fetch('timeline.json')).json(); window.TOTAL=T.total
await Promise.all([document.fonts.load('100px DM'),document.fonts.load('italic 100px DM'),document.fonts.load('600 40px "Inter Display"')])
const svN=['Siti web','Montaggio video','Media buying','AI video'];$('sv').innerHTML=svN.map((s,i)=>`<div style="display:flex;align-items:center;gap:22px;height:78px;border-top:2px solid #130d0c22"><svg width=22 height=24 viewBox="0 0 22 24"><path d="M1 1L21 12L1 23Z" fill=#c81e1e /></svg>${s}</div>`).join('')
const vis=(id,o)=>{$(id).style.visibility=o?'visible':'hidden'}
const rise=(id,t,a,o={})=>{const q=eo(p(t,a,.35));vis(id,q>0);$(id).style.opacity=cl(q*1.6);$(id).style.transform=`translateY(${(1-q)*(o.y??90)}px) scale(${mix(o.s??1,1,q)})`;$(id).style.filter=q<.98?`blur(${(1-q)*16}px)`:'none'}
await Promise.all([...document.images].map(i=>i.decode()))
const K=['A','B','C','D','E','F','G','H','I','L']
const PO=[['#e0101a','#ffe600','OFFERTA<br>!!!!!',120],['#ffe600','#e0101a','SCONTO<br>-50%<br>!!!',150],['#111','#ff2bd0','SOLO<br>OGGI<br>!!!!',170],['#0b38ff','#fff','ULTIMI<br>PEZZI<br>!!!',150]]
$('feed').innerHTML=PO.map(([b,c,x,s],i)=>`<div class=post style="top:${i*1300}px;padding-bottom:330px;background:${b};color:${c};font-size:${s}px"><div>${x}</div></div>`).join('')+`<div class=post style="top:${4*1300}px;background:url(i/camX.jpg) 50% 0/cover"></div>`
const SW=[1.5,2.0,2.45,3.0]
// a shout: lands large, shakes, settles
const shout=(id,t,a,r=0)=>{const q=p(t,a,.16),d=Math.exp(-(t-a)*7);vis(id,q>0);$(id).style.opacity=cl(q*2);$(id).style.transform=`translate(${Math.sin(t*90)*16*d}px,${Math.cos(t*77)*10*d}px) scale(${mix(1.7,1,eo(q))+.02*Math.max(0,t-a)}) rotate(${r}deg)`}
const cam=(n,zb,zf,x=0,y=0)=>{const b=$(n).querySelector('.ib'),f=$(n).querySelector('.ifg');b.style.transform=`translate(${x}px,${y}px) scale(${zb})`;if(f)f.style.transform=`translate(${x}px,${y}px) scale(${zf})`}
const draw=t=>{
 const sas=t>=T.sassi;$('world').style.display=sas?'none':'block';$('sassi').style.display=sas?'block':'none'
 let n='A';for(const k of K)if(t>=T[k])n=k
 for(const k of K)$(k).style.display=k==n&&!sas?'block':'none'
 const u=t-T[n],old=n<'D'&&!sas,f=Math.floor(t*30),jx=old?Math.sin(f*2.1)*1.6:0,jy=old?Math.cos(f*3.7)*2:0;let fl=0
 if(n=='A'){const h=Math.exp(-Math.max(0,u-2.2)*6)*(u>2.2?1:0);cam('A',1.03+.025*u,1.035+.045*u,jx+Math.sin(t*80)*12*h,jy);vis('a1',1);rise('a2',t,1.7,{y:50});shout('a3',t,2.2,-3)}
 if(n=='B'){cam('B',1.03+.013*u,1.035+.024*u,jx,jy);const o=1-p(u,3.2,.15);[['b1',.08,-5],['b2',.82,3],['b3',1.68,-3],['b4',2.62,-6]].forEach(([i,a,r])=>{shout(i,u,a,r);$(i).style.opacity*=i=='b4'?o:mix(.0,1,o)});rise('b5',u,3.32,{y:50});rise('b6',u,4.6,{y:70})}
 if(n=='C'){cam('C',1.75+.05*u,1,40+jx,-10+jy);rise('c1',u,.12,{y:60})}
 if(n=='D'){cam('D',1.02+.045*u,1);$('D').querySelector('.ib').style.filter=`brightness(1.35) saturate(${.75})`;rise('d1',u,.48,{y:40});rise('d2',u,1.08,{y:40})}
 if(n=='E'){$('telp').style.transform=`translateX(${mix(-330,-1230,io(p(u,-.4,2.6)))}px)`;rise('e1',u,.1,{y:50});rise('e2',u,.55,{y:160})}
 if(n=='F'){const q=eo(p(u,0,.5));let y=0;SW.forEach(a=>y+=eo(p(u,a,.32)));const z=io(p(u,3.6,.45));$('feed').style.transform=`translateY(${-y*1300}px)`;$('ph').style.transform=`translateY(${(1-q)*900-z*330}px) rotateX(${mix(30,8,q)*(1-z)}deg) rotateY(${(mix(-24,-9,q)+u*2)*(1-z)}deg) rotateZ(${2.5*q*(1-z)}deg) scale(${1+z*.85})`
  rise('g1',u,.15,{y:50});rise('g2',u,2.18,{y:150});const ho=1-p(u,3.55,.2);$('g1').style.opacity*=ho;$('g2').style.opacity*=ho;const A=[...SW].reverse().find(a=>u>=a-.12),s=A==null?-1:p(u,A-.12,.36);$('fin').style.opacity=s>=0&&s<1?Math.sin(s*Math.PI):0;$('fin').style.left='440px';$('fin').style.top=mix(980,420,eo(cl(s)))+'px'}
 if(n=='G'){cam('G',1.02+.02*u,1.025+.042*u);rise('h1',u,.1,{y:40});rise('h2',u,1.08,{y:240});fl=u>1.5?.85*Math.exp(-(u-1.5)*13):0}
 if(n=='H'){cam('H',1.12-.03*u,1,-10,0);rise('k1',u,.05,{y:40});rise('k2',u,.45,{y:120})}
 if(n=='I'){cam('I',1.03+.02*u,1.035+.05*u);rise('l1',u,.12,{y:260})}
 if(n=='L'){cam('L',1.02+.014*u,1.022+.028*u);rise('m0',u,.12,{y:50});rise('m1',u,.55,{y:240})}
 if(t>T.D&&u<.1&&n=='D')fl=0
 $('fl').style.opacity=sas?0:fl
 if(sas){const u=t-T.sassi,q=eo(p(u,.0,.4));$('lg').style.clipPath=`inset(-5% ${(1-q)*100}% -5% 0)`;$('ln').style.width=eo(p(u,.1,.6))*912+'px';$('hd').style.opacity=p(u,.1,.3);['f1','f2'].forEach((id,i)=>rise(id,u,[1.15,2.25][i]));[...$('sv').children].forEach((d,i)=>{const r=eo(p(u,2.7+i*.1,.4));d.style.opacity=r;d.style.transform=`translateX(${(1-r)*-60}px)`});const c=back(p(u,3.2,.35));$('cta').style.transform=`scale(${Math.max(.01,c)*(1+.025*Math.sin(Math.max(0,u-3.6)*7))})`;$('cta').style.opacity=cl(c*3)}
$('grain').style.transform=`translate(${(f*73)%190}px,${(f*131)%190}px)`;$('grain').style.opacity=old?.3:.12}
draw(0);window.seek=draw;window.READY=1