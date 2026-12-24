/* «Back to top» on every page (Alex, 25.12.2026): a round neon button that appears after the first screen and stays above the order bar and the booking bar */
(()=>{if(document.querySelector('.totop'))return;const D=document,H=D.documentElement,calm=matchMedia('(prefers-reduced-motion:reduce)');
const L={en:'Back to top',id:'Kembali ke atas',ru:'Наверх',fr:'Haut de page',zh:'返回顶部',ja:'トップへ戻る',ar:'إلى الأعلى',hi:'ऊपर जाएँ'};
const b=D.createElement('button');b.type='button';b.className='totop';b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/></svg>';D.body.appendChild(b);
b.onclick=()=>{scrollTo({top:0,behavior:calm.matches?'instant':'smooth'});b.blur();try{if(window.hwsTrack)hwsTrack('back_to_top',{page:location.pathname})}catch(e){}};
let q=0,z=0;function see(){q=0;const s=D.getElementById('story'),from=s?s.offsetTop+s.offsetHeight-innerHeight*.5:innerHeight*.9,on=scrollY>from&&getComputedStyle(H).overflowY!=='hidden'&&getComputedStyle(D.body).overflowY!=='hidden';
 if(on){b.setAttribute('aria-label',L[(H.lang||'en').slice(0,2)]||L.en);const w=b.getBoundingClientRect();let up=16;
  D.querySelectorAll('.dock.on,.km-cart,.mx-bar').forEach(e=>{if(e.matches('.dock')){if(e.offsetHeight)up=Math.max(up,e.offsetHeight+4);return}const r=e.getBoundingClientRect();if(r.height&&r.left<w.right+8&&r.right>w.left-8)up=Math.max(up,innerHeight-r.top+12)});b.style.setProperty('--up',up+'px')}
 b.classList.toggle('on',on);b.tabIndex=on?0:-1}
const ask=()=>{if(!q)q=requestAnimationFrame(see)};addEventListener('scroll',()=>{ask();clearTimeout(z);z=setTimeout(ask,300)},{passive:true});addEventListener('resize',ask);D.addEventListener('click',()=>setTimeout(ask,350));see()})();
