// KTM Selat and KBK on one map. Three depths: both lands, one land, one station. Then the station opens in 3D, all on this page.
// With a mouse, holding the pointer at the left or right edge pushes the camera across the sea, like the map in a strategy game.
// The camera is never cut into separate moves. s says where it is between the two lands (0 KTM Selat, .5 both, 1 KBK) and springs towards
// where it should be, so a push, a drag and the flight itself are one motion. Panels leave when it sets off and return once it has landed.
{const $=i=>document.getElementById(i),st=$('st'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches,K=window.KTM,C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=x=>(x=C(x),x*x*(3-2*x)),mix=(a,b,k)=>a+(b-a)*k,slug=n=>n.toLowerCase().replace(/ /g,'-');
let w;try{w=MalaysiaMap()}catch(e){document.documentElement.classList.add('flat')}
if(w){st.prepend(w.cv);
K.I.forEach(d=>w.add(d,'#b8bfc2',2,0,2));w.add(K.B,K.c[6],3,.13,3);K.D.forEach((d,i)=>w.add(d,K.c[i],i>5?3:4.6,0,4));w.add(K.H,'#ff9ec4',2.6,0,5);for(const l of BORNEO.lines)w.line(l.p.map(q=>w.at(q[0],q[1],.03)),l.c,l.real?4:4.6,l.real?0:.5,4);
// the government's own rail map, hidden until asked for
let plan=false;const GOV=RFN5.map(l=>w.line(l.p.map(q=>w.at(q[0],q[1],.03)),l.c,3.6,0,6));const gov=()=>{const on=plan&&side==='ktm';GOV.forEach(l=>l.visible=on);const b=$('gp');b.hidden=side!=='ktm';b.setAttribute('aria-pressed',on);b.textContent=on?"Hide the government's plan":"Compare with the government's plan";$('gk').hidden=!on};
// stations. The towns without a model still get a dot and a line about them
const EAST=['Taiping','Seri Iskandar','Kampung Gajah','Teluk Intan','KLIA','Ayer Keroh hub','Temerlok'],TOWN=BORNEO.about;
const S=[];K.S.forEach(s=>{const[la,lo]=w.ll(s.x*13,s.y*15),lrt=/LRT/.test(s.line||''),bus=/bus/.test(s.line||'');S.push({s:'ktm',n:s.n==='Ayer Keroh hub'?'Ayer Keroh':s.n,id:slug(s.n),la,lo,k:!!s.e,l:!EAST.includes(s.n),t:lrt?'A stop on LRT Laluan Ipoh, which meets this line by bus.':bus?'Served by express bus from Teluk Intan.':s.b,m:!lrt&&!bus,o:lrt||bus,href:lrt?'ipoh/index.html':''})});
BORNEO.stops.forEach(([n,la,lo])=>S.push({s:'kbk',n,id:slug(n),la,lo,k:['Kuching','Bintulu','Miri','Tanjung Aru'].includes(n),l:['Kuching','Sibu','Bintulu','Miri','Tanjung Aru','Beaufort'].includes(n),t:TOWN[n],m:n==='Bintulu'||n==='Tanjung Aru'}));
S.forEach(s=>{s.p=w.at(s.la,s.lo,.03);if(s.m&&!Slice.DEF[s.id])Slice.DEF[s.id]={n:s.n,t:[],r:1};const e=s.el=document.createElement('div');e.className='d'+(s.k||s.m&&s.s==='kbk'?' k':'')+(s.l?' l':'');e.innerHTML='<i></i><span></span>';e.lastChild.textContent=s.n;st.append(e)});
const INFO={ktm:['KTM Selat','26 stations from the Penang ferry to Iskandar Puteri. Pick one to fly down to it.','ktmkbk.html#stations','All 26 stations, phases and trips'],kbk:['KBK','Keretapi Bayu Kenyalang. From Kuching to Tanjung Aru, with two stations in 3D so far.','ktmkbk.html#stops','All 11 stops, and what\'s real']};
// a dot of light runs along each line
const ways=[K.S.filter(s=>!s.line).map(s=>w.at(...w.ll(s.x*13,s.y*15),.03)),[...BORNEO.lines[0].p,...BORNEO.lines[1].p.slice(0,11).reverse().slice(1)].map(q=>w.at(q[0],q[1],.03))].map(P=>{const D=[0];P.forEach((p,i)=>i&&D.push(D[i-1]+p.distanceTo(P[i-1])));const e=document.createElement('i');e.className='tr';if(!calm)st.append(e);return{P,D,e}});
const lp=Math.log,clampS=x=>C(x,-.06,1.06);
// a critically damped spring: no overshoot, and it keeps its speed when the goal changes
const sp=(x,w)=>({x,v:0,g:x,t:x,w}),tick=(q,dt)=>{q.g+=(q.t-q.g)*(1-Math.exp(-dt*q.w*3));const d=q.x-q.g,m=(q.v+q.w*d)*dt,e=Math.exp(-q.w*dt);q.x=q.g+(d+m)*e;q.v=(q.v-q.w*m)*e;if(Math.abs(q.x-q.t)<2e-4&&Math.abs(q.v)<2e-3){q.x=q.g=q.t;q.v=0}},snap=q=>{q.x=q.g=q.t;q.v=0},rest=q=>q.x===q.t&&!q.v;
let side='both',sel=null,W=1,H=1,charge=0,armed=true,my=.5,mxp=-1,inside=false,outT=0,last=0,raf=0,ptrs=new Map(),drag=null,wheelT=0,wheelA=0,stepT=0,strip='',moving=true,open=false,busy=false,dirty=true,c={},hot=null;
const X={ktm:0,both:.5,kbk:1},s=sp(.5,3.7),z=sp(0,3.9),fall=sp(0,4.6),start=sp(calm?0:1,2.1),base=sp(0,5),top=sp(0,5),la=sp(4,4.4),lo=sp(102,4.4),ld=sp(1,4.4),ALL=[s,z,fall,start,base,top,la,lo,ld];start.t=0;
const mouse=matchMedia('(hover:hover) and (pointer:fine)').matches,tall=()=>W/H<.8,low=()=>H<520;
// the three views, kept clear of the panels, and a view of one station
const view=k=>{const t=tall(),b=base.x,u=top.x;if(k==='ktm')return{la:3.92,lo:102,d:lp(w.fit(5.4/(t?.86:.5),5.7/C((H-b-u-(t?0:6))/H,.3,.9))),ti:.42,x:t?0:-.08,y:(b-u)/2/H};
if(k==='kbk')return{la:3.9,lo:114.2,d:lp(w.fit(10.6/(t?.9:.62),7/C((H-b-u-(t?0:6))/H,.4,.9))),ti:.42,x:t?0:-.07,y:(b-u)/2/H};return{la:t?4.2:4.6,lo:109.4,d:lp(w.fit(t?21:25,low()?11:12)),ti:.46,x:0,y:0}};
const KEY=['la','lo','d','ti','x','y'],aim=()=>{const k=side,t=tall();base.t=k==='both'?0:open?low()?100:t?142:148:t?96:70;top.t=k==='both'?0:t?(plan?285:k==='ktm'?215:165):64;s.t=X[k];z.t=sel?1:0;if(sel){la.t=sel.la;lo.t=sel.lo;ld.t=lp(sel.s==='ktm'?5.4:8);if(z.x<.02)[la,lo,ld].forEach(snap)}wake()};
// out over the sea first, then across, then down again
const cam=()=>{const A=view('ktm'),M=view('both'),B=view('kbk'),u=C(s.x),k=u*u*(3-2*u),n=Math.sin(Math.PI*u)**2,o={};for(const q of KEY)o[q]=mix(A[q],B[q],k)+n*(M[q]-(A[q]+B[q])/2);o.lo+=(s.x-u)*9;
const e=C(z.x),t=tall(),far=Math.hypot(la.t-la.x,lo.t-lo.x),S={la:la.x,lo:lo.x,d:ld.x+Math.min(.55,far*.16),ti:.8,x:t?0:low()?.16:.12,y:t?.16:.06};if(e)for(const q of KEY)o[q]=mix(o[q],S[q],e);
const f=C(fall.x);o.d-=1.7*f*f;o.ti=mix(o.ti,.95,f);o.x*=1-f;o.y*=1-f;const i=start.x;o.d+=.34*i;o.ti-=.26*i;return o};
const $a=(q,f)=>document.querySelectorAll(q).forEach(f);
// what the header and the edge tabs say changes at once
const tabs=()=>{$a('#sw button',b=>b.setAttribute('aria-pressed',b.dataset.s===side));Sound.scene(side==='kbk'?'sarawak':'selat',{mix:[.8,0,.2,0,0,0,0],level:.35});Sound.place(sel?sel.id:null)};
// everything else waits until the camera has landed
const panels=()=>{const one=side!=='both';gov();$a('.nm',b=>b.style.pointerEvents=one?'none':'auto');$a('.eg',b=>b.classList.toggle('s',!one));document.querySelector('.eg.w').classList.toggle('o',side==='ktm');document.querySelector('.eg.e').classList.toggle('o',side==='kbk');
$('in').classList.toggle('o',!one||!!sel);$('ls').classList.toggle('o',!one||!open);$('lb').classList.toggle('o',!one||tall()&&!!sel);$('lb').setAttribute('aria-expanded',open);$('hi').classList.toggle('o',one);document.documentElement.classList.toggle('lsn',one&&open);
if(one){const i=INFO[side],a=$('in').querySelector('a');$('in').querySelector('h2').textContent=i[0];$('in').querySelector('p').textContent=i[1];a.href=i[2];a.textContent=i[3];document.documentElement.style.setProperty('--a',side==='ktm'?'#c93f23':'#0d5239');$('lb').textContent=open?side==='ktm'?'Hide stations':'Hide stops':side==='ktm'?'Show stations':'Show stops';
if(open&&strip!==side){strip=side;const L=$('ls');L.replaceChildren(...S.filter(s=>s.s===side&&!s.o).map(s=>{const b=document.createElement('button');b.dataset.id=s.id;if(s.m){const g=new Image();g.width=520;g.height=325;g.loading='lazy';g.decoding='async';g.alt='';g.draggable=false;g.src=`stops/${s.id}.jpg`;b.append(g)}else{const g=document.createElement('i');g.textContent='Not built yet';b.append(g)}b.append(s.n);b.onclick=()=>pick(s);return b}));L.scrollLeft=0}}
$a('#ls button',b=>{const x=!!sel&&b.dataset.id===sel.id;b.classList.toggle('x',x);x?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current');if(x){const L=$('ls');L.scrollTo({left:b.offsetLeft-L.clientWidth/2+b.offsetWidth/2,behavior:calm?'auto':'smooth'})}});
S.forEach(s=>s.el.classList.toggle('x',s===sel));const d=$('cd');d.classList.toggle('o',!sel);if(sel&&d.dataset.id!==sel.id){d.dataset.id=sel.id;d.classList.toggle('np',!sel.m);d.innerHTML=(sel.m?`<img src="stops/${sel.id}.jpg" width="520" height="325" alt="">`:'')+'<div><h2></h2><p></p>'+(sel.m?'<button class="go">Go inside in 3D</button>':sel.href?`<a class="go" href="${sel.href}">Go to LRT Ipoh</a>`:'')+'</div><button class="cl">Close</button>';d.querySelector('h2').textContent=sel.n;d.querySelector('p').textContent=sel.t;d.querySelector('.cl').onclick=()=>pick(null);if(sel.m){d.querySelector('.go').onclick=enter;fetch(`models/${sel.id}.glb`,{priority:'low'}).catch(()=>{})}}labels()};
let said='both';const off=()=>{moving=true;st.classList.add('mv');dirty=true;if(hot){hot=null;st.classList.remove('pt')}},land=()=>{moving=false;if(side!=='both'&&side!==said)Sound.arrive(side==='kbk'?'kbk':'selat');said=side;panels();st.classList.remove('mv')};
const settle=()=>{tabs();off();aim();if(calm){ALL.forEach(snap);land()}};
const go=k=>{if(k===side&&!sel)return;side=k;sel=null;charge=0;armed=false;settle();history.replaceState(null,'',k==='both'?location.pathname:'#'+k)};
const pick=q=>{if(q===sel)return;sel=q;if(q)side=q.s;charge=0;settle();if(!q)history.replaceState(null,'','#'+side)};
// keep falling towards the station until the 3D model takes over
const back=()=>{busy=false;fall.t=0;history.replaceState(null,'','#'+side);last=0;settle()},enter=()=>{if(busy||!sel||!sel.m)return;busy=true;fall.t=1;off();if(calm)show();wake()},show=()=>{const id=sel.id;history.replaceState(null,'','#'+id);Slice.open(id);hook()},hook=()=>{const g=document.querySelector('dialog.sl');if(g&&!g.dataset.k){g.dataset.k=1;g.addEventListener('close',back)}};
const hover=(x,y,r=26)=>{let b=null,q=r;for(const s of S)if(s.s===side&&s.xy){const d=Math.hypot(s.xy[0]-x,s.xy[1]-y);if(d<q){q=d;b=s}}return b},half=x=>x<w.screen(w.at(4,107)).x?'ktm':'kbk';
// names: placed once, when the camera is still, so none of them flicker on the way
const ord=[...S].sort((a,b)=>(b.k+2*!!b.m*(b.s==='kbk'))-(a.k+2*!!a.m*(a.s==='kbk'))),labels=()=>{if(!S[0].xy)return;const box=[];if(sel){box.push([sel.xy[0]-150,sel.xy[1]-16,sel.xy[0]+150,sel.xy[1]+16])}
for(const q of ord){if(q.s!==side){q.el.classList.add('n');continue}const[x,y]=q.xy,L=q.wd||(q.wd=q.el.lastChild.offsetWidth||80),lf=q.l&&x-L-14>4;q.el.classList.toggle('l',lf);const r=lf?[x-L-14,y-11,x-6,y+11]:[x+6,y-11,x+L+14,y+11],free=!box.some(b=>r[0]<b[2]&&r[2]>b[0]&&r[1]<b[3]&&r[3]>b[1])&&r[0]>0&&r[2]<W;if(free&&q!==sel)box.push(r);q.el.classList.toggle('n',!(q===sel||q===hot||free))}};
const NM=[...document.querySelectorAll('.nm')],GL=['w','e'].map(k=>[document.querySelector('.gl.'+k),document.querySelector('.eg.'+k)]);
// how close the pointer is to leaving over an edge
const edge=()=>{if(!mouse||calm||drag||busy||!(inside||performance.now()-outT<900)||mxp<0||my<70||my>H-(open&&side!=='both'?150:20))return 0;const m=Math.abs(my-H/2)<94?74:34,k=mxp>=W-m?1:mxp<=m?-1:0;return k===1&&side!=='kbk'||k===-1&&side!=='ktm'?k:0};
const draw=(t,dt)=>{const e=edge();if(!e)armed=true;const on=e&&armed&&!moving;charge=C(charge+(on?dt/.5:-dt*2.6));if(on)GL.dir=e;
if(!drag)s.t=X[side]+(charge?.13*ss(charge)*(GL.dir||0):0);
if(on&&charge>=1){const k=GL.dir>0?'kbk':'ktm';go(k)}
// small steps, so a slow frame can't make it jump
let left=dt;while(left>0){const h=Math.min(left,.012);ALL.forEach(q=>tick(q,h));left-=h}
if(busy&&fall.x>.86&&!document.querySelector('dialog.sl[open]'))show();
const n=cam(),still=!dirty&&KEY.every(q=>Math.abs(n[q]-c[q])<1e-6)&&w.u.uE.value>=1&&(!w.map||w.u.uM.value>=1);c=n;
if(!still){dirty=false;w.off(c.x*W,c.y*H);w.sun(52);w.view(c.la,c.lo,Math.exp(c.d),c.ti,0);w.draw(t,dt||.016);
for(const q of S){const a=w.screen(q.p);q.xy=[a.x,a.y];q.el.style.transform=`translate3d(${a.x.toFixed(2)}px,${a.y.toFixed(2)}px,0)`;const v=C(1-Math.abs(s.x-X[q.s])*5)*(1-C(fall.x*2)),k=v.toFixed(2);if(q.op!==k){q.op=k;q.el.style.opacity=k;q.el.style.visibility=v?'visible':'hidden'}}
const o=C(1-Math.abs(s.x-.5)*7)*(1-C(z.x*3));for(const b of NM){const k=b.dataset.s==='ktm',a=w.screen(k?w.at(tall()?7.9:7.6,tall()?104:102.6):w.at(tall()?7.9:7.6,tall()?114.6:113.2));b.style.transform=`translate3d(${a.x.toFixed(2)}px,${a.y.toFixed(2)}px,0)`;b.style.opacity=o;b.style.visibility=o>.01?'visible':'hidden'}
if(!moving&&!charge&&!drag)labels()}
GL.forEach(([g,b],i)=>{const v=charge&&(GL.dir>0)===!!i?ss(charge):0;if(g.v===v)return;g.v=v;g.style.opacity=v;b.style.setProperty('--p',v)});
ways.forEach((q,i)=>{const on=C(1-Math.abs(s.x-i)*1.6)*(1-C(z.x+fall.x));q.e.style.opacity=on;if(!on||calm)return;const L=q.D[q.D.length-1],u=(t/1000/(i?26:22))%2,r=(u>1?2-u:u)*L;let j=1;while(j<q.D.length-1&&q.D[j]<r)j++;const a=w.screen(q.V=(q.V||q.P[0].clone()).copy(q.P[j-1]).lerp(q.P[j],C((r-q.D[j-1])/(q.D[j]-q.D[j-1]))));q.e.style.transform=`translate3d(${a.x.toFixed(2)}px,${a.y.toFixed(2)}px,0)`});
if(moving&&!busy&&!drag&&Math.abs(s.x-s.t)<.006&&Math.abs(z.x-z.t)<.012&&Math.abs(fall.x-fall.t)<.02&&start.x<.03&&Math.hypot(la.x-la.t,lo.x-lo.t)*z.t<.02)land()};
const frame=t=>{raf=0;if(document.hidden)return;const dt=Math.min(.1,(t-(last||t))/1000);last=t;if(!document.querySelector('dialog.sl[open]'))draw(t,dt);if(!calm||w.u.uE.value<1||w.map&&w.u.uM.value<1)raf=requestAnimationFrame(frame)},wake=()=>{if(!raf)raf=requestAnimationFrame(frame)};
const size=()=>{w.size(st);W=w.W();H=w.H();aim();ALL.forEach(q=>q!==start&&q!==fall&&snap(q));dirty=true;S.forEach(q=>q.wd=0);panels();wake()};
// pointer: edges, dots, drags and pinches. A drag moves the camera with your finger, and letting go lets it fall to the nearer side
addEventListener('pointermove',e=>{if(e.pointerType==='mouse'){mxp=e.clientX;my=e.clientY;inside=true}});document.documentElement.addEventListener('mouseleave',e=>{inside=false;outT=performance.now();mxp=e.clientX>=W-3?W:e.clientX<=2?0:-1;my=C(e.clientY,71,H-151)});addEventListener('blur',()=>{inside=false;outT=0});
st.addEventListener('pointerdown',e=>{if(e.target!==w.cv||e.button||busy)return;ptrs.set(e.pointerId,[e.clientX,e.clientY]);w.cv.setPointerCapture(e.pointerId);if(ptrs.size===1)drag={x:e.clientX,y:e.clientY,m:0,s:s.x,v:0,lx:e.clientX,lt:e.timeStamp};else{const[a,b]=[...ptrs.values()];drag={p:Math.hypot(a[0]-b[0],a[1]-b[1]),m:99}}});
const drop=()=>{s.w=3.7;drag=null};
st.addEventListener('pointermove',e=>{if(ptrs.has(e.pointerId)){ptrs.set(e.pointerId,[e.clientX,e.clientY]);if(!drag)return;if(drag.p){if(ptrs.size<2)return;const[a,b]=[...ptrs.values()],k=Math.hypot(a[0]-b[0],a[1]-b[1])/drag.p;if(k>1.25){drop();depth(1,(a[0]+b[0])/2,(a[1]+b[1])/2)}else if(k<.8){drop();depth(-1)}return}
const dx=e.clientX-drag.x,q=Math.max(1,e.timeStamp-drag.lt);drag.v=mix(drag.v,(e.clientX-drag.lx)/q,.4);drag.lx=e.clientX;drag.lt=e.timeStamp;drag.m=Math.max(drag.m,Math.abs(dx),Math.abs(e.clientY-drag.y));if(drag.m<10||sel)return;if(!drag.on){drag.on=1;off();s.w=16}s.t=clampS(drag.s-dx/W*(tall()?.62:.5));return}
if(e.pointerType!=='mouse'||moving)return;const on=e.target===w.cv,was=hot;hot=on&&side!=='both'?hover(e.clientX,e.clientY):null;if(hot!==was)labels();const h=side==='both'&&(on||e.target.closest('.nm'))?half(e.clientX):'';NM.forEach(b=>b.classList.toggle('h',b.dataset.s===h));st.classList.toggle('pt',!!hot||!!h)});
const up=e=>{const d=drag;ptrs.delete(e.pointerId);if(ptrs.size)return;drop();if(!d||d.p)return;if(d.on){const dx=e.clientX-d.x,f=Math.abs(d.v)>.35?Math.sign(d.v):Math.abs(dx)>W*.22?Math.sign(dx):0,to=f<0?'kbk':f>0?'ktm':side;if(to!==side)go(to);else settle();return}
if(e.type!=='pointerup'||d.m>9)return;if(side==='both')return go(half(e.clientX));const q=hover(e.clientX,e.clientY,e.pointerType==='mouse'?26:34);if(q)q===sel?enter():pick(q)};st.addEventListener('pointerup',up);st.addEventListener('pointercancel',up);
// one step in or out, for the wheel, a pinch and the keyboard
const depth=(k,x=W/2,y=H/2)=>{if(k>0){if(side==='both')go(half(x));else if(sel)enter();else{const q=hover(x,y,220);if(q)pick(q)}}else if(sel)pick(null);else if(side!=='both')go('both')};
st.addEventListener('wheel',e=>{if(e.target.closest('dialog'))return;const L=e.target.closest('#ls');if(L){if(Math.abs(e.deltaY)>Math.abs(e.deltaX)){e.preventDefault();L.scrollLeft+=e.deltaY}return}e.preventDefault();const n=performance.now(),gap=n-wheelT;wheelT=n;if(gap>180)wheelA=0;
// one flick is one step: a trackpad keeps sending its tail for a while
if(busy||n-stepT<700||gap<=180&&wheelA===null)return;wheelA=(wheelA||0)+e.deltaY;if(Math.abs(wheelA)>50){const k=wheelA<0?1:-1;wheelA=null;stepT=n;depth(k,e.clientX,e.clientY)}},{passive:false});
$a('[data-s]',b=>b.addEventListener('click',()=>go(b.dataset.s)));
addEventListener('keydown',e=>{if(document.querySelector('dialog[open]')||e.metaKey||e.ctrlKey||e.altKey||e.target.closest('#menu'))return;if(e.key==='Escape')depth(-1);else if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const r=e.key==='ArrowRight';e.preventDefault();if(sel){const L=S.filter(q=>q.s===side&&!q.o),i=L.indexOf(sel)+(r?1:-1);if(L[i])pick(L[i])}else go(r?'kbk':'ktm')}});
$('gp').onclick=()=>{plan=!plan;gov();dirty=true;aim();if(calm){ALL.forEach(snap)}wake()};
$('lb').onclick=()=>{open=!open;panels();aim();if(calm)ALL.forEach(snap);dirty=true;wake()};
$('hi').textContent=mouse?calm?'Pick a railway to zoom in.':'Push your mouse to the left or right edge, or click a side.':'Tap a side, or swipe across.';
addEventListener('resize',size);document.addEventListener('visibilitychange',()=>{last=0;wake()});addEventListener('hashchange',()=>{const h=location.hash.slice(1);if(h==='ktm'||h==='kbk'||h==='both')go(h)});
{const h=location.hash.slice(1),q=S.find(q=>q.id===h);if(h==='plan'){plan=true;side='ktm'}else if(h==='ktm'||h==='kbk')side=h;else if(q){side=q.s;sel=q;if(q.m)addEventListener('DOMContentLoaded',()=>{busy=true;hook()})}}
st.classList.add('mv');w.done=()=>{dirty=true;wake()};w.load(true);tabs();size();if(calm){land();setInterval(()=>w.earth&&w.u.uE.value<1&&wake(),200)}
}}
