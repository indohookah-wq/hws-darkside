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
['kuta-couple-m','kuta-company-m','kuta-work-m','ev-coffee-m','kuta-hall-window-m','kuta-ps5-m','kuta-tea-m','kuta-cocktail-girls-m','sem-hall-screen','sem-party-m'].forEach((p,i)=>{const a=$$('.trio article')[i];if(a)a.insertAdjacentHTML('afterbegin',`<img class="bg" src="/photos/${p}.webp" alt="" loading="lazy">`)});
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
/* The photo ribbons of both lounges (#kshow, #sshow): swipe, arrows, turns every 5 s while on screen; stops for 12 s after a touch. Endless both ways (Alex, 25.12.2026): the photos stand three times in a row and the guest is brought back to the middle set, unseen, when the ribbon rests */
document.querySelectorAll('.kshow').forEach(S=>{const T=S.querySelector('.ks-track'),F=[...T.children],D=[...S.querySelectorAll('.ks-d i')],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const N=F.length,copy=()=>F.map(f=>{const c=f.cloneNode(true);c.setAttribute('aria-hidden','true');return c});T.prepend(...copy());T.append(...copy());
const A=[...T.children],wd=()=>F[0].getBoundingClientRect().width||1,pos=()=>Math.round(T.scrollLeft/wd()),put=p=>T.scrollTo({left:p*wd(),behavior:'instant'});
let n=-1,seen=false,hold=0,touch=false,rest=0;
const home=()=>{clearTimeout(rest);if(touch)return;const p=pos();if(p<N||p>=2*N)put(p%N+N)},idle=()=>{clearTimeout(rest);rest=setTimeout(home,120)};
put(N);T.addEventListener('scroll',idle,{passive:true});T.addEventListener('touchstart',()=>{touch=true},{passive:true});['touchend','touchcancel'].forEach(e=>T.addEventListener(e,()=>{touch=false;idle()},{passive:true}));
const mark=()=>{const i=pos()%N;if(i===n)return;n=i;A.forEach((f,j)=>f.classList.toggle('on',j%N===i));D.forEach((d,j)=>d.classList.toggle('on',j===i));if(seen)A.forEach((f,j)=>{const k=(j-i+N)%N;if(k<2||k===N-1)f.querySelector('img').loading='eager'})};
const go=d=>{home();T.scrollTo({left:(pos()+d)*wd(),behavior:calm?'instant':'smooth'})};
const wait=()=>{hold=Date.now()+12000};
T.addEventListener('scroll',mark,{passive:true});['pointerdown','touchstart','keydown','wheel'].forEach(e=>S.addEventListener(e,wait,{passive:true}));
S.querySelector('.ks-p').addEventListener('click',()=>{wait();go(-1)});S.querySelector('.ks-n').addEventListener('click',()=>{wait();go(1)});
let W=innerWidth;addEventListener('resize',()=>{if(innerWidth!==W){W=innerWidth;put(Math.max(0,n)+N)}});
new IntersectionObserver(e=>{seen=e[0].isIntersecting;if(seen){const k=n;n=-1;mark();if(k<0)hold=Date.now()}},{threshold:.4}).observe(S);
mark();if(!calm)setInterval(()=>{if(seen&&!document.hidden&&Date.now()>hold)go(1)},5000)});
/* rating stars: rows on screen take turns, star by star; no two rows run at the same time */
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)(()=>{let last=null;const see=r=>{const b=r.getBoundingClientRect();return b.width&&b.top>70&&b.bottom<innerHeight-70};
(function turn(){const all=[...document.querySelectorAll('.g-stars')].filter(see);if(document.hidden||!all.length)return setTimeout(turn,500);
 const i=all.indexOf(last)+1,r=all[i%all.length];last=i>=all.length?all[0]:r;last.classList.add('run');const x=last;setTimeout(()=>x.classList.remove('run'),3500);setTimeout(turn,3650+(all.indexOf(x)===all.length-1?1300:0))})()})();
