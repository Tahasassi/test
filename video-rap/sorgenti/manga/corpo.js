// Figura in 3D (metri) ripresa dall'alto; restituisce disegno e ombra proiettata a terra
(()=>{const{R,cr,ink,sh}=PEN,V=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),mul=(a,k)=>a.map(v=>v*k),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],crs=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nrm=a=>mul(a,1/Math.hypot(...a)),lerp=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),P=Math.PI;
window.camera=(pos,aim,f,cx,cy)=>{const z=nrm(sub(aim,pos)),x=nrm(crs(z,[0,1,0])),y=crs(x,z);return p=>{const d=sub(p,pos),k=f/dot(d,z);return[cx+dot(d,x)*k,cy-dot(d,y)*k,k]}};
const hull=p=>{p=p.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]);const c=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),h=q=>{const s=[];for(const z of q){while(s.length>1&&c(s[s.length-2],s[s.length-1],z)<=0)s.pop();s.push(z)}s.pop();return s};return[...h(p),...h(p.reverse())]};
const D=p=>`M${p.map(z=>z[0].toFixed(1)+' '+z[1].toFixed(1)).join('L')}Z`;
const G=(x,m,s)=>Math.exp(-(((x-m)/s)**2));
window.figura=(cam,f,C,o={})=>{const r=R(5),K=C.k,W=C.w,L=o.luce||[-.55,-1,.9];
// scheletro: f=fase del passo, z verso di noi
const gam=(x,q)=>{q=((q%(2*P))+2*P)%(2*P);const th=.46*Math.cos(q)+.05,kn=.1+1.0*G(q,1.42*P,.85)+.2*G(q,.35*P,.5),h=[x*.1,.93,0],k=V(h,[x*.012,-Math.cos(th)*.45,Math.sin(th)*.45]),a=V(k,[0,-Math.cos(th-kn)*.42,Math.sin(th-kn)*.42]);const ft=q<.25*P?.22:q<.75*P?0:q<1.5*P?-.7*Math.sin((q-.75*P)/(.75*P)*P*.75):.1;return{h,k,a,ft}};
const g1=gam(-1,f),g2=gam(1,f+P),low=Math.min(g1.a[1]-(g1.ft<0?-g1.ft*.1:0),g2.a[1]-(g2.ft<0?-g2.ft*.1:0))-.09;const up=p=>[p[0],p[1]-low,p[2]];
const br=(x,q)=>{const a=.5*Math.cos(q),s=[x*.235,1.4,0],e=V(s,[x*.055,-Math.cos(a)*.28,Math.sin(a)*.28]),b=a+.45,h=V(e,[-x*.02,-Math.cos(b)*.25,Math.sin(b)*.25]);return{s,e,h,m:V(h,[-x*.005,-Math.cos(b)*.07,Math.sin(b)*.07])}};
const b1=br(-1,f+P),b2=br(1,f);
// punti di una sfera/disco schiacciati dalla proiezione
const pal=(p,q)=>{const o=[];for(let i=0;i<12;i++)for(const j of[-.7,0,.7]){const a=i/12*2*P,c=Math.sqrt(1-j*j);o.push([p[0]+q*Math.cos(a)*c,p[1]+q*j,p[2]+q*Math.sin(a)*c])}return o};
const an=(y,rx,rz,z=0)=>{const o=[];for(let i=0;i<24;i++){const a=i/24*2*P;o.push([Math.cos(a)*rx,y,z+Math.sin(a)*rz])}return o};
const pr=pp=>hull(pp.map(p=>cam(up(p)))),om=pp=>hull(pp.map(p=>{const u=up(p),t=Math.max(0,u[1])/-L[1];return cam([u[0]+L[0]*t,0,u[2]+L[2]*t])}));
const parti=[];const add=(z,fo,op)=>parti.push({z,fo,...op});
const scarpa=g=>{const c=Math.cos(g.ft),s=Math.sin(g.ft),q=(z,y,x=0)=>V(g.a,[x+(g.h[0]<0?-.012:.012),y*c+z*s-.0,z*c-y*s]);const su=[...pal(q(-.05,-.045),.05),...pal(q(.07,-.045),.052),...pal(q(.17,-.055),.05),...pal(q(0,.02),.055)],so=[];for(const[z,w]of[[-.1,.035],[-.04,.05],[.08,.056],[.17,.052],[.225,.028]])for(const x of[-w,w])for(const y of[-.09,-.068])so.push(q(z,y,x));
add(g.a[2]-.02,[so],{c:W,q:g,t:'suola'});add(g.a[2]-.01,[su],{c:K,q:g,t:'scarpa',lac:[q(.07,.012,-.03),q(.07,.012,.03),q(.11,.0,-.032),q(.11,.0,.032)]})};
const gamba=g=>{scarpa(g);add(g.a[2],[[...pal(g.h,.105),...pal(g.k,.088)],[...pal(g.k,.088),...pal(V(g.a,[0,.045,0]),.088)]],{c:W,t:'jeans',g})};
gamba(g1);gamba(g2);
const tor=[...an(.86,.215,.15),...an(1.0,.21,.15),...an(1.2,.205,.15),...an(1.4,.25,.135),...an(1.47,.18,.1)];
add(1.5,[tor],{c:K,t:'busto'});
for(const[b,x]of[[b1,-1],[b2,1]]){const z=b.h[2]>.08?2:1.2;add(z-.01,[[...pal(b.h,.034),...pal(b.m,.036)]],{c:W,t:'mano',b});add(z,[[...pal(b.s,.076),...pal(b.e,.068)],[...pal(b.e,.07),...pal(b.h,.056)]],{c:K,t:'manica',b,x})}
parti.sort((a,b)=>a.z-b.z);
// ombra: ogni volume proiettato a terra secondo la luce
let omb='';for(const p of parti)for(const h of p.fo)omb+=D(om(h));
const tc=[0,1.72,.03],te=[...pal(tc,.125),...pal(V(tc,[0,.09,-.02]),.14),...pal(V(tc,[0,-.13,.05]),.085)];omb+=D(om(te));
if(o.corna)for(const x of[-1,1]){const u=[[0,1.74,0],[x*.12,1.78,0],[x*.25,1.92,0],[x*.27,2.1,0],[x*.19,2.32,0],[x*.17,2.1,0],[x*.08,1.98,0]].map(p=>{const w=up(p),t=w[1]/-L[1];return cam([w[0]+L[0]*t,0,w[2]+L[2]*t])});let ar=0;u.forEach((p,i)=>{const q=u[(i+1)%u.length];ar+=p[0]*q[1]-q[0]*p[1]});omb+=D(ar>0?u:u.reverse())}
let s='';const j=(a,b,t,l,w,cc,b0=.5)=>{const p=cam(up(a)),q=cam(up(b)),m=[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t],dx=q[0]-p[0],dy=q[1]-p[1],n=Math.hypot(dx,dy)||1,k=p[2]*l;return ink([[m[0]-dy/n*k*(-b0),m[1]+dx/n*k*(-b0)],[m[0]+dx/n*k*.22,m[1]+dy/n*k*.22],[m[0]-dy/n*k*(1-b0),m[1]+dx/n*k*(1-b0)]],w,cc)};
let id=0;const tr=(P0,a,b,n,cc,w,ang)=>{ // tratteggio dentro la forma
const k='c'+(o.id||'')+(id++),p=cam(up(a)),q=cam(up(b));let e='';for(let i=0;i<n;i++){const t=i/(n-1),m=[p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t],l=(34+r()*30)*p[2]/520,c=Math.cos(ang),z=Math.sin(ang);e+=ink([[m[0]-c*l,m[1]-z*l],[m[0]+r()*3,m[1]],[m[0]+c*l,m[1]+z*l]],w,cc,.1,.05)}return`<clipPath id=${k}><path d="${P0}"/></clipPath><g clip-path=url(#${k})>${e}</g>`};
for(const p of parti){const d=p.fo.map(h=>D(pr(h))).join(''),rim=p.c==K?W:K;s+=`<path d="${d}" fill="${rim}" stroke="${rim}" stroke-width=${p.c==K?9:13} stroke-linejoin=round /><path d="${d}" fill="${p.c}"/>`;
if(p.t=='jeans'){const{h,k,a}=p.g,o1=x=>[x,0,0];s+=tr(d,V(h,o1(-.075)),V(k,o1(-.07)),26,K,4.4,.5)+tr(d,V(k,o1(-.065)),V(a,o1(-.065)),24,K,4.2,.5)+tr(d,V(h,[.06,-.02,0]),V(h,[.05,-.2,0]),13,K,3.6,-.6);
for(const[t,l,z]of[[.72,.1,.6],[.86,.12,.35],[1,.13,.6]])s+=j(h,k,t,l,5,K,z);for(const[t,l,z]of[[.1,.12,.4],[.66,.11,.55],[.78,.13,.4],[.9,.12,.6]])s+=j(k,a,t,l,5,K,z)}
if(p.t=='scarpa'){const l=p.lac.map(q=>cam(up(q)));s+=ink([l[0],lerp(l[0],l[1],.5),l[1]],5,W)+ink([l[2],lerp(l[2],l[3],.5),l[3]],5,W)}
if(p.t=='manica'){const{s:a,e,h}=p.b,x=p.x;s+=tr(d,V(a,[-.05,.02,.03]),V(e,[-.04,0,.02]),15,W,3.2,-.5);for(const[t,l,z]of[[.7,.09,.6],[.86,.1,.4],[1,.1,.5]])s+=j(a,e,t,l,4.2,W,z);for(const[t,l,z]of[[.3,.08,.5],[.8,.07,.5],[.92,.08,.45]])s+=j(e,h,t,l,3.8,W,z)}
if(p.t=='mano'){const m=cam(up(p.b.m));s+=ink([[m[0]-7,m[1]-6],[m[0]-6,m[1]+8]],3,K)+ink([[m[0]+4,m[1]-6],[m[0]+4,m[1]+9]],3,K)}
if(p.t=='busto'){const q=(x,y,z)=>cam(up([x,y,z])).slice(0,2);s+=ink([q(0,1.42,.13),q(.006,1.15,.152),q(0,.86,.15)],6,W,.7,.7)+ink([q(-.19,.9,.07),q(-.08,.885,.14),q(.08,.885,.14),q(.19,.9,.07)],4.5,W,.4,.4)+tr(d,[-.16,1.4,.09],[-.17,.92,.09],34,W,3.4,-.45)+tr(d,[.17,1.36,.09],[.18,1.1,.09],14,W,2.8,.5);
for(const z of[[[-.14,1.3,.1],[-.06,1.25,.14],[-.02,1.2,.15]],[[.15,1.22,.1],[.09,1.16,.13],[.03,1.13,.15]],[[-.15,1.06,.1],[-.08,1.02,.14],[-.02,1.03,.15]],[[.16,1.02,.09],[.1,.97,.13],[.03,.98,.15]]])s+=ink(z.map(v=>q(...v)),4.4,W);
// colletto
s+=sh([q(-.1,1.5,.03),q(-.13,1.44,.1),q(-.06,1.36,.15),q(-.004,1.42,.14),q(-.03,1.5,.08)],W)+sh([q(.1,1.5,.03),q(.13,1.44,.1),q(.06,1.36,.15),q(.004,1.42,.14),q(.03,1.5,.08)],W)+sh([q(-.092,1.5,.03),q(-.118,1.44,.1),q(-.06,1.375,.148),q(-.012,1.42,.14),q(-.03,1.5,.08)],K)+sh([q(.092,1.5,.03),q(.118,1.44,.1),q(.06,1.375,.148),q(.012,1.42,.14),q(.03,1.5,.08)],K)}}
const n=cam(up([0,1.52,.06])),hs=n[2]*(o.testa||.00068),tl=2.2*Math.sin(f);
return{omb,fig:s+`<g transform="translate(${n[0]} ${n[1]+30*hs*3}) rotate(${tl}) scale(${hs}) translate(-500 -960)"><path d="${D(cr([...testaS,testaS[0]]))}" fill="none" stroke="${W}" stroke-width=26 stroke-linejoin=round />${testaM(C,{seed:7,foto:o.foto,base:o.base})}</g>`}}})();
