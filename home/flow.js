/* Main page: icons and tap effects on the buttons, photo cards, blocks that come up while scrolling (22.12.2026, Alex). Styles: home/flow.css. */
(()=>{
const $$=(s,r=document)=>[...r.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* first match wins; the icon is CSS, so a language change does not remove it */
const IC=[['[data-wish]','heart'],['[data-jall],a[href="#journal"]','news'],['[data-mbk],[data-mbny],[data-mbds]','book'],['[data-kplan],[data-splan],[data-bk]','table'],['[data-kmk],[data-kmenu],[data-nyemenu]','menu'],['a[href="#mixes"]','hookah'],['a[href="#offers"]','gift'],['a[href="#reviews"]','star'],['a[href="#visit"],a[href*="maps.app"]','pin'],['a[href="#lounge"],a[href="#seminyak"]','door'],['[data-faq]','ask'],['a[href*="instagram.com"]','insta'],['a[href^="tel:"]','phone'],['a[href*="wa.me"]','wa'],['a[href*="bachata"]','dance']];
$$('.btn,#sheet a').forEach(b=>{if(b.closest('.hk-r'))return;const m=IC.find(x=>b.matches(x[0]));if(m)b.dataset.ic=m[1]});
const sheet=document.getElementById('sheet');if(sheet){sheet.dataset.live='';$$('a',sheet).forEach((a,i)=>a.style.animationDelay=i*.03+'s')}
/* a small effect of its own for every kind of button */
const FX={menu:'euro',hookah:'hookah',gift:'deals',table:'cocktails',book:'hookah',heart:'desserts',star:'deals',news:'coffee',pin:'volt',wa:'drinks',phone:'drinks',door:'volt',ask:'volt',insta:'desserts',dance:'deals'};
document.addEventListener('click',e=>{const b=e.target.closest('[data-ic]');if(!b)return;b.classList.add('tap');setTimeout(()=>b.classList.remove('tap'),450);
 if(window.hwsFx&&!calm)hwsFx(FX[b.dataset.ic]||'deals',b,.45);
 if(b.closest('.quick')&&window.hwsTrack)hwsTrack('select_content',{content_type:'home_quick',content_id:b.dataset.ic+(b.matches('[data-kplan]')?'_kuta':b.matches('[data-splan]')?'_seminyak':'')})});
/* our own photos behind «Couples, Friends, Nomads» */
['arch-m','kuta-art-wall-m','kuta-hall-long-m'].forEach((p,i)=>{const a=$$('.trio article')[i];if(a)a.insertAdjacentHTML('afterbegin',`<img class="bg" src="/photos/${p}.webp" alt="" loading="lazy">`)});
/* the header link of the section on screen */
const links=$$('.nav>a[href^="#"]');
if('IntersectionObserver'in window){
 const now=new IntersectionObserver(es=>es.forEach(e=>{const l=links.find(a=>a.hash==='#'+e.target.id);if(l)l.classList.toggle('here',e.isIntersecting)}),{rootMargin:'-45% 0px -50% 0px'});
 links.forEach(a=>{const s=document.getElementById(a.hash.slice(1));if(s)now.observe(s)});
 if(!calm){
  const up=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting||e.boundingClientRect.top<0){e.target.classList.add('in');up.unobserve(e.target);setTimeout(()=>e.target.classList.remove('rv','in'),1700)}}),{rootMargin:'0px 0px -7% 0px'});
  $$('section.band .kicker,section.band h3.title,section.band .intro,.tue,.place-hero,.place-pair figure,.trio article,.offers article,.hk-bars,.mix,.quotes figure,.post,.facts div,.bkc').forEach(b=>{if(b.getBoundingClientRect().top<innerHeight)return;const i=[...b.parentNode.children].indexOf(b);if(b.matches('.place-pair figure,.trio article,.offers article,.mix,.quotes figure,.post'))b.style.setProperty('--dl',i%4*.08+'s');b.classList.add('rv');up.observe(b)});
 }}
/* a light puff over the hookah tile now and then while the first screen is open */
const q=document.querySelector('.quick [data-ic=hookah]');
if(q&&!calm)setInterval(()=>{if(document.hidden||!window.hwsFx||location.hash.startsWith('#hk-'))return;const r=q.getBoundingClientRect();if(scrollY<innerHeight*.25&&r.top>0)hwsFx('hookah',q,.3)},5200);
})();
