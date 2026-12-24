import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {MeshSurfaceSampler} from 'three/addons/math/MeshSurfaceSampler.js';
export {THREE};
const W=1080,H=1920;
let seed=7;export const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
Math.random=rnd;
const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.75,...o});
function tex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
export function makeWorld(){
 const r=new THREE.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
 r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=THREE.PCFShadowMap;r.toneMapping=THREE.ACESFilmicToneMapping;
 const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(35,W/H,.1,200);
 const glow=[]; // [material,color,intensity]
 const em=(c,i)=>{const m=new THREE.MeshStandardMaterial({color:0x15120f,emissive:c,emissiveIntensity:0,roughness:.6});glow.push([m,i]);return m};
 function shop(){
  const g=new THREE.Group();
  const add=(geo,mat,x,y,z,rx=0,ry=0,rz=0)=>{const m=new THREE.Mesh(geo,mat);m.position.set(x,y,z);m.rotation.set(rx,ry,rz);m.castShadow=m.receiveShadow=true;g.add(m);return m};
  const B=(w,h,d,rr=.04)=>new RoundedBoxGeometry(w,h,d,2,rr);
  const wall=M(0xcdb9a3),trim=M(0xf1e9de),dark=M(0x1b1716,{roughness:.5}),red=M(0xd2281f),white=M(0xf6f0e8),wood=M(0x7a4a2c);
  // facciata con vano vetrina
  add(B(4.6,2.2,2.4),wall,0,4.05,-1.2);add(B(.35,3,2.4),wall,-2.12,1.5,-1.2);add(B(.35,3,2.4),wall,2.12,1.5,-1.2);
  add(B(4.4,3,.1),M(0x9a6b45),0,1.5,-2.35);add(B(4.8,.22,2.6),trim,0,5.2,-1.2);add(B(4.7,.14,2.5),trim,0,3.0,-1.15);
  add(B(2.75,.6,.18),dark,-.62,.3,-.08);add(B(.1,2.4,.14),dark,.78,1.75,-.05);add(B(.1,2.4,.14),dark,-1.95,1.75,-.05);
  add(B(4,.05,2.3),wood,0,.03,-1.2);
  // porta
  add(B(.1,2.8,.12),dark,.9,1.4,-.05);add(B(.1,2.8,.12),dark,1.92,1.4,-.05);add(B(1,.5,.1),dark,1.41,.27,-.05);add(B(.06,.5,.12),M(0xd9a441,{metalness:.7,roughness:.3}),1.05,1.35,.06);
  // interno
  add(B(3.9,2.7,.04),em(0xff7a26,.34),0,1.6,-2.27);
  for(let s=0;s<3;s++){add(B(2.5,.07,.4),wood,-.6,.95+s*.62,-1.95);for(let i=0;i<8;i++){const c=[0xe8a25a,0xc9742e,0xf3d3a0,0xd2281f][Math.floor(rnd()*4)];add(B(.2,.18+rnd()*.24,.22,.06),M(c),-1.68+i*.31,1.12+s*.62,-1.9)}}
  add(B(2.3,.9,.55),M(0xa8653a),-.6,.48,-1.05);
  for(let i=0;i<3;i++){add(new THREE.CylinderGeometry(.015,.015,.7,6),dark,-1.5+i*.9,2.6,-.75);add(new THREE.SphereGeometry(.13,16,12),em(0xffc070,1.8),-1.5+i*.9,2.2,-.75)}
  // tenda
  for(let i=0;i<11;i++){const m=i%2?white:red;add(B(.41,.06,1.05,.02),m,-2.05+i*.41,2.86,.42,.5);add(new THREE.CylinderGeometry(.205,.205,.05,16,1,false,-Math.PI/2,Math.PI),m,-2.05+i*.41,2.6,.89,Math.PI/2,0,0)}
  // insegna
  add(B(3.7,.72,.16),dark,0,3.62,.08);
  const sm=new THREE.MeshStandardMaterial({color:0x000000,emissive:0xffffff,emissiveIntensity:.05,emissiveMap:tex(1024,190,x=>{x.fillStyle='#000';x.fillRect(0,0,1024,190);x.fillStyle='#fff';x.font="900 104px Arc";x.textAlign='center';x.textBaseline='middle';x.fillText('LA TUA ATTIVITÀ',512,102)})});
  const sp=new THREE.Mesh(new THREE.PlaneGeometry(3.55,.66),sm);sp.position.set(0,3.62,.17);g.add(sp);g.userData.sign=sm;
  // finestre su
  for(const x of[-1.35,0,1.35]){add(B(.8,.98,.12),trim,x,4.6,.02);add(B(.64,.82,.12),em(x?0xff9a40:0xff6a20,x?.5:.28),x,4.6,.05);add(B(.04,.82,.14),trim,x,4.6,.06)}
  // vasi e lampade
  for(const x of[-2.0,2.05]){add(new THREE.CylinderGeometry(.2,.15,.38,18),red,x,.19,.5);for(let i=0;i<9;i++)add(new THREE.IcosahedronGeometry(.16+rnd()*.08,1),M(0x3e6b3c),x+(rnd()-.5)*.3,.52+rnd()*.45,.5+(rnd()-.5)*.3)}
  return g}
 function person(c,h){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.CapsuleGeometry(.19,.72*h,6,16),M(c));b.position.y=.62*h+.05;const k=new THREE.Mesh(new THREE.SphereGeometry(.17,20,16),M(0xe9b48c));k.position.y=1.32*h+.03;[b,k].forEach(m=>{m.castShadow=true;g.add(m)});return g}
 const A=shop();const cols=[0x2d3e63,0xd2281f,0xe7dccb,0x3f6b57,0xd79b3a,0x59405f];
 const ppl=cols.map((c,i)=>person(c,[1,.95,1.05,.9,1,.97][i]));
 const world=new THREE.Group();world.add(A,...ppl);scene.add(world);
 const mir=A.clone();mir.scale.y=-1;mir.traverse(o=>{o.castShadow=false});scene.add(mir);
 const mp=ppl.map(p=>{const q=p.clone();q.scale.y=-1;scene.add(q);return q});
 const ground=new THREE.Mesh(new THREE.PlaneGeometry(80,80),new THREE.MeshStandardMaterial({color:0x14161d,roughness:.5,transparent:true,opacity:.82}));ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;scene.add(ground);
 // isola per la miniatura
 const isl=new THREE.Group();const top=new THREE.Mesh(new THREE.CylinderGeometry(3.5,3.5,.22,72),M(0xe9dfd2));top.position.set(0,-.12,-.5);top.receiveShadow=true;const low=new THREE.Mesh(new THREE.CylinderGeometry(3.42,2.5,.8,72),M(0x7d1410));low.position.set(0,-.62,-.5);isl.add(top,low);scene.add(isl);
 // bokeh
 const bt=tex(64,64,x=>{x.fillStyle='#fff';x.beginPath();x.arc(32,32,29,0,7);x.fill()});
 const bok=new THREE.Group();for(let i=0;i<46;i++){const s=new THREE.Sprite(new THREE.SpriteMaterial({map:bt,color:[0xff5a3c,0xffb060,0x5d7bb8,0xffffff][i%4],transparent:true,opacity:.1+rnd()*.16,depthWrite:false}));const k=.5+rnd()*1.5;s.scale.set(k,k,1);s.position.set((rnd()-.5)*26,1+rnd()*13,-14-rnd()*8);bok.add(s)}scene.add(bok);
 const hemi=new THREE.HemisphereLight(0x7f9ad8,0x20140f,.5);scene.add(hemi);
 const key=new THREE.DirectionalLight(0xffffff,1);key.position.set(-5,9,8);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-6,right:6,top:8,bottom:-3});key.shadow.bias=-.0006;key.shadow.normalBias=.03;scene.add(key);
 const inn=new THREE.PointLight(0xff8a3c,0,9,1.6);inn.position.set(-.3,2,-.9);scene.add(inn);
 const spill=new THREE.PointLight(0xff9c50,0,9,1.7);spill.position.set(0,2.1,1.9);scene.add(spill);
 const redL=new THREE.PointLight(0xff2a1c,0,14,1.4);scene.add(redL);
 // particelle
 const nx=116,ny=206,N=nx*ny;const pg=new THREE.BufferGeometry();const p0=new Float32Array(N*3),p1=new Float32Array(N*3),c0=new Float32Array(N*3),c1=new Float32Array(N*3),rd=new Float32Array(N*3);
 const ms=[];A.updateMatrixWorld(true);A.traverse(o=>{if(o.isMesh){const b=new THREE.Box3().setFromObject(o).getSize(new THREE.Vector3());ms.push([o,b.x*b.y+b.y*b.z+b.x*b.z])}});const tot=ms.reduce((a,b)=>a+b[1],0);
 let k=0;const v=new THREE.Vector3();ms.forEach(([o,a],mi)=>{const n=mi==ms.length-1?N-k:Math.min(N-k,Math.round(N*a/tot));const s=new MeshSurfaceSampler(o).build();const col=o.material.emissiveIntensity!==undefined&&o.material.emissive.getHex()?o.material.emissive:o.material.color;for(let i=0;i<n;i++,k++){s.sample(v);v.applyMatrix4(o.matrixWorld);p1.set([v.x,v.y,v.z],k*3);c1.set([col.r,col.g,col.b],k*3)}});
 for(let i=0;i<N;i++)rd.set([rnd()*2-1,rnd()*2-1,rnd()*2-1],i*3);
 // mescola destinazioni
 for(let i=N-1;i>0;i--){const j=Math.floor(rnd()*i);for(let q=0;q<3;q++){let t=p1[i*3+q];p1[i*3+q]=p1[j*3+q];p1[j*3+q]=t;t=c1[i*3+q];c1[i*3+q]=c1[j*3+q];c1[j*3+q]=t}}
 const AT=(n,a)=>pg.setAttribute(n,new THREE.BufferAttribute(a,3));AT('position',p0);AT('p1',p1);AT('c0',c0);AT('c1',c1);AT('rd',rd);
 const pm=new THREE.ShaderMaterial({transparent:true,depthWrite:true,uniforms:{m:{value:0},a:{value:1},sz:{value:1}},vertexShader:`attribute vec3 p1,c0,c1,rd;uniform float m,sz;varying vec3 vc;void main(){float d=clamp(m*1.7-(rd.x*.5+.5)*.7,0.,1.);float e=d*d*(3.-2.*d);vec3 p=mix(position,p1,e);float b=sin(3.14159*d);p+=rd*b*vec3(4.2,4.8,3.6);float an=b*2.6;p.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*p.xz;vc=mix(c0,c1,e)*(1.+b*.5);vec4 q=modelViewMatrix*vec4(p,1.);gl_Position=projectionMatrix*q;gl_PointSize=sz*mix(1.,.62,e)*(1.+b*.7*rd.y)*150./-q.z;}`,fragmentShader:`uniform float a;varying vec3 vc;void main(){vec2 u=gl_PointCoord-.5;if(dot(u,u)>.25)discard;gl_FragColor=vec4(pow(vc,vec3(.4545)),a);}`});
 const pts=new THREE.Points(pg,pm);pts.frustumCulled=false;pts.visible=false;scene.add(pts);
 function setFace(img,dist,camP,look){ // griglia che riempie esattamente l'inquadratura
  const c=document.createElement('canvas');c.width=nx;c.height=ny;const x=c.getContext('2d');x.drawImage(img,0,0,nx,ny);const d=x.getImageData(0,0,nx,ny).data;
  cam.position.copy(camP);cam.lookAt(look);cam.updateMatrixWorld();const hh=dist*Math.tan(cam.fov*Math.PI/360),hw=hh*cam.aspect;const col=new THREE.Color();
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const n=j*nx+i;v.set(((i+.5)/nx*2-1)*hw,(1-(j+.5)/ny*2)*hh,-dist).applyMatrix4(cam.matrixWorld);p0.set([v.x,v.y,v.z],n*3);col.setRGB(d[n*4]/255,d[n*4+1]/255,d[n*4+2]/255,THREE.SRGBColorSpace);c0.set([col.r,col.g,col.b],n*3)}
  pg.attributes.position.needsUpdate=pg.attributes.c0.needsUpdate=true}
 function render(s){ // s:{mode,power,cam:[x,y,z],look,people:[[x,z]],p,pa,spin,shopA}
  const mini=s.mode=='mini',P=s.power;
  scene.background=mini?null:new THREE.Color(0x07080d);scene.fog=mini?null:new THREE.Fog(0x07080d,14,34);
  isl.visible=mini&&s.solid;ground.visible=mir.visible=bok.visible=!mini;
  A.visible=!mini||s.solid;ppl.forEach((p,i)=>{const q=s.people&&s.people[i];p.visible=!!q&&A.visible;mp[i].visible=!!q&&!mini;if(q){p.position.set(q[0],Math.abs(Math.sin(q[2]||0))*.07,q[1]);mp[i].position.set(q[0],-p.position.y,q[1])}});
  glow.forEach(([m,i])=>m.emissiveIntensity=i*P);A.userData.sign.emissiveIntensity=.06+1.5*(s.sign??P);
  inn.intensity=11*P;spill.intensity=9*P;
  hemi.intensity=mini?2.3:1.15;hemi.color.set(mini?0xfff2e6:0x7f9ad8);hemi.groundColor.set(mini?0xff9a80:0x20140f);key.color.set(mini?0xfff0e0:0x9db4ff);key.intensity=mini?2.4:1.5;
  redL.intensity=s.red||0;if(s.redP)redL.position.set(...s.redP);
  r.toneMappingExposure=mini?1:1.15;
  pts.visible=s.p!=null;pm.uniforms.m.value=s.p||0;pm.uniforms.a.value=s.pa??1;pm.uniforms.sz.value=s.sz||1;
  cam.position.set(...s.cam);cam.up.set(Math.sin(s.roll||0),Math.cos(s.roll||0),0);cam.lookAt(...s.look);r.render(scene,cam)}
 return{r,cam,render,setFace}}
