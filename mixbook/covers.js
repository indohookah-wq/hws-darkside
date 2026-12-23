/* Living Mixbook covers (Alex, 23.12.2026, test): the lion breathes smoke from the nose, Santa breathes out, his hookah smokes and glows, a little snow falls.
   Points are in the pixels of the cover, 1000 x 1414. One canvas over each cover; it stops when the cover is off screen or under an open sheet. */
(()=>{
if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
const TAU=Math.PI*2,R=(a,b)=>a+Math.random()*(b-a),H=1414;
/* cloudy smoke sprites, drawn once */
const puff=(rgb,seed)=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');let s=seed;const r=()=>(s=(s*16807)%2147483647)/2147483647;
 for(let i=0;i<22;i++){const a=r()*TAU,d=Math.sqrt(r())*34,x=64+Math.cos(a)*d,y=64+Math.sin(a)*d,q=7+r()*17,k=g.createRadialGradient(x,y,0,x,y,q);k.addColorStop(0,`rgba(${rgb},.2)`);k.addColorStop(1,`rgba(${rgb},0)`);g.fillStyle=k;g.fillRect(0,0,128,128)}return c};
const WHITE=[7,91,403,1777].map(s=>puff('236,240,255',s)),WARM=[13,77,509,2203].map(s=>puff('255,232,206',s));
const dot=(()=>{const c=document.createElement('canvas');c.width=c.height=32;const g=c.getContext('2d'),k=g.createRadialGradient(16,16,0,16,16,16);k.addColorStop(0,'#fff');k.addColorStop(.35,'rgba(255,255,255,.8)');k.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=k;g.fillRect(0,0,32,32);return c})();
const ember=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),k=g.createRadialGradient(64,64,0,64,64,64);k.addColorStop(0,'rgba(255,150,60,.9)');k.addColorStop(.3,'rgba(255,90,30,.4)');k.addColorStop(1,'rgba(255,70,20,0)');g.fillStyle=k;g.fillRect(0,0,128,128);return c})();

const LION={first:.4,every:5.2,len:1.5},SANTA={first:.8,every:6,len:2.1};
/* how strong a breath is now, 0..1 */
const breath=(b,t)=>{const p=(t-b.first)%b.every;return t<b.first||p>b.len?0:Math.sin(p/b.len*Math.PI)};
const LAMP=[[649,1016,46],[841,1108,40],[750,1044,24],[795,1047,24],[914,1069,24],[887,994,18],[902,1023,18]];

function live(img,kind,shift){
 const c=document.createElement('canvas');c.className='cvs';c.setAttribute('aria-hidden','true');img.after(c);const g=c.getContext('2d');
 const o={img,c,on:false,t:shift||0,dead:()=>!c.isConnected};let P=[],em=0,wi=0,k=1;
 const F=kind==='santa'?Array.from({length:46},()=>({x:R(0,1000),y:R(0,H),r:R(2.500,7.500),v:R(26,62),a:R(.35,.95),w:R(0,TAU)})):[];
 const add=(x,y,vx,vy,s,grow,life,a,set,wob)=>P.push({x,y,vx,vy,s,grow,life,a,t:0,i:set[Math.random()*4|0],r:R(0,TAU),q:R(-.5,.5),wob:wob||0,ph:R(0,TAU)});
 o.fit=()=>{const w=img.clientWidth,h=img.clientHeight,f=Math.min(w/1000,h/H);if(!f)return;const W=1000*f,Q=H*f;c.style.width=W+'px';c.style.height=Q+'px';c.style.left=img.offsetLeft+img.clientLeft+(w-W)/2+'px';c.style.top=img.offsetTop+img.clientTop+(h-Q)/2+'px';const d=Math.min(devicePixelRatio||1,2);c.width=Math.round(W*d);c.height=Math.round(Q*d);k=c.width/1000};
 o.step=dt=>{o.t+=dt;const t=o.t;g.setTransform(k,0,0,k,0,0);g.clearRect(0,0,1000,H);
  if(kind==='lion'){const b=breath(LION,t);em+=b*dt*60;while(em>1){em--;for(const s of[-1,1]){const v=R(250,370)*(.55+.45*b),n=R(.50,.66);add(500+s*R(24,29),R(679,685),s*Math.cos(n)*v,Math.sin(n)*v,R(9,15),R(46,72),R(1.900,3),R(.32,.52),WHITE)}}}
  else{const b=breath(SANTA,t);em+=b*dt*34;while(em>1){em--;add(R(224,232),R(858,864),R(120,215),R(-34,-8),R(11,19),R(46,78),R(1.800,3),R(.32,.56),WARM)}
   wi+=dt*22;while(wi>1){wi--;add(700+R(-9,9),R(798,806),0,R(-88,-70),R(9,15),R(11,18),R(3.200,4.400),R(.3,.5),WHITE,1)}
   const e=.55+.25*Math.sin(t*2.300)+.12*Math.sin(t*7.100);g.globalCompositeOperation='lighter';g.globalAlpha=e;g.drawImage(ember,628,744,144,144);
   LAMP.forEach(([x,y,r],i)=>{g.globalAlpha=.16+.12*Math.sin(t*(1.700+i*.37)+i*2);g.drawImage(ember,x-r*1.500,y-r*1.500,r*3,r*3)});g.globalCompositeOperation='source-over'}
  P=P.filter(p=>(p.t+=dt)<p.life);
  for(const p of P){const u=p.t/p.life,dr=Math.exp(-dt*(p.wob?.05:1.150));
   if(p.wob){p.y+=p.vy*dt;const h=(805-p.y);p.x=700+(p.x0??(p.x0=p.x-700))+Math.sin(h*.022-t*1.150)*Math.min(26,h*.13)+h*.05}
   else{p.vx*=dr;p.vy=p.vy*dr-(kind==='lion'?38:13)*dt;p.x+=(p.vx+Math.sin(t*1.300+p.ph)*9)*dt;p.y+=p.vy*dt}
   p.r+=p.q*dt;const s=p.s+p.grow*p.t,a=p.a*Math.min(1,u*(kind==='lion'?22:7))*(1-u)**1.350;if(a<.01)continue;
   g.globalAlpha=a;const z=s/64,co=Math.cos(p.r)*z*k,si=Math.sin(p.r)*z*k;g.setTransform(co,si,-si,co,p.x*k,p.y*k);g.drawImage(p.i,-64,-64)}
  g.setTransform(k,0,0,k,0,0);
  for(const f of F){f.y+=f.v*dt;f.x+=Math.sin(t*.8+f.w)*12*dt+5*dt;if(f.y>H+8){f.y=-8;f.x=R(-20,1000)}if(f.x>1008)f.x=-8;g.globalAlpha=f.a;g.drawImage(dot,f.x-f.r,f.y-f.r,f.r*2,f.r*2)}
  g.globalAlpha=1};
 return o}

const all=[],KIND={main:'lion',ny:'lion',ds:'santa'},sheet=document.getElementById('mbr');
const io=new IntersectionObserver(es=>{for(const e of es){const o=all.find(o=>o.img===e.target);if(o){o.on=e.isIntersecting;if(o.on&&o.c.style.width==='')o.fit()}}go()},{threshold:.05});
const ro=new ResizeObserver(es=>{for(const e of es)all.find(o=>o.img===e.target)?.fit()});
let raf=0,last=0;
function tick(n){raf=0;for(let i=all.length;i--;)if(all[i].dead()){io.unobserve(all[i].img);ro.unobserve(all[i].img);all.splice(i,1)}
 const dt=n-last;if(dt>=24){last=n;for(const o of all)if(o.on&&(!sheet||sheet.hidden||sheet.contains(o.img)))o.step(Math.min(dt/1000,.06))}go()}
function go(){if(!raf&&!document.hidden&&all.some(o=>o.on))raf=requestAnimationFrame(tick)}
document.addEventListener('visibilitychange',go);
window.hwsCover=(img,b)=>{if(!img||!KIND[b])return;const o=live(img,KIND[b],b==='ny'?-1.700:0);all.push(o);ro.observe(img);io.observe(img);return o};
})();
