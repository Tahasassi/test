const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [,,mode,...a]=process.argv;const mt={'.js':'text/javascript','.html':'text/html','.json':'application/json','.jpg':'image/jpeg','.woff2':'font/woff2'};
const sv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});r.end(d)})}).listen(0,'127.0.0.1',async()=>{
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('console',m=>['error','warning'].includes(m.type())&&!/ReadPixels|GPU stall/.test(m.text())&&console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://127.0.0.1:${sv.address().port}/index.html`);await p.waitForFunction('window.ready',null,{timeout:60000});
const go=async(t,f)=>{await p.evaluate(t=>{seek(t);return new Promise(r=>requestAnimationFrame(()=>r()))},t);await p.screenshot({path:f,type:'jpeg',quality:95})};
const T0=Date.now();if(mode=='s'){for(const t of a)await go(+t,`fr/s_${(+t).toFixed(2).padStart(5,'0')}.jpg`)}else{const[s,n,N]=a.map(Number);for(let i=s;i<N;i+=n)if((i>=62&&i<93)||(i>=240&&i<301)||(i>=360&&i<492)||N==9999)await go(i/30,`out/${String(i).padStart(4,'0')}.jpg`)}
console.log('ms',Date.now()-T0);await b.close();sv.close()})
