import * as THREE from 'three'
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js'
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js'
const $=s=>document.getElementById(s),cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k
const p=(t,a,d)=>cl((t-a)/d),eo=k=>1-Math.pow(1-k,4),io=k=>k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2,back=k=>1+2.2*Math.pow(k-1,3)+1.2*Math.pow(k-1,2)
const T=await(await fetch('timeline.json')).json(); window.TOTAL=T.total
await Promise.all([document.fonts.load('100px DM'),document.fonts.load('italic 100px DM'),document.fonts.load('600 40px "Inter Display"')])
const ids=['vetrina','telefono','cercano','profilo','chiuso','altro','problema','vede','sito','video','sassi']
const cut={};ids.forEach((n,i)=>cut[n]=i?T[n].start-(n=='sito'?.22:.07):0);const endOf=n=>{const i=ids.indexOf(n);return i==ids.length-1?T.total+1:cut[ids[i+1]]}
// ---- words
const WS=[]
document.querySelectorAll('[data-w]').forEach(el=>{const[n,a,b]=el.dataset.w.split(' ');for(let i=+a;i<+b;i++){const s=document.createElement('span');s.className='w';s.textContent=T[n].text[i].replace(/'/g,'’').replace(/[:.]$/,m=>n=='cercano'&&m==':'?'':m);el.append(s,' ');WS.push([s,T[n].words[i]])}})
const hot=(n,i,c)=>{const s=[...document.querySelectorAll(`#${n} .w`)].filter(e=>i.includes(e.textContent.replace(/[.,]/g,'')));s.forEach(e=>e.classList.add(...c.split(' ')))}
hot('vetrina',['otto'],'r i');hot('profilo',['due','anni'],'r i');hot('altro',['altro'],'i');hot('problema',['lavoro'],'i');hot('sito',['entrare'],'r i');hot('video',['fermi'],'i')
// ---- frames
const cache=new Map(),miss=new Set(),dummy=document.createElement('canvas');dummy.width=dummy.height=1
const load=async n=>new Proxy({},{get:(_,i)=>{if(typeof i!='string'||isNaN(i))return;const u=`f/${n}_${String(+i+1).padStart(3,'0')}.${n.endsWith('M')?'png':'jpg'}`;if(cache.has(u))return cache.get(u);miss.add(u);return dummy}})
const [barb,pizz,offi,libr,reel,cafe,uomo,reelM,cafeM,uomoM]=await Promise.all(['barb','pizz','offi','libr','reel','cafe','uomo','reelM','cafeM','uomoM'].map(load))
const brs=[[offi,402],[libr,402],[pizz,636],[barb,402]].map(([f,h])=>{const d=document.createElement('div');d.className='br';d.innerHTML='<div class=bar><b></b><b></b><b></b></div>';const c=document.createElement('canvas');c.width=720;c.height=h;d.append(c);$('brs').append(d);return{d,f,x:c.getContext('2d')}})
// ---- grid of stale posts
for(let i=0;i<9;i++){const d=document.createElement('div');d.className='g';d.style.cssText=`left:${(i%3)*201}px;top:${Math.floor(i/3)*201}px;width:197px;height:197px;background:${i<6?['#b9aea2','#a89c90','#c4bab0','#9d9287','#b3a89c','#aca195'][i]:'#e6dfd6'}`;d.innerHTML=i<6?`<svg width=197 height=197 viewBox="0 0 100 100" stroke=#f3efe9 stroke-width=3 fill=none opacity=.75>${['<circle cx=50 cy=50 r=20 /><path d="M36 64L64 36"/>','<path d="M20 74l22-28 14 16 10-12 16 24z"/>','<rect x=28 y=34 width=44 height=34 rx=5 /><circle cx=50 cy=51 r=9 />','<path d="M28 40h44M28 52h44M28 64h26"/>','<path d="M20 74l22-28 14 16 10-12 16 24z"/>','<circle cx=50 cy=50 r=20 />'][i]}</svg>`:'';$('grid').append(d)}
// ---- map
const M=$('map');let m='';const streets=['M-50 760 L1130 560','M-50 1150 L1130 1010','M-50 1560 L1130 1450','M170 480 L330 1980','M560 480 L650 1980','M900 480 L960 1980','M-50 1330 Q500 1290 640 1010 T1130 760']
m+=`<g stroke="#fffaf0" fill="none" stroke-linecap="round">${streets.map((s,i)=>`<path d="${s}" stroke-width="${[46,60,40,40,56,34,44][i]}"/>`).join('')}</g><path d="M-50 1800 Q400 1660 1130 1760 V1990 H-50Z" fill="#cfc3ae"/>`
const pin=(id,c)=>`<g id=${id}><ellipse cx=0 cy=6 rx=52 ry=14 fill="#3a1a1040"/><path d="M0 0C-20 -50 -92 -96 -92 -172A92 92 0 1 1 92 -172C92 -96 20 -50 0 0Z" fill="${c}"/><circle cx=0 cy=-172 r=38 fill="#f8f3e9"/></g>`
let m2='';for(let i=0;i<16;i++)m2+=`<circle id=d${i} r=17 fill="#130d0c"/>`
M.innerHTML=m;$('pins').innerHTML=m2+pin('p1','#a59a8d')+`<g id=l1><rect x=-92 y=34 width=184 height=68 rx=34 fill="#130d0c"/><text y=80 text-anchor=middle fill="#f8f3e9" font-size=38 font-weight=700 font-family="Inter Display">Tu</text></g>`+pin('p2','#c81e1e')+`<g id=l2><rect x=-160 y=34 width=320 height=68 rx=34 fill="#c81e1e"/><text y=80 text-anchor=middle fill="#fff6ea" font-size=38 font-weight=700 font-family="Inter Display">Un altro</text></g>`
const svN=['Siti web','Montaggio video','Media buying','AI video'];$('sv').innerHTML=svN.map((s,i)=>`<div style="display:flex;align-items:center;gap:22px;height:78px;border-top:2px solid #130d0c22"><svg width=22 height=24 viewBox="0 0 22 24"><path d="M1 1L21 12L1 23Z" fill=#c81e1e /></svg>${s}</div>`).join('')
// ================= THREE
const R=new THREE.WebGLRenderer({canvas:$('gl'),alpha:true,antialias:true,preserveDrawingBuffer:true});R.setSize(1080,1920,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.localClippingEnabled=true
const env=new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(),.04).texture
const mat=(c,r=.5,me=0,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:me,...o})
const box=(w,h,d,m,x=0,y=0,z=0,r=.03)=>{const b=new THREE.Mesh(new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.1,h/2.1,d/2.1)),m);b.position.set(x,y,z);b.castShadow=b.receiveShadow=true;return b}
const tex=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
const cam=new THREE.PerspectiveCamera(26,1080/1920,.1,60)
const mk=(e)=>{const s=new THREE.Scene();s.environment=env;s.environmentIntensity=e;return s}
const sun=(s,c,i,x,y,z)=>{const l=new THREE.DirectionalLight(c,i);l.position.set(x,y,z);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-4,right:4,top:4,bottom:-4});l.shadow.bias=-.0006;l.shadow.radius=6;s.add(l);return l}
// --- shop
const S1=mk(.22),shop=new THREE.Group();S1.add(shop)
const wood=mat('#17100f',.35,.1),cream=mat('#e9dcc4',.7),gold=mat('#c99a4a',.28,1),redM=mat('#b3141a',.42)
shop.add(box(3.7,.16,2.5,mat('#241816',.4,.2),0,-.08,.2))
shop.add(box(3.1,.62,.14,cream,0,.31,.72),box(.42,2.5,1.5,cream,-1.34,1.25,0),box(.42,2.5,1.5,cream,1.34,1.25,0),box(3.1,2.6,.1,mat('#5a2a18',.8),0,1.3,-.7),box(3.1,.5,1.5,cream,0,2.36,0),box(3.3,.14,1.7,wood,0,2.68,0),box(2.3,.05,1.4,mat('#6b4028',.6),0,.6,0))
shop.add(box(3.1,1.3,1.5,cream,0,3.35,0),box(3.36,.16,1.74,wood,0,4.06,0));for(const x of[-.85,.85]){shop.add(box(.66,.86,.08,wood,x,3.34,.76),box(.54,.74,.06,mat('#20262c',.1,.6),x,3.34,.79),box(.76,.07,.2,wood,x,2.89,.82))}
shop.add(box(2.36,.09,.16,wood,0,.65,.78),box(.09,1.6,.16,wood,-1.13,1.4,.78),box(.09,1.6,.16,wood,1.13,1.4,.78))
const goods=['#c81e1e','#e9b44c','#efe3cc','#7d1a16','#d9782d','#efe3cc','#c81e1e','#8a4b2a'];for(let r=0;r<2;r++){shop.add(box(2.1,.05,.36,mat('#8a5632',.6),0,.98+r*.5,-.38));for(let i=0;i<8;i++){const h=.16+((i*7+r*3)%5)*.035,g=new THREE.Mesh(i%3?new THREE.CylinderGeometry(.075,.085,h,24):new THREE.BoxGeometry(.17,h,.17),mat(goods[(i+r*3)%8],.35));g.position.set(-.9+i*.257,1.005+r*.5+h/2,-.36);g.castShadow=true;shop.add(g)}}
for(let i=0;i<5;i++){const g=new THREE.Mesh(new THREE.SphereGeometry(.13,32,20),mat(goods[i],.3));g.position.set(-.8+i*.4,.75,.3);g.castShadow=true;shop.add(g)}
const inn=new THREE.PointLight('#ffb765',0,6,1.4);inn.position.set(0,1.85,.35);shop.add(inn)
const front=new THREE.SpotLight('#ffcf94',0,8,.9,.8,1.2);front.position.set(0,2,.7);front.target.position.set(0,-.2,3);shop.add(front,front.target)
const bulb=new THREE.Mesh(new THREE.SphereGeometry(.07,24,16),new THREE.MeshBasicMaterial({color:'#ffd9a0'}));bulb.position.set(0,1.98,.2);shop.add(bulb)
// shutter
const shut=new THREE.Group(),clip=new THREE.Plane(new THREE.Vector3(0,-1,0),2.16);const slatM=mat('#8d8683',.42,.75,{clippingPlanes:[clip],clipShadows:true});for(let i=0;i<21;i++){const s=new THREE.Mesh(new THREE.CapsuleGeometry(.036,2.16,4,12),slatM);s.rotation.z=Math.PI/2;s.position.y=i*.074;s.castShadow=s.receiveShadow=true;shut.add(s)}const bt=box(2.2,.075,.09,mat('#4a4442',.4,.8,{clippingPlanes:[clip]}),0,-.05,0);shut.add(bt);shut.position.set(0,.72,.84);shop.add(shut)
// awning
for(let i=0;i<9;i++){const w=3.0/9,g=new THREE.Shape();g.moveTo(-w/2,0);g.lineTo(w/2,0);g.lineTo(w/2,-.12);g.absarc(0,-.12,w/2,0,-Math.PI,true);const M1=i%2?cream:redM,x=-1.5+w/2+i*w;const v=new THREE.Mesh(new THREE.ExtrudeGeometry(g,{depth:.03,bevelEnabled:false}),M1);v.position.set(x,2.02,1.5);v.castShadow=true;const top=box(w,.035,.9,M1,x,2.2,1.13,.005);top.rotation.x=.42;top.castShadow=true;shop.add(v,top)}
const signT=tex(1024,180,(c,w,h)=>{c.fillStyle='#17100f';c.fillRect(0,0,w,h);c.fillStyle='#f0dfbd';c.font='118px DM';c.textAlign='center';c.textBaseline='middle';c.fillText('La tua attività',w/2,h/2+4)})
const sg=new THREE.Mesh(new THREE.PlaneGeometry(2.4,.42),new THREE.MeshStandardMaterial({map:signT,roughness:.5}));sg.position.set(0,2.47,.835);shop.add(box(2.56,.52,.1,gold,0,2.47,.77,.02),sg)
for(const x of[-1.36,1.36]){const l=new THREE.Mesh(new THREE.SphereGeometry(.1,24,16),new THREE.MeshStandardMaterial({color:'#ffe2b0',emissive:'#ffb050',emissiveIntensity:1}));l.position.set(x,1.72,.92);l.name='lamp';shop.add(l,box(.05,.2,.16,gold,x,1.84,.82))}
const lamps=shop.children.filter(c=>c.name=='lamp')
const fl=new THREE.Mesh(new THREE.CircleGeometry(9,64),mat('#120506',.28,.35));fl.rotation.x=-Math.PI/2;fl.position.y=-.16;fl.receiveShadow=true;fl.material.transparent=true;fl.material.alphaMap=tex(256,256,(c)=>{const g=c.createRadialGradient(128,128,20,128,128,126);g.addColorStop(0,'#fff');g.addColorStop(1,'#000');c.fillStyle=g;c.fillRect(0,0,256,256)});S1.add(fl)
const key=sun(S1,'#ffd7c0',1.6,-3,5,5),rim=new THREE.DirectionalLight('#ff2a2a',3);rim.position.set(4,3,-3);S1.add(rim)
// --- phone
const S2=mk(.55),ph=new THREE.Group();S2.add(ph);const scrC=document.createElement('canvas');scrC.width=720;scrC.height=1500;const sx=scrC.getContext('2d'),scrT=new THREE.CanvasTexture(scrC);scrT.colorSpace=THREE.SRGBColorSpace;scrT.anisotropy=8
const bodyM=mat('#1a1012',.22,.95);ph.add(box(1.56,3.2,.17,bodyM,0,0,0,.08));{const e=new THREE.Shape(),r=.24,w=.79,h=1.61;e.moveTo(-w+r,-h);e.lineTo(w-r,-h);e.quadraticCurveTo(w,-h,w,-h+r);e.lineTo(w,h-r);e.quadraticCurveTo(w,h,w-r,h);e.lineTo(-w+r,h);e.quadraticCurveTo(-w,h,-w,h-r);e.lineTo(-w,-h+r);e.quadraticCurveTo(-w,-h,-w+r,-h);ph.clear();const g=new THREE.ExtrudeGeometry(e,{depth:.12,bevelEnabled:true,bevelSize:.03,bevelThickness:.03,bevelSegments:6,curveSegments:24});g.center();ph.add(new THREE.Mesh(g,bodyM))}
const scr=new THREE.Mesh(new THREE.PlaneGeometry(1.5,3.125),new THREE.MeshBasicMaterial({map:scrT,transparent:true,toneMapped:false}));scr.position.z=.0935;ph.add(scr)
const l2=new THREE.DirectionalLight('#ff3a32',5);l2.position.set(-4,2,1);const l3=new THREE.DirectionalLight('#ffe0c8',2.5);l3.position.set(3,4,4);S2.add(l2,l3)
const notif=[['Ricerca','pizzeria aperta vicino a me'],['Ricerca','barbiere centro prenota'],['Ricerca','officina orari sabato'],['Ricerca','negozio regali online']]
function screen(k){const c=sx;c.clearRect(0,0,720,1500);c.save();c.beginPath();c.roundRect(0,0,720,1500,100);c.clip();const g=c.createLinearGradient(0,0,500,1500);g.addColorStop(0,'#e3282b');g.addColorStop(.55,'#8d0f13');g.addColorStop(1,'#2a0507');c.fillStyle=g;c.fillRect(0,0,720,1500);c.fillStyle='#0a0405';c.beginPath();c.roundRect(260,34,200,54,27);c.fill();c.fillStyle='#fff6ea';c.textAlign='center';c.font='600 44px "Inter Display"';c.fillText('sabato sera',360,210);c.font='220px DM';c.fillText('23:47',360,410);c.textAlign='left'
notif.forEach((n,i)=>{const q=eo(p(k,.15+i*.36,.4));if(q<=0)return;const y=520+i*206+(1-q)*160;c.globalAlpha=q;c.fillStyle='#fff6eaf2';c.beginPath();c.roundRect(40,y,640,180,42);c.fill();c.strokeStyle='#c81e1e';c.lineWidth=9;c.lineCap='round';c.beginPath();c.arc(104,y+84,24,0,7);c.moveTo(122,y+102);c.lineTo(140,y+120);c.stroke();c.fillStyle='#8b7f76';c.font='600 30px "Inter Display"';c.fillText(n[0]+' · ora',176,y+70);c.fillStyle='#17110f';c.font='700 38px "Inter Display"';c.fillText(n[1],176,y+122,480);c.globalAlpha=1});c.restore();scrT.needsUpdate=true}
// --- sign
const S3=mk(.6),sn=new THREE.Group();S3.add(sn);const cT=tex(1400,700,(c,w,h)=>{c.fillStyle='#f6eedd';c.fillRect(0,0,w,h);c.strokeStyle='#17100f';c.lineWidth=14;c.beginPath();c.roundRect(44,44,w-88,h-88,60);c.stroke();c.fillStyle='#17100f';c.textAlign='center';c.textBaseline='middle';c.font='390px DM';c.fillText('Chiuso',w/2,h/2+16)})
sn.add(box(2.36,1.2,.12,mat('#17100f',.35,.3),0,-1.75,0,.05));const fc=new THREE.Mesh(new THREE.PlaneGeometry(2.24,1.08),new THREE.MeshStandardMaterial({map:cT,roughness:.55}));fc.position.set(0,-1.75,.063);sn.add(fc)
for(const s of[-1,1]){const a=new THREE.Vector3(0,0,0),b=new THREE.Vector3(s*.95,-1.18,0);const r=new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,a.distanceTo(b),10),gold);r.position.copy(a).lerp(b,.5);r.rotation.z=s*Math.atan2(.95,1.18);r.castShadow=true;sn.add(r)}const nail=new THREE.Mesh(new THREE.SphereGeometry(.075,24,16),gold);nail.position.z=.03;sn.add(nail)
const wall=new THREE.Mesh(new THREE.PlaneGeometry(14,14),new THREE.ShadowMaterial({opacity:.42}));wall.position.z=-.35;wall.receiveShadow=true;S3.add(wall);sun(S3,'#fff0dc',2.6,-2.5,4,5)
// ================= SEEK
const TW=$('ty'),Q='la tua attività'
window.seek=t=>{
 let n=ids[0];for(const i of ids)if(t>=cut[i])n=i
 for(const i of ids)$(i).style.display=i==n?'block':'none'
 const u=t-cut[n],D=endOf(n)-cut[n],k=u/D,w=T[n].words.map(x=>x-cut[n])
 for(const[s,a]of WS){const q=eo(p(t,a-.06,.34));s.style.opacity=cl(q*1.6);s.style.transform=`translateY(${(1-q)*70}px) rotate(${(1-q)*3}deg)`;s.style.filter=q<.98?`blur(${(1-q)*14}px)`:'none'}
 const e=n=='vetrina'?1:eo(p(u,0,.42)),sc=n=='vede'?1:(1.14-.14*e)*(1+.025*k);$(n).style.transform=`scale(${sc})`;$(n).style.filter=e<.97?`blur(${(1-e)*16}px)`:'none'
 let S=null;const G=$('gl');cam.fov=26;cam.updateProjectionMatrix()
 const lay=(id,f,grads,op)=>{const c=$(id).getContext('2d');c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.clearRect(0,0,1080,1920);f(c);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none';c.globalCompositeOperation='source-atop';for(const[y0,y1,st]of grads){const g=c.createLinearGradient(0,y0,0,y1);st.forEach(([o,k])=>g.addColorStop(o,k));c.fillStyle=g;c.fillRect(0,0,1080,1920)}}
 if(n=='vetrina'){const i=cl(Math.floor(u*30),0,68),z=1.02+.05*k,af=u-(w[5]+.12),dk='7,6,14';const gr=[[0,1920,[[0,`rgba(${dk},.8)`],[.2,`rgba(${dk},.5)`],[.36,`rgba(${dk},0)`],[.78,`rgba(${dk},0)`],[1,`rgba(${dk},.6)`]]]];if(af>0){const o=af<.05?.7:af<.1?.3:.88;gr.push([690,990,[[0,`rgba(5,6,13,${o*.55})`],[1,`rgba(5,6,13,${o})`]]])}
  lay('cv',c=>{c.setTransform(z,0,0,z,540*(1-z),1150*(1-z));c.save();c.translate(0,285);c.scale(1,-1);c.drawImage(cafe[i],0,0,1080,64,0,0,1080,286);c.restore();c.drawImage(cafe[i],0,285);c.fillStyle='#2a1c3a';c.font='27px DM';c.textAlign='center';c.textBaseline='middle';c.fillText('La tua attività',570,917)},gr)
  lay('cvf',c=>{c.setTransform(z,0,0,z,540*(1-z),1150*(1-z));c.drawImage(cafeM[i],0,285);c.clearRect(0,980,1080,10);c.fillStyle='#2a1c3a';c.font='27px DM';c.textAlign='center';c.textBaseline='middle';c.fillText('La tua attività',570,917)},gr)}
 const man=(a,b,uu,al)=>{const i=cl(Math.floor(uu*30),0,95),z=1.18+.05*uu,tf=c=>{c.setTransform(z,0,0,z,620*(1-z)-40,1150*(1-z)+130);c.filter='brightness(1.35)'},v=al<1?[[0,1920,[[0,`rgba(5,3,4,${1-al})`],[1,`rgba(5,3,4,${1-al})`]]]]:[[0,1920,[[0,'rgba(10,6,5,.93)'],[.24,'rgba(10,6,5,.8)'],[.42,'rgba(10,6,5,.25)'],[.6,'rgba(10,6,5,0)'],[.8,'rgba(10,6,5,0)'],[1,'rgba(10,6,5,.65)']]]]
  lay(a,c=>{c.fillStyle='#050304';c.fillRect(0,0,1080,1920);tf(c);c.drawImage(uomo[i],0,0)},v);if(b)lay(b,c=>{tf(c);c.drawImage(uomoM[i],400,860)},v)}
 if(n=='problema')man('cu','cuf',u,1)
 if(n=='vede')man('ce',null,cut.vede-cut.problema+u,u<.05?.5:.3*(1-p(u,.35,1.1)))
 if(n=='telefono'){S=S2;screen(u);const q=eo(p(u,0,.9));ph.rotation.set(mix(-.5,-.08,q)+Math.sin(u*1.4)*.03,mix(-2.6,-.34,q)+u*.09,mix(.4,.09,q));ph.position.set(.05,mix(-3,-1.0,q)+Math.sin(u*2)*.02,0);cam.position.set(0,0,mix(11,10.5,k));cam.lookAt(0,0,0)}
 if(n=='chiuso'){S=S3;const a=u;sn.rotation.z=.36*Math.exp(-a*1.5)*Math.cos(a*7.2);sn.rotation.x=.05*Math.exp(-a)*Math.sin(a*9);sn.position.set(0,mix(3.6,.86,eo(p(u,0,.3))),0);cam.position.set(mix(-.5,.1,k),-.1,mix(11.6,10.9,k));cam.lookAt(0,.25,0)}
 G.style.display=S?'block':'none';if(S){R.render(S,cam);G.style.filter=$(n).style.filter;G.style.transform=n=='vetrina'||n=='vede'?'none':`scale(${1.14-.14*e})`}
 if(n=='cercano'){const q=eo(p(u,.02,.4));$('sb').style.transform=`translateY(${(1-q)*200}px)`;const c=Math.floor(p(u,.1,.75)*Q.length);TW.textContent=Q.slice(0,c)+(Math.floor(u*4)%2||c<Q.length?'|':'');const r=eo(p(u,w[2]-.2,.45));$('rs').style.transform=`translateY(${(1-r)*420}px) rotate(${(1-r)*4-1.2}deg)`;$('rs').style.opacity=cl(r*2);$('zero').textContent=r<.55?Math.round(97*(1-r)):0;const z=back(p(u,w[3]-.12,.28));$('ns').style.transform=`scale(${z})`;$('ns').style.transformOrigin='0 60%'}
 if(n=='profilo'){const q=eo(p(u,0,.7));$('ph').style.transform=`translateY(${(1-q)*800-u*14}px) rotateX(${mix(38,14,q)}deg) rotateY(${mix(-34,-15,q)+u*3}deg) rotateZ(${mix(10,4,q)}deg)`;$('ph').style.filter=`grayscale(${p(u,w[4]-.1,.5)}) brightness(${1-.3*p(u,w[4]-.1,.6)})`}
 if(n=='altro'){const s=mix(1.12,1,eo(k));M.style.transform=`scale(${s})`;const A=[300,1420],B=[845,1215],a=eo(p(u,0,.35)),b=back(p(u,.42,.35)),f=p(u,.45,.4);const set=(i,x,y,s,o=1)=>{$(i).setAttribute('transform',`translate(${x} ${y}) scale(${Math.max(.001,s)})`);$(i).setAttribute('opacity',o)}
  set('p1',...A,a*(1-.18*f),1-.45*f);set('l1',...A,a*(1-.18*f),1-.3*f);set('p2',...B,b*1.18);set('l2',...B,b*1.1)
  for(let i=0;i<16;i++){const an=i*2.4,r0=130+(i*53%150),x0=A[0]+Math.cos(an)*r0*1.25,y0=A[1]+Math.sin(an)*r0*.75-10,g=io(p(u,.3+(i*.618%1)*.38,.55)),x1=B[0]+Math.cos(an)*(80+i*5),y1=B[1]+26+Math.sin(an)*(40+i*3),h=Math.sin(g*Math.PI)*-120;const d=$('d'+i);d.setAttribute('cx',mix(x0,x1,g));d.setAttribute('cy',mix(y0,y1,g)+h);d.setAttribute('opacity',cl(a*2));d.setAttribute('fill',g>.6?'#c81e1e':'#130d0c')}}
 if(n=='sito'){const P=[[-30,715,640,-1],[430,745,640,1],[-10,1130,600,-1],[150,960,800,1]];brs.forEach((b,i)=>{const a=[.12,.32,.54,.9][i],q=eo(p(u,a,.6)),[x,y,W,s]=P[i];b.d.style.cssText=`left:${x}px;top:${y}px;width:${W}px;opacity:${cl(q*3)};z-index:${i};transform:translate3d(${s*(1-q)*700}px,${(1-q)*500-u*18}px,${(1-q)*500}px) rotateY(${s*(mix(55,i==3?5:13,q)-u*2)}deg) rotateX(${mix(20,4,q)}deg) rotateZ(${s*(i==3?-2:-4)*q}deg)`;b.x.drawImage(b.f[cl(Math.floor(u*30),0,71)],0,0)})}
 if(n=='video'){const fz=w[4]-.02,q=Math.min(u,fz),st=u>fz;const i=cl(Math.floor(q*21)+10,0,65),z=(st?1.06+.04*eo(p(u,fz,.3)):1+.03*u/fz),W0=1080,H=1890,Y=300,tf=c=>{c.setTransform(z,0,0,z,540*(1-z),1000*(1-z))},gr=[[0,1920,[[0,'rgba(20,2,4,.72)'],[.3,'rgba(20,2,4,.2)'],[.5,'rgba(20,2,4,0)'],[.75,'rgba(20,2,4,0)'],[1,'rgba(10,2,3,.7)']]]]
  lay('rv',c=>{tf(c);c.save();c.translate(0,Y);c.scale(1,-1);c.drawImage(reel[i],0,0,768,60,0,0,W0,301);c.restore();c.drawImage(reel[i],0,Y,W0,H)},gr);lay('rvf',c=>{tf(c);c.drawImage(reelM[i],0,Y,W0,H)},gr);for(const e of['rv','rvf'])$(e).style.filter=st?`saturate(1.12) contrast(1.06) brightness(${1+.9*Math.exp(-(u-fz)*16)})`:'none';$('pb').style.width=p(q,0,D)*100+'%';const a=1-p(u,.1,.28);$("play").style.opacity=st?0:a;$('play').style.transform=`scale(${1+(1-a)*.9})`}
 if(n=='sassi'){const q=eo(p(u,.05,.55));$('lg').style.clipPath=`inset(-5% ${(1-q)*100}% -5% 0)`;$('lg').style.transform=`translateX(${(1-q)*-60}px)`;$('ln').style.width=eo(p(u,.1,.7))*912+'px';$('hd').style.opacity=p(u,.2,.4);[...$('sv').children].forEach((d,i)=>{const r=eo(p(u,w[2]+.35+i*.2,.45));d.style.opacity=r;d.style.transform=`translateX(${(1-r)*-90}px)`});const c=back(p(u,w[6]+.2,.4));$('cta').style.transform=`scale(${c*(1+.025*Math.sin(Math.max(0,u-w[6]-.6)*7))})`;$('cta').style.opacity=cl(c*3)}
 const f=Math.floor(t*30);$('grain').style.transform=`translate(${(f*73)%190}px,${(f*131)%190}px)`
}
const draw=window.seek
window.seek=async t=>{miss.clear();draw(t);if(miss.size){if(cache.size>24){for(const b of cache.values())b.close();cache.clear();miss.clear();draw(t)}for(const u of[...miss])cache.set(u,await createImageBitmap(await(await fetch(u)).blob()));miss.clear();draw(t);if(miss.size)throw Error('frame mancanti')}}
await seek(0);window.READY=1
