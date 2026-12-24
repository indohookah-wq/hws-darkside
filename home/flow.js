/* Main page: icons and tap effects on the buttons, photo cards, blocks that come up while scrolling (22.12.2026, Alex). Styles: home/flow.css. */
(()=>{
const $$=(s,r=document)=>[...r.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* first match wins; the icon is CSS, so a language change does not remove it */
const IC=[['[data-wish]','heart'],['[data-jall],a[href="#journal"]','news'],['[data-mbk],[data-mbny],[data-mbds]','book'],['[data-kplan],[data-splan],[data-bk]','table'],['[data-kmk],[data-kmenu],[data-nyemenu]','menu'],['a[href="#mixes"]','hookah'],['a[href="#offers"]','gift'],['a[href="#reviews"]','star'],['a[href="#visit"],a[href*="maps.app"],[data-route]','pin'],['a[href="#lounge"],a[href="#seminyak"]','door'],['[data-faq]','ask'],['a[href*="instagram.com"]','insta'],['a[href^="tel:"]','phone'],['a[href*="wa.me"]','wa'],['a[href*="bachata"]','dance']];
$$('.btn').forEach(b=>{if(b.closest('.hk-r'))return;const m=IC.find(x=>b.matches(x[0]));if(m)b.dataset.ic=m[1]});
/* a small effect of its own for every kind of button */
const FX={menu:'euro',hookah:'hookah',gift:'deals',table:'cocktails',book:'hookah',heart:'desserts',star:'deals',news:'coffee',pin:'volt',wa:'drinks',phone:'drinks',door:'volt',ask:'volt',insta:'desserts',dance:'deals'};
document.addEventListener('click',e=>{const b=e.target.closest('[data-ic]');if(!b)return;b.classList.add('tap');setTimeout(()=>b.classList.remove('tap'),450);
 if(window.hwsFx&&!calm)hwsFx(FX[b.dataset.ic]||'deals',b,.45);});
/* our own photos behind the ten evenings */
['arch-m','kuta-art-wall-m','kuta-hall-long-m','ev-coffee-m','kuta-hall-window-m','kuta-hall-neon-m','ev-tea-m','ev-cocktails-m','sem-hall-screen','sem-bachata-night'].forEach((p,i)=>{const a=$$('.trio article')[i];if(a)a.insertAdjacentHTML('afterbegin',`<img class="bg" src="/photos/${p}.webp" alt="" loading="lazy">`)});
/* the header link of the section on screen */
const links=$$('.nav>a[href^="#"]');
if('IntersectionObserver'in window){
 const now=new IntersectionObserver(es=>es.forEach(e=>{const l=links.find(a=>a.hash==='#'+e.target.id);if(l)l.classList.toggle('here',e.isIntersecting)}),{rootMargin:'-45% 0px -50% 0px'});
 links.forEach(a=>{const s=document.getElementById(a.hash.slice(1));if(s)now.observe(s)});
 if(!calm){
  const up=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting||e.boundingClientRect.top<0){e.target.classList.add('in');up.unobserve(e.target);setTimeout(()=>e.target.classList.remove('rv','in'),1700)}}),{rootMargin:'0px 0px -7% 0px'});
  $$('section.band .kicker,section.band h3.title,section.band .intro,.tue,.place-hero,.place-pair figure,.trio article,.offers article,.hk-bars,.mix,.quotes figure,.post,.facts div,.bkc').forEach(b=>{if(b.getBoundingClientRect().top<innerHeight)return;const i=[...b.parentNode.children].indexOf(b);if(b.matches('.place-pair figure,.trio article,.offers article,.mix,.quotes figure,.post'))b.style.setProperty('--dl',i%4*.08+'s');b.classList.add('rv');up.observe(b)});
 }}
})();
/* Kuta slideshow: swipe, arrows, turns every 5 s while on screen; stops for 12 s after a touch */
(()=>{const S=document.getElementById('kshow');if(!S)return;const T=S.querySelector('.ks-track'),F=[...T.children],D=[...S.querySelectorAll('.ks-d i')],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
let n=-1,seen=false,hold=0;
const mark=()=>{const i=Math.max(0,Math.min(F.length-1,Math.round(T.scrollLeft/(T.clientWidth||1))));if(i===n)return;n=i;F.forEach((f,j)=>f.classList.toggle('on',j===i));D.forEach((d,j)=>d.classList.toggle('on',j===i));[i,i+1].forEach(j=>{const m=F[j%F.length].querySelector('img');if(seen)m.loading='eager'})};
const go=i=>{i=(i+F.length)%F.length;T.scrollTo({left:i*T.clientWidth,behavior:calm?'auto':'smooth'})};
const wait=()=>{hold=Date.now()+12000};
T.addEventListener('scroll',mark,{passive:true});['pointerdown','touchstart','keydown','wheel'].forEach(e=>S.addEventListener(e,wait,{passive:true}));
S.querySelector('.ks-p').addEventListener('click',()=>{wait();go(n-1)});S.querySelector('.ks-n').addEventListener('click',()=>{wait();go(n+1)});
addEventListener('resize',()=>T.scrollTo({left:Math.max(0,n)*T.clientWidth,behavior:'instant'}));
new IntersectionObserver(e=>{seen=e[0].isIntersecting;if(seen){const k=n;n=-1;mark();if(k<0)hold=Date.now()}},{threshold:.4}).observe(S);
mark();if(!calm)setInterval(()=>{if(seen&&!document.hidden&&Date.now()>hold)go(n+1)},5000)})();
