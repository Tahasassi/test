const $=s=>document.querySelector(s),N=48,img=[];const cv=$('#poltrona'),cx=cv.getContext('2d');let last=-1;
function draw(){const p=Math.min(1,Math.max(0,scrollY/($('#sala').offsetHeight-innerHeight)));let i=Math.round(p*N)%N;
 if(img[i]?.complete&&img[i].naturalWidth&&i!==last){cx.drawImage(img[i],0,0,600,1300);last=i}
 const f=(a,b)=>Math.min(1,Math.max(0,(p-a)/(b-a)));$('.r1').style.opacity=1-f(.08,.2);$('.r2').style.opacity=f(.35,.47)}
window.pronto=Promise.all([...Array(N).keys()].map(i=>new Promise(r=>{const m=new Image;m.onload=m.onerror=()=>{draw();r()};m.src=`img/rot/${String(i).padStart(2,'0')}.jpg`;img[i]=m})));
addEventListener('scroll',draw,{passive:true});
const giorni=[['mar',12,'martedì'],['mer',13,'mercoledì'],['gio',14,'giovedì'],['ven',15,'venerdì'],['sab',16,'sabato']],ore=['9:00','9:45','10:30','11:15','15:00','15:45','16:30','17:15','18:00'],presi=[0,3,7];let g,o;
const c=$('.conferma');function agg(){c.disabled=!(g&&o);c.textContent=g&&o?`Prenota ${g} alle ${o}`:g?'Scegli l’ora':'Scegli giorno e ora'}
function scelta(box,b){box.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));agg()}
giorni.forEach(([a,n,l])=>{const b=document.createElement('button');b.innerHTML=`${a}<b>${n}</b>`;b.setAttribute('aria-pressed',false);b.onclick=()=>{g=l;scelta($('.giorni'),b)};$('.giorni').append(b)});
ore.forEach((t,i)=>{const b=document.createElement('button');b.textContent=t;b.disabled=presi.includes(i);b.setAttribute('aria-pressed',false);b.onclick=()=>{o=t;scelta($('.ore'),b)};$('.ore').append(b)});
c.onclick=()=>{$('.ok p').textContent=`Ci vediamo ${g} alle ${o}.`;$('.ok').classList.add('su')};$('.chiudi').onclick=()=>$('.ok').classList.remove('su');
