const $=s=>document.getElementById(s),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k
const p=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,4),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,back=k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)
const T=await(await fetch('timeline.json')).json();const V=T.v,Q=T.p2;window.TOTAL=T.total
await Promise.all(['700 50px TH','400 40px TH','50px DM','italic 50px DM','600 30px Inter Display','700 30px Inter Display','900 30px Inter Display'].map(f=>document.fonts.load(f,'aà€')))
const svN=['Siti web','Montaggio video','Media buying','AI video'];$('sv').innerHTML=svN.map((s,i)=>`<div style="display:flex;align-items:center;gap:22px;height:78px;border-top:2px solid #130d0c22"><svg width=22 height=24 viewBox="0 0 22 24"><path d="M1 1L21 12L1 23Z" fill=#c81e1e /></svg>${s}</div>`).join('')
const vis=(id,o)=>{$(id).style.visibility=o?'visible':'hidden'}
const rise=(id,t,a,o={})=>{const q=eo(p(t,a,.35));vis(id,q>0);$(id).style.opacity=cl(q*1.6);$(id).style.transform=`translateY(${(1-q)*(o.y??90)}px) scale(${mix(o.s??1,1,q)})`;$(id).style.filter=q<.98?`blur(${(1-q)*16}px)`:'none'}
await Promise.all([...document.images].map(i=>i.decode()))
// ---- the receipt, drawn once. Units: 800 wide; texture at 2x
const W=800,H=2400,K=2,ROW=330,R0=300
const rnd=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(7)
const mk=()=>{const c=document.createElement('canvas');c.width=W*K;c.height=H*K;const x=c.getContext('2d');x.scale(K,K);return[c,x]}
const [tex,x]=mk();x.fillStyle='#fbf8f1';x.fillRect(0,0,W,H)
for(let i=0;i<9000;i++){x.fillStyle=rnd()>.5?'#e9e2d255':'#ffffff88';x.fillRect(rnd()*W,rnd()*H,1+rnd()*5,1)}
const tx=(s,y,z,w=700,al='center',X=W/2)=>{x.font=`${w} ${z}px TH`;x.textAlign=al;x.fillStyle='#1d1716';x.fillText(s,X,y)}
const dash=y=>{x.strokeStyle='#1d1716';x.lineWidth=4;x.setLineDash([16,11]);x.beginPath();x.moveTo(50,y);x.lineTo(W-50,y);x.stroke();x.setLineDash([])}
tx('LA TUA ATTIVITÀ',100,68);tx('clienti persi oggi',160,42,400);tx('ore 20:30 · chiusura',214,36,400);dash(256)
const ROWS=[['TAVOLO DA 6','210,00'],['PREVENTIVO','450,00'],['TAGLIO+COLORE','85,00'],['MESSAGGIO IG','60,00']]
ROWS.forEach(([a,b],i)=>{const y=R0+i*ROW+62;tx(a,y,54,700,'left',46);tx(b,y,54,700,'right',W-46)})
const YT=R0+4*ROW;dash(YT);tx('TOTALE PERSO',YT+80,60);tx('€ 805,00',YT+250,146);dash(YT+440)
tx('esempio · cifre indicative',YT+494,34,400);{let X=130;while(X<670){const w=3+Math.floor(rnd()*4)*3;x.fillStyle='#1d1716';x.fillRect(X,YT+520,w,70);X+=w+4+Math.floor(rnd()*3)*3}}
// thermal print unevenness
x.globalCompositeOperation='lighten';for(let i=0;i<240;i++){x.fillStyle=`rgba(251,248,241,${rnd()*.22})`;x.fillRect(0,rnd()*H,W,1.5)}x.globalCompositeOperation='source-over'
const LEN=YT+625 // full receipt
// red comments, written over the paper once the voice says them
const RED=[['andato da un altro.',108],['mai chiesto.',150],['pensava fossi chiuso.',95],['nessuno ha risposto.',98]]
const [lay,L]=mk()
const red=(s,z,y,q,r=-3)=>{if(q<=0)return;const e=eo(q);L.save();L.translate(W/2,y);L.rotate(r*Math.PI/180);L.scale(1.35-.35*e,1.35-.35*e);L.globalAlpha=cl(q*3);L.font=`italic ${z}px DM`;L.letterSpacing='-2px';L.textAlign='center';L.fillStyle='#d11a20';{const w=L.measureText(s).width;if(w>690)L.scale(690/w,690/w)}L.fillText(s,0,0);L.restore()}
const c=$('cv').getContext('2d')
// feed: how much paper is out, in receipt units. Quick bursts, like a real thermal printer.
const F=[[-1,170],[.05,170],[.5,226],[1.6,226],[2.5,300],[3.3,300],[3.7,332],[6.95,332],[7.3,R0+ROW-10],[9.15,R0+ROW-10],[9.5,R0+2*ROW-10],[10.95,R0+2*ROW-10],[11.3,R0+3*ROW-10],[13.5,R0+3*ROW-10],[13.85,YT-10],[16.7,YT-10],[17.15,YT+112],[18.42,YT+112],[18.62,YT+345],[20.0,YT+345],[20.3,YT+420],[21.3,LEN],[23.3,LEN*2.35],[24.5,LEN*2.42]]
const feed=t=>{let i=F.findIndex(f=>f[0]>t);if(i<0)return F.at(-1)[1];const[a,b]=F[i-1],[d,e]=F[i];let q=(t-a)/(d-a);const n=Math.max(1,Math.round((e-b)/70));q=(Math.floor(q*n)+io(cl((q*n%1)*1.5)))/n;return mix(b,e,q)}
// jagged edge between two copies
const zig=(a,y,up)=>{a.beginPath();a.moveTo(-900,up?-4000:4000);a.lineTo(-900,y);let s=11;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let X=-900;X<=900;X+=13)a.lineTo(X,y+(X*.09)+(r()-.5)*34+Math.sin(X*.013)*16);a.lineTo(900,up?-4000:4000);a.closePath()}
const slot=()=>{const g=c.createLinearGradient(0,-10,0,520);g.addColorStop(0,'#2b2523');g.addColorStop(.06,'#191413');g.addColorStop(1,'#0b0807');c.fillStyle='#050303';c.beginPath();c.roundRect(-470,-26,940,60,26);c.fill();c.fillStyle=g;c.beginPath();c.roundRect(-560,0,1120,1200,46);c.fill();c.fillStyle='#ffffff22';c.fillRect(-520,1,1040,3);c.fillStyle='#e0262a';c.beginPath();c.arc(455,62,11,0,7);c.fill()}
const CAM={A:[1,1.03,0,1470,0,0],B:[1.03,1.12,0,1470,-1,-2],R1:[1.22,1.3,-10,1470,-3,-2],R2:[1.22,1.32,10,1470,2.5,1.5],R3:[1.22,1.3,-6,1470,-2,-3],R4:[1.22,1.3,6,1470,3,2],TOT:[1.02,1.1,0,1470,0,-1],AMT:[1.26,1.36,0,1480,-2,-1],REP:[.74,.66,0,1530,0,0],TEAR:[.92,1.0,0,1560,0,0]}
const BG={A:['#d3191e','#7d0c10'],B:['#d3191e','#7d0c10'],R1:['#3a1210','#120504'],R2:['#d3191e','#7d0c10'],R3:['#3a1210','#120504'],R4:['#d3191e','#7d0c10'],TOT:['#2a0c0b','#080202'],AMT:['#e0262a','#8a0f13'],REP:['#d3191e','#7d0c10'],TEAR:['#3a1210','#120504']}
const SC=Object.keys(CAM)
const draw=t=>{
 let n='A';for(const k of SC)if(t>=T[k])n=k;const nx=SC[SC.indexOf(n)+1],a=T[n],b=nx?T[nx]:T.RIP,u=t-a,q=cl(u/(b-a));const f=Math.floor(t*30)
 const rip=t>=T.RIP,ru=t-T.RIP;$('world').style.display=ru>1?'none':'block'
 for(const e of document.querySelectorAll('.h'))e.style.opacity=0
 $('bg').style.background=rip?'none':`radial-gradient(85% 60% at 50% 45%,${BG[n][0]},${BG[n][1]})`;$('sh').style.opacity=0
 if(n=='A'){vis('a1',1);$('a1').style.opacity=1;rise('a2',t,1.38,{y:50});rise('a3',t,2.05,{y:200})}
 if(n=='B'){if(t<Q[1]){rise('b1',t,V[1],{y:50});rise('b2',t,V[1]+.85,{y:120})}else{rise('b3',t,Q[1],{y:50});rise('b4',t,Q[1]+.72,{y:200})}}
 if(n=='TOT'){$('sh').style.opacity=p(t,V[6]-.1,.2);rise('t1',t,V[6],{y:160})}
 if(n=='REP'){$('sh').style.opacity=1;rise('r1',t,V[8],{y:60});rise('r2',t,Q[8],{y:120})}
 if(n=='TEAR'&&!rip){$('sh').style.opacity=1;rise('s1',t,V[9],{y:60});rise('s2',t,Q[9],{y:120})}
 // red notes
 L.clearRect(0,0,W,H);[Q[2],Q[3],Q[4],Q[5]].forEach((s,i)=>red(RED[i][0],RED[i][1],R0+i*ROW+205,p(t,s,.26),[-4,-3,-4,-3][i]))
 red('in un giorno solo.',112,YT+385,p(t,Q[7],.26),-3)
 c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,1080,1920)
 const[z0,z1,ox,oy,r0,r1]=CAM[n],pop=Math.exp(-u*9)*(n[0]=='R'||n=='AMT'?.06:0),z=mix(z0,z1,q)+pop,r=mix(r0,r1,q)*Math.PI/180
 const am=n=='AMT'?Math.exp(-u*7)*16:0,out=feed(t),mv=Math.abs(out-feed(t-1/30))>.5?1:0
 const place=()=>{c.setTransform(1,0,0,1,0,0);c.translate(540+ox+Math.sin(t*95)*am,oy+Math.cos(t*83)*am+mv*Math.sin(f*2.7)*1.6);c.rotate(r);c.scale(z,z)}
 const vis_=Math.min(out,(oy+260)/z)
 const body=()=>{c.save();c.shadowColor='#0008';c.restore();const k=out;paperView(k,t,z)}
 if(!rip){place();shadow(out,z);body();slot()}
 else if(ru<1){const e=ru*ru*3.2+ru*.35,Y=-620
  for(const up of[1,0]){place();c.translate(up?-160*e:120*e,up?-1700*e:1500*e);c.translate(0,Y);c.rotate((up?-.5:.32)*e);c.translate(0,-Y)
   c.save();zig(c,Y+(up?0:0),up);c.save();c.shadowColor='#0009';c.shadowBlur=40;c.restore();c.clip();
   // red room stays attached to neither half: paint it on the halves so the page itself tears
   c.fillStyle=up?'#240a09':'#1a0605';c.fillRect(-900,-3200,1800,6400);body();if(!up)slot();c.restore()
   zig(c,Y,up);c.save();c.lineWidth=16;c.strokeStyle='#fffaf0';c.lineJoin='round';c.beginPath();let s=11;const rr=()=>(s=(s*16807)%2147483647)/2147483647;for(let X=-900;X<=900;X+=13){const yy=Y+(X*.09)+(rr()-.5)*34+Math.sin(X*.013)*16;X==-900?c.moveTo(X,yy):c.lineTo(X,yy)}c.stroke();c.restore()}
 }
 if(rip){const u=t-T.sassi,q=1;$('lg').style.clipPath=`inset(-5% ${(1-q)*100}% -5% 0)`;$('ln').style.width=912+'px';$('hd').style.opacity=1;['f1','f2'].forEach((id,i)=>rise(id,u,[1.0,1.86][i]));[...$('sv').children].forEach((d,i)=>{const r=eo(p(u,2.3+i*.1,.4));d.style.opacity=r;d.style.transform=`translateX(${(1-r)*-60}px)`});const c=back(p(u,2.8,.35));$('cta').style.transform=`scale(${Math.max(.01,c)*(1+.025*Math.sin(Math.max(0,u-3.2)*7))})`;$('cta').style.opacity=cl(c*3)}
 $('grain').style.transform=`translate(${(f*73)%190}px,${(f*131)%190}px)`
}
const shadow=(out,z)=>{c.save();c.filter='blur(26px)';c.fillStyle='#0009';c.fillRect(-W/2+14,-Math.min(out,2400)+26,W,Math.min(out,2400));c.restore()}
// only the part of the paper that is on screen is drawn
const paperView=(out,t,z)=>paper2(out,t,z,Math.min(out,1750/z))
const paper2=(out,t,S,lim)=>{const st=6/S;for(let h=0;h<lim;h+=st){const top=out-h,v=((top%LEN)+LEN)%LEN,am=Math.min(1,h/500),ph=h*.0042+t*1.5,sw=Math.sin(ph)*am*13,sl=Math.cos(ph)*am,s0=Math.min(st,v)
  if(s0<=0)continue;const y=-h,X=-W/2+sw,o=.7/S
  c.drawImage(tex,0,(v-s0)*K,W*K,s0*K,X,y-s0,W,s0+o)
  if(top<=LEN+1||t>T.REP)c.drawImage(lay,0,(v-s0)*K,W*K,s0*K,X,y-s0,W,s0+o)
  const e=cl(1-top/120),s=.075*sl+.3*Math.exp(-h/36)+.2*e*e;c.fillStyle=s>0?`rgba(52,20,12,${s})`:`rgba(255,255,255,${-s})`;c.fillRect(X,y-s0,W,s0)}}
draw(0);window.seek=draw;window.READY=1
