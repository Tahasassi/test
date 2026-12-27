const $=s=>document.querySelector(s);let g,o;
const giorni=[['mar',12,'martedì'],['mer',13,'mercoledì'],['gio',14,'giovedì'],['ven',15,'venerdì'],['sab',16,'sabato']],ore=['9:00','9:45','10:30','11:15','15:00','15:45','16:30','17:15','18:00'],presi=[0,3,7];
const c=$('.conferma');function agg(){c.disabled=!(g&&o);c.textContent=g&&o?`Prenota ${g} alle ${o}`:g?'Scegli l’ora':'Scegli giorno e ora'}
function scelta(box,b){box.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));agg()}
giorni.forEach(([a,n,l])=>{const b=document.createElement('button');b.innerHTML=`${a}<b>${n}</b>`;b.setAttribute('aria-pressed',false);b.onclick=()=>{g=l;scelta($('.giorni'),b)};$('.giorni').append(b)});
ore.forEach((t,i)=>{const b=document.createElement('button');b.textContent=t;b.disabled=presi.includes(i);b.setAttribute('aria-pressed',false);b.onclick=()=>{o=t;scelta($('.ore'),b)};$('.ore').append(b)});
c.onclick=()=>{$('.ok p').textContent=`Ci vediamo ${g} alle ${o}.`;$('.ok').classList.add('su')};$('.chiudi').onclick=()=>$('.ok').classList.remove('su');
