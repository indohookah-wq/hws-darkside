/* Live effects of the menu sections (Alex, 22.12.2026): tap a section or a dish photo and its picture gives off smoke, sparks, bubbles, steam, fire, spices, sugar or fireworks.
   Used by every menu page; FX has one function per section (data-b in tools/build_kitchen.py). Off when the phone asks for reduced motion. Slow phones get fewer particles (Q, never below half; it recovers by itself, and the quiet effects never switch off because of it, Alex 23.12.2026). */
(function(){
const kbox=document.querySelector('.kb');if((!kbox&&!document.querySelector('[data-fx]'))||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
const R=(a,b)=>a+Math.random()*(b-a),pick=a=>a[Math.random()*a.length|0],TAU=Math.PI*2;
/* ---------- sprites, drawn once ---------- */
const mk=(s,f)=>{const c=document.createElement('canvas');c.width=c.height=s;f(c.getContext('2d'),s);return c};
const glow=(rgb,core=.15)=>mk(64,(g,s)=>{const r=g.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,`rgba(255,255,255,1)`);r.addColorStop(core,`rgba(${rgb},.95)`);r.addColorStop(.45,`rgba(${rgb},.28)`);r.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=r;g.fillRect(0,0,s,s)});
const soft=rgb=>mk(96,(g,s)=>{const r=g.createRadialGradient(48,48,0,48,48,48);r.addColorStop(0,`rgba(${rgb},.85)`);r.addColorStop(.35,`rgba(${rgb},.42)`);r.addColorStop(.7,`rgba(${rgb},.1)`);r.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=r;g.fillRect(0,0,s,s)});
const S={
 smokeW:soft('226,232,255'),smokeV:soft('168,92,255'),smokeC:soft('90,190,255'),steam:soft('255,246,232'),
 gold:glow('255,190,70'),pink:glow('255,70,170'),cyan:glow('70,215,255'),violet:glow('165,100,255'),white:glow('255,240,225'),green:glow('120,255,160'),
 f1:soft('255,214,90'),f2:soft('255,120,20'),f3:soft('214,38,8'),
 s1:soft('255,176,20'),s2:soft('230,62,24'),s3:soft('250,214,40'),sugar:glow('255,225,240',.3),
 bub:mk(64,g=>{g.beginPath();g.arc(32,32,27,0,TAU);const r=g.createRadialGradient(32,32,12,32,32,28);r.addColorStop(0,'rgba(255,200,80,.05)');r.addColorStop(1,'rgba(255,205,100,.6)');g.fillStyle=r;g.fill();g.lineWidth=2.5;g.strokeStyle='rgba(255,236,190,.95)';g.stroke();g.beginPath();g.arc(32,32,19,3.5,4.5);g.lineWidth=5;g.lineCap='round';g.strokeStyle='#fff';g.stroke()}),
 ice:mk(64,g=>{g.translate(32,32);g.fillStyle='rgba(150,235,255,.6)';g.strokeStyle='rgba(240,253,255,.95)';g.lineWidth=2.5;g.lineJoin='round';const p=[[0,-24],[21,-12],[21,12],[0,24],[-21,12],[-21,-12]];g.beginPath();p.forEach(q=>g.lineTo(...q));g.closePath();g.fill();g.stroke();g.beginPath();g.moveTo(-21,-12);g.lineTo(0,0);g.lineTo(21,-12);g.moveTo(0,0);g.lineTo(0,24);g.stroke()})
};

/* ---------- engine: particles live in page coordinates, so they stay with the page while it scrolls ---------- */
const cv=document.createElement('canvas');cv.className='kb-fx';cv.setAttribute('aria-hidden','true');document.body.appendChild(cv);
const g=cv.getContext('2d');let W,H,D,P=[],jobs=[],last=0,run=0,Q=1,slow=0,avg=16,M={x:0,m:1};
const size=()=>{D=Math.min(devicePixelRatio||1,1.5);const w=document.documentElement.clientWidth,h=innerHeight;if(w===W&&h===H)return;W=w;H=h;cv.width=W*D;cv.height=H*D};size();addEventListener('resize',size);
/* swirling air: turns a straight stream into curls */
const air=(x,y,t)=>[Math.sin(y*.021+t*1.1)*1+Math.sin(y*.047-x*.013+t*1.7)*.7, Math.cos(x*.019-t*.9)*.7+Math.cos(x*.041+y*.017+t*1.3)*.5];
const add=o=>{if(P.length>1300||(Q<1&&Math.random()>Q))return;const p={x:0,y:0,vx:0,vy:0,g:0,d:0,air:0,a:1,s:8,gs:0,r:0,vr:0,t:0,life:1,in:.1,...o};if(M.m<0){p.x=2*M.x-p.x;p.vx=-p.vx}P.push(p)};
const emit=(dur,rate,fn)=>jobs.push({t:0,dur,rate,acc:0,fn,M});
const later=(s,fn)=>jobs.push({t:-s,dur:0,once:fn,M});
function burst(x,y,n,v,sp,o={}){for(let i=0;i<n;i++){const a=R(0,TAU),q=v*Math.sqrt(R(.05,1));add({x,y,vx:Math.cos(a)*q,vy:Math.sin(a)*q,g:240,d:2.1,s:R(5,11),img:pick(sp),life:R(.6,1.5),add:1,streak:1,in:.01,...o})}}
function flash(x,y,img,s){add({x,y,img,s,gs:s*2,life:.35,add:1,in:.01})}

const FX={
 hookah(x,y,k){emit(2.1*k+.3,250,t=>{const n=pick([0,1,2]),a=-.42+Math.sin(t*2.3+n*2.1)*.55+(n-1)*.12,v=R(130,175)*k,m=Math.random();
   add({x:x+R(-3,3),y:y+R(-3,3),vx:Math.cos(a)*v,vy:Math.sin(a)*v,air:88*k,d:.42,s:R(5,8)*k,gs:R(9,15)*k,img:m<Math.min(.5,t*.3)?S.smokeV:m>.92?S.smokeC:S.smokeW,a:.3,life:R(2.4,4),in:.06})});
  emit(1.4*k,26,()=>add({x:x+R(-10,10),y:y+R(-6,6),vx:R(-20,40),vy:R(-90,-30),air:60,s:R(3,6),img:S.gold,life:R(.5,1.1),add:1}))},
 cocktails(x,y,k){flash(x,y,S.pink,60*k);burst(x,y,90*k,430*k,[S.pink,S.pink,S.cyan,S.gold,S.white]);later(.22,()=>burst(x,y,50*k,300*k,[S.cyan,S.pink,S.white]));
  for(let i=0;i<9*k;i++)add({x,y,vx:R(-150,210)*k,vy:R(-330,-140)*k,g:620,d:.4,s:R(16,28)*k,r:R(0,6),vr:R(-6,6),img:S.ice,a:.95,life:R(1,1.5),in:.02})},
 drinks(x,y,k){emit(1.9*k,46,()=>add({x:x+R(-34,34)*k+Math.random()**3*170*k,y:y+R(6,34)*k,vy:R(-150,-60)*k,air:26,d:.1,s:R(4,20)*k*R(.4,1),gs:3,img:S.bub,a:.95,life:R(1,2.1),in:.08,pop:1}));flash(x,y,S.gold,46*k)},
 coffee(x,y,k){for(const o of[-16,0,16])emit(2.3*k,62,t=>add({x:x+o*k+Math.sin(t*2.6+o)*7*k,y:y-8,vx:R(-2,2),vy:R(-64,-54)*k,air:30*k,s:R(4,6)*k,gs:8*k,img:S.steam,a:.24,life:R(1.8,2.8),in:.12}))},
 euro(x,y,k){emit(1.5*k,170,()=>{const q=R(-1,1);add({x:x+q*32*k,y:y+30*k,vx:-q*26,vy:R(-250,-120)*k*(1.15-Math.abs(q)*.6),air:26,s:R(26,46)*k*(1.1-Math.abs(q)*.4),gs:-34*k,img:pick([S.f1,S.f2,S.f2,S.f3,S.f3]),a:.3,life:R(.4,.85),add:1,in:.15})});
  emit(1.7*k,36,()=>add({x:x+R(-30,30)*k,y:y+R(-20,20),vx:R(-20,60),vy:R(-210,-90)*k,air:80,s:R(3,7),img:S.gold,life:R(.7,1.6),add:1}))},
 indian(x,y,k){const f=(v,n)=>{for(let i=0;i<n*k;i++){const a=R(-2.5,.35),q=v*R(.2,1)*k;add({x,y,vx:Math.cos(a)*q,vy:Math.sin(a)*q,g:26,d:2.2,air:38,s:R(16,34)*k,gs:R(24,46)*k,img:pick([S.s1,S.s1,S.s2,S.s3]),a:.42,life:R(1.1,2.3),in:.05})}};f(330,60);later(.25,()=>f(250,34));
  burst(x,y,60*k,360*k,[S.gold,S.gold,S.f2],{g:190,s:4,streak:0,air:30,life:1.5})},
 desserts(x,y,k){emit(1.8*k,62,()=>add({x:x+R(-46,60)*k,y:y-R(40,66)*k,vx:R(-6,12),vy:R(26,64),air:20,s:R(4,10),img:S.sugar,life:R(1.1,1.9),add:1,tw:1}));
  for(let i=0;i<34*k;i++)add({x,y,vx:R(-170,240)*k,vy:R(-340,-130)*k,g:430,d:.7,s:R(9,15),bar:pick(['#ff7ab8','#ffd35c','#7fe3ff','#b58cff','#fff']),r:R(0,6),vr:R(-9,9),life:R(1.1,1.9),in:.02})},
 juice(x,y,k){flash(x,y,S.pink,54*k);burst(x,y,70*k,380*k,[S.pink,S.pink,S.f3,S.gold],{g:520,d:1.2,s:9});later(.15,()=>emit(1.3*k,34,()=>add({x:x+R(-30,30)*k,y:y+R(-10,10),vy:R(-130,-50)*k,air:30,s:R(4,13)*k,img:S.bub,a:.8,life:R(.8,1.6),pop:1})))},
 volt(x,y,k){flash(x,y,S.cyan,70*k);for(let n=0;n<4;n++)later(n*.16,()=>{burst(x,y,26*k,520*k,[S.cyan,S.white,S.violet],{g:0,d:3.4,life:.55});flash(x+R(-30,30)*k,y+R(-30,30)*k,S.violet,34*k)})},
 deals(x,y,k){const sh=[[x,y,[S.gold,S.white]],[x+R(90,150)*k,y-R(30,60)*k,[S.pink,S.white]],[x+R(220,290)*k,y+R(-26,10)*k,[S.cyan,S.violet]],[x+R(60,110)*k,y-R(70,110)*k,[S.green,S.gold]]];
  sh.forEach(([a,b,c],i)=>later(i*.33,()=>{a=Math.min(a,W-40);flash(a,b,c[0],50*k);const n=54*k;for(let j=0;j<n;j++){const q=j/n*TAU,v=R(.86,1.05)*400*k*(j%3?1:.55);add({x:a,y:b,vx:Math.cos(q)*v,vy:Math.sin(q)*v,g:95,d:1.7,s:R(8,14),img:pick(c),life:R(1.1,1.9),add:1,streak:1,in:.01,tw:j%2})}}))}
};

function frame(now){
 const raw=now-last,dt=Math.min(raw/1000,.04);if(raw<400)avg+=(raw-avg)*.06;if(avg>40){if(++slow>24){Q=Math.max(.5,Q*.8);slow=0}}else{slow=0;if(avg<26&&Q<1)Q=Math.min(1,Q+.006)}last=now;const T=now/1000,sy=scrollY;
 for(const j of jobs.slice()){j.t+=dt;M=j.M;if(j.once){if(j.t>=0){j.once();j.done=1}continue}
  j.acc+=dt*j.rate;while(j.acc>1){j.acc--;j.fn(j.t)}if(j.t>j.dur)j.done=1}
 jobs=jobs.filter(j=>!j.done);
 g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,cv.width,cv.height);
 const next=[];
 for(const p of P){p.t+=dt;if(p.t>=p.life)continue;next.push(p);
  const q=Math.exp(-p.d*dt);p.vx*=q;p.vy=p.vy*q+p.g*dt;
  let ax=0,ay=0;if(p.air){const w=air(p.x,p.y,T),e=Math.min(1,p.t*1.6);ax=w[0]*p.air*e;ay=w[1]*p.air*e}
  p.x+=(p.vx+ax)*dt;p.y+=(p.vy+ay)*dt;p.s=Math.max(1,p.s+p.gs*dt);p.r+=p.vr*dt;
  const u=p.t/p.life;let a=p.a*Math.min(1,u/p.in)*(p.pop?(u>.92?(1-u)/.08:1):Math.pow(1-u,1.15));if(p.tw)a*=.55+.45*Math.sin(p.t*26+p.x);
  if(a<.004)continue;const y=p.y-sy;if(y<-120||y>H+120)continue;
  g.globalAlpha=a<0?0:a;g.globalCompositeOperation=p.add?'lighter':'source-over';
  if(p.bar){g.setTransform(D*Math.cos(p.r),D*Math.sin(p.r),-D*Math.sin(p.r),D*Math.cos(p.r),p.x*D,y*D);g.fillStyle=p.bar;g.beginPath();g.roundRect?g.roundRect(-p.s/2,-2.4,p.s,4.8,2.4):g.rect(-p.s/2,-1.8,p.s,3.6);g.fill();continue}
  let w=p.s*2,h=w;let c=1,s=0;
  if(p.streak){const v=Math.hypot(p.vx,p.vy)||1;c=p.vx/v;s=p.vy/v;w=p.s*(1.6+v*.022);h=p.s*1.25}else if(p.r){c=Math.cos(p.r);s=Math.sin(p.r)}
  g.setTransform(D*c,D*s,-D*s,D*c,p.x*D,y*D);g.drawImage(p.img,-w/2,-h/2,w,h)}
 P=next;
 if(P.length||jobs.length)requestAnimationFrame(frame);else{run=0;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,cv.width,cv.height)}
}
const isRtl=()=>getComputedStyle(document.querySelector('.kb-h')||document.documentElement).direction==='rtl',rtl=isRtl();
function fire(k,el,z,y){if(!FX[k]||!el)return;const b=el.getBoundingClientRect();M={x:b.left+b.width/2,m:isRtl()?-1:1};
  FX[k](M.x,(y===undefined?b.top+b.height/2:y)+scrollY,z);if(!run){run=1;last=performance.now();requestAnimationFrame(frame)}}
window.hwsFx=fire;fire.clear=()=>{P=[];jobs=[]};  // main page: hwsFx('hookah', element, size)
if(!kbox)return;
function heat(s){s.classList.add('hot');clearTimeout(s._h);s._h=setTimeout(()=>s.classList.remove('hot'),1700)}
const qf=document.getElementById('kb-q');if(qf)qf.addEventListener('input',()=>{P=[];jobs=[]});  // clear air while searching
let touched=false;
document.querySelector('.kb').addEventListener('click',e=>{touched=true;const s=e.target.closest('.kb-b');if(!s)return;
  const h=e.target.closest('.kb-h');
  if(h){if(s.classList.contains('open')){heat(s);fire(s.dataset.b,h.firstElementChild,1,s.getBoundingClientRect().top+h.offsetHeight/2)}return}  // the open header is sticky: take the section's own place
  if(e.target.matches('.km-i img'))fire(s.dataset.b,e.target,.6)});
/* Quiet life of the closed menu (from Gemini's design): now and then a visible section breathes by itself. Stops while a section is open, during search,
   on a hidden page and after a minute without a touch, so the phone does not get warm. */
const CALM={
 hookah(x,y){emit(2.4,42,t=>{const a=-1+Math.sin(t*2)*.5;add({x:x+R(-5,5),y:y-6,vx:Math.cos(a)*46,vy:Math.sin(a)*46,air:44,d:.3,s:R(5,8),gs:11,img:Math.random()<.45?S.smokeV:Math.random()<.4?S.smokeC:S.smokeW,a:.2,life:R(1.8,3),in:.1})})},
 drinks(x,y){emit(2.2,9,()=>add({x:x+R(-34,34),y:y+R(4,22),vy:R(-60,-34),air:14,d:.1,s:R(2.5,6),img:S.bub,a:.9,life:R(.9,1.6),pop:1}))},
 coffee(x,y){emit(2.4,34,t=>add({x:x+Math.sin(t*2.4)*7,y:y-8,vy:R(-46,-36),air:20,s:R(4,6),gs:7,img:S.steam,a:.2,life:R(1.3,2.1),in:.14}))},
 cocktails(x,y){emit(1.8,8,()=>add({x:x+R(-40,40),y:y+R(-20,20),vy:R(-26,-8),air:10,s:R(4,8),img:pick([S.pink,S.cyan,S.white]),life:R(.6,1.2),add:1,tw:1}))},
 deals(x,y){emit(1.6,12,()=>add({x:x+R(-44,44),y:y+R(-24,24),vy:R(-14,14),s:R(4,9),img:pick([S.gold,S.gold,S.pink]),life:R(.5,1.1),add:1,tw:1}))},
 euro(x,y){emit(1.8,12,()=>add({x:x+R(-36,36),y:y+R(-6,24),vy:R(-70,-34),air:34,s:R(3,6),img:pick([S.gold,S.f2]),life:R(.8,1.5),add:1}))},
 indian(x,y){emit(1.8,16,()=>add({x:x+R(-36,36),y:y+R(-6,20),vy:R(-34,-14),air:26,s:R(5,9),gs:8,img:pick([S.s1,S.s2,S.s3]),a:.35,life:R(1,1.8),in:.2}))},
 desserts(x,y){emit(1.8,14,()=>add({x:x+R(-44,44),y:y-R(18,34),vy:R(16,34),air:10,s:R(3,7),img:S.sugar,life:R(1,1.8),add:1,tw:1}))}};
const box=document.querySelector('.kb'),secs=[...document.querySelectorAll('.kb-b')];let alive=Date.now(),turn=0;
['pointerdown','scroll','keydown'].forEach(n=>addEventListener(n,()=>{alive=Date.now()},{passive:true}));
setInterval(()=>{if(document.hidden||Date.now()-alive>60000||box.classList.contains('find')||box.querySelector('.kb-b.open')||document.querySelector('.km-sheet:not([hidden])'))return;
  const v=secs.filter(s=>{const r=s.getBoundingClientRect();return r.top>-20&&r.top+60<innerHeight});if(!v.length)return;
  const s=v[turn++%v.length],h=v.find(x=>x.dataset.b==='hookah');
  for(const e of new Set(h&&turn%2?[h,s]:[s])){const i=e.querySelector('.kb-h').firstElementChild,b=i.getBoundingClientRect();M={x:b.left+b.width/2,m:rtl?-1:1};CALM[e.dataset.b]&&CALM[e.dataset.b](M.x,b.top+b.height/2+scrollY)}
  if(!run&&jobs.length){run=1;last=performance.now();requestAnimationFrame(frame)}},1500);
/* one puff of smoke when the menu opens, so guests see that it is alive */
setTimeout(()=>{const s=document.getElementById('b-hookah');if(!s||touched||location.hash||scrollY>40||document.hidden)return;
  const i=s.querySelector('.kb-h img'),b=i.getBoundingClientRect();if(b.bottom>innerHeight)return;heat(s);fire('hookah',i,1)},1000);
})();
