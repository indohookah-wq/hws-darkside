/* Main page: hookahs and offers as live cards with a reader (22.12.2026, Alex). Texts: home/live.<lang>.js (window.HWS_LIVE[lang]).
   Upgrades the static .mix, .offers and .amen lists; effects come from menu/fx.js (window.hwsFx). #hk-<id> opens a card. */
(()=>{
const L=window.HWS_LIVE=window.HWS_LIVE||{},V=(document.currentScript&&document.currentScript.dataset.v)||'',LG=['en','id','ru','fr','zh','ja','ar','hi'],asked={},$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const HK=['express','classic','signature','premium','fruit','electronic','tea','pineapple'],OF=['shots','sixth','squad','combo','happy','guess'];
const LOOK={express:['#22d3ee','#c04dff','hookah'],classic:['#5cc8ff','#8a7bff','hookah'],signature:['#e9e4f5','#c04dff','deals'],premium:['#ff9d3d','#a24dff','hookah'],fruit:['#ff4f6d','#ff4fd0','juice'],electronic:['#38e6a4','#c04dff','volt'],tea:['#ffd27a','#ff5fb8','coffee'],pineapple:['#ffc233','#4be08a','cocktails'],
 shots:['#ff7a33','#ff3d81','euro'],sixth:['#5ce1ff','#b58cff','deals'],squad:['#ff5fb8','#ffb02e','cocktails'],combo:['#b58cff','#38d6ff','hookah'],happy:['#38e6a4','#22d3ee','volt'],guess:['#ff5fb8','#5ce1ff','hookah']};
/* line icons, 48 x 48 */
const I={shots:'<path d="M14 16h20l-3 24H17z"/><path d="M16 26h16"/><path class="a-pulse" d="M24 12c-4-4 1-6 0-10 5 3 5 7 0 10z"/>',
 sixth:'<rect x="4" y="10" width="40" height="28" rx="5"/><circle class="a-blink" cx="14" cy="19" r="3"/><circle class="a-blink b" cx="24" cy="19" r="3"/><circle class="a-blink c" cx="34" cy="19" r="3"/><circle class="a-blink" cx="14" cy="29" r="3"/><circle class="a-blink b" cx="24" cy="29" r="3"/><path d="M30.500 29l2.500 3 5-6"/>',
 squad:'<path d="M3 14h16l-8 10zM11 24v12M7 36h8M29 14h16l-8 10zM37 24v12M33 36h8"/><path class="a-pulse" d="M24 8v8M20 12h8"/>',
 combo:'<path d="M13 18h6v6h-6zM16 24v6M16 30c-6 3-8 7-8 11h16c0-4-2-8-8-11zM20 32c7-2 6 7 2 7"/><path class="a-puff" d="M13 14c-2-3 3-4 1-8"/><path class="a-puff b" d="M19 14c-2-3 3-4 1-8"/><path d="M29 18h16l-8 10zM37 28v13M32 41h10M40 18l4-8"/>',
 happy:'<circle cx="24" cy="24" r="19"/><path class="a-hand" d="M24 24V10"/><path class="a-pulse" d="M25 17l-6 9h9l-5 8"/>',
 guess:'<path d="M18 13a6 6 0 1 1 9 5c-2 1.200-3 2.500-3 5"/><path class="a-pulse" d="M24 27.500v.1"/><circle class="a-blink" cx="10" cy="38" r="5"/><circle class="a-blink b" cx="24" cy="38" r="5"/><circle class="a-blink c" cx="38" cy="38" r="5"/>'};
/* amenities, 24 x 24, by data-t key */
const A={a1:'<path class="a-pulse" d="M3 9c5-5 13-5 18 0"/><path d="M6 13c3-3 9-3 12 0M9.500 16.500c1.500-1.500 3.500-1.500 5 0"/><circle cx="12" cy="20" r=".6"/>',a3:'<path d="M4 4h10l-5 7zM9 11v8M6 19h6M18 4v15M16 4v5h4V4"/>','a.hookah':'<path d="M10 7h4v3h-4zM12 10v4M12 14c-4 1-5 4-5 7h10c0-3-1-6-5-7z"/><path class="a-puff" d="M12 5c-1-2 1-2 0-4"/>',a8:'<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4M9 15l2 2 4-4"/>','a.pay':'<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 11h18M7 15h4"/>',a6:'<circle cx="11" cy="4" r="1.600"/><path d="M11 8v6h5l3 5M11 10h5"/><path d="M8 12a5 5 0 1 0 6 6"/>',
 'ak.terrace':'<g class="a-sway"><path d="M12 21c1-5 1-8 0-12M12 9C9 5 5 6 3 9c3-1 6-1 9 0zM12 9c3-4 7-3 9 0-3-1-6-1-9 0zM12 9c-1-4 1-6 4-6-1 2-2 4-4 6z"/></g>',a5:'<rect x="4" y="3" width="16" height="18" rx="4"/><path d="M10 17V7h3a3 3 0 0 1 0 6h-3"/>','ak.ps5':'<path d="M7 7h10c4 0 5 11 2 11-2 0-3-3-4-3H9c-1 0-2 3-4 3C2 18 3 7 7 7z"/><path class="a-pulse" d="M8 10v3M6.500 11.500h3M16 11.500h.1"/>','ak.art':'<rect class="a-pulse" x="3" y="4" width="18" height="14" rx="1"/><path d="M6 15l4-5 3 3 2-2 3 4M9 21h6"/>',
 'as.terrace':'<path d="M4 16h16l-2 4H6zM12 16V8"/><path class="a-pulse" d="M12 8c-1-4-6-3-6 2M12 8c1-4 6-3 6 2"/>','as.projector':'<rect x="3" y="4" width="18" height="12" rx="1"/><path d="M12 16v4M8 20h8"/><path class="a-pulse" d="M10 7.500v5l4-2.500z"/>','as.dance':'<circle cx="13" cy="4" r="1.700"/><g class="a-sway"><path d="M12 8l-1 6 3 3v4M11 14l-4 6M12 9l5 1 2-4M12 9l-5 2-2-3"/></g>','as.neonbar':'<path class="a-pulse" d="M4 5h16l-8 9z"/><path d="M12 14v6M8 20h8"/>'};
const svg=(d,n)=>`<svg viewBox="0 0 ${n} ${n}" aria-hidden="true">${d}</svg>`;
const base='/',home=$('#home')||document.body,lang=()=>L[document.documentElement.lang]?document.documentElement.lang:null;
const mixes=$$('#mixes .mix'),offs=$$('#offers .offers article');let T=null,box,last=null,cur=null;
const paint=(e,k)=>{e.style.setProperty('--c',LOOK[k][0]);e.style.setProperty('--d',LOOK[k][1])};
const pic=(k,m)=>`${base}home/img/hk-${k}${m?'-m':''}.webp`;
/* texts of one language, loaded when needed */
function need(){const l=document.documentElement.lang;if(L[l]||asked[l]||!LG.includes(l))return;asked[l]=1;const s=document.createElement('script');s.src=`${base}home/live.${l}.js?v=${V}`;s.onload=()=>{upgrade();hash()};document.head.appendChild(s)}
function upgrade(){need();
 T=L[lang()];if(!T)return;
 document.documentElement.classList.add('live');
 for(const[s,f]of[['#mixes','hall'],['#offers','sem-bar-logo']]){const b=$(s);if(b&&!$('.hk-bg',b))b.insertAdjacentHTML('afterbegin',`<div class="hk-bg" aria-hidden="true"><img src="${base}photos/${f}.webp" alt="" loading="lazy"></div>`)}
 mixes.forEach((m,i)=>{const k=HK[i],t=T.hk[k];paint(m,k);m.dataset.fx=LOOK[k][2];m.dataset.k=k;
  if(!$('.hk-pic',m)){m.insertAdjacentHTML('afterbegin',`<div class="hk-pic"><img src="${pic(k)}" srcset="${pic(k,1)} 375w, ${pic(k)} 750w" sizes="(max-width:1000px) 50vw, 280px" alt="" loading="lazy" width="750" height="840"><span class="hk-time">${svg('<circle cx="10" cy="10" r="9" fill="none" stroke="#fff" stroke-width="1.6"/><path d="M10 10V4" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>',20)}<span></span></span></div>`);
   const h=$('h4',m);h.innerHTML=`<button type="button" aria-haspopup="dialog">${h.innerHTML}</button>`;const p=$('.meta',m);p.innerHTML=`<span dir="ltr">${p.innerHTML}</span><span class="hk-read"><span></span><i>→</i></span>`;p.removeAttribute('dir')}
  $('.hk-time>span',m).textContent=t.time;$('.hk-read>span',m).textContent=T.ui.read});
 offs.forEach((o,i)=>{const k=OF[i],t=T.of[k];paint(o,k);o.dataset.k=k;const h=$('h4',o),p=$('p',o);
  if(!$('.hk-ic',o)){o.insertAdjacentHTML('afterbegin',`<span class="hk-ic">${svg(I[k],48)}</span>`);o.insertAdjacentHTML('beforeend','<span class="hk-read"><span></span><i>→</i></span>');h.removeAttribute('data-t');p.removeAttribute('data-t')}
  h.innerHTML=`<button type="button" aria-haspopup="dialog">${t.t}</button>`;p.textContent=t.s;$('.hk-read>span',o).textContent=T.ui.more});
 $$('#offers .amen li').forEach(l=>{const d=A[l.dataset.t];if(d&&!$('svg',l)){const w=l.textContent;l.innerHTML=svg(d,24)+`<span data-t="${l.dataset.t}">${w}</span>`;l.removeAttribute('data-t')}});
 let g=$('.hk-bars');if(!g){g=document.createElement('div');g.className='hk-bars';const m=$('#mixes .menu');m.before(g)}
 g.innerHTML=`<h4>${T.ui.bars}</h4>`+HK.filter(k=>T.hk[k].min).map(k=>{const t=T.hk[k];return`<button type="button" data-k="${k}" style="--c:${LOOK[k][0]};--d:${LOOK[k][1]};--a:${t.min[0]/120*100}%;--b:${t.min[1]/120*100}%"><span>${t.t}</span><i></i><b>${t.time}</b></button>`}).join('')+`<p class="hk-leg">${T.ui.leg}</p>`;
}
/* the guest picks the strength (1-10 since 23.12.2026, two numbers per word), the same in every hookah (Alex, 22.12.2026); it is remembered and goes into the order */
let str=0;try{str=+localStorage.getItem('hws-str10')||2*localStorage.getItem('hws-strength')||0;if(!(str>=1&&str<=10))str=0}catch(e){}
const lvl=n=>Math.ceil(n/2)-1;
const dial=()=>`<div class="hk-dial" role="group" aria-labelledby="hk-dh"><h3 id="hk-dh">${T.ui.strh}</h3><div class="hk-nums" dir="ltr">${[1,2,3,4,5,6,7,8,9,10].map(n=>`<button type="button" data-str="${n}" aria-label="${n}: ${T.ui.lv[lvl(n)]}">${n}</button>`).join('')}</div><p class="hk-lv" aria-live="polite"></p></div>`;
function setStr(){const d=box&&$('.hk-dial',box);if(!d)return;$$('[data-str]',d).forEach(b=>{const n=+b.dataset.str;b.classList.toggle('on',n<=str);b.classList.toggle('me',n===str);b.setAttribute('aria-pressed',String(n===str))});
 $('.hk-lv',d).innerHTML=str?`<b>${str}/10 · ${T.ui.lv[lvl(str)]}</b> · ${T.ui.lvh[lvl(str)]}`:T.ui.strp;
 $$('[data-ord]',box).forEach(a=>a.href=a.dataset.ord+'#order&add='+cur+(str?':'+str:''))}
function html(k){const h=T.hk[k],t=h||T.of[k],w=(document.documentElement.lang==='en'?'':'/'+document.documentElement.lang),wa=w==='/hi'?'':w; /* Hindi has no articles and Mixbooks: English ones */
 const facts=h?`<div class="hk-facts"><div><span>${T.ui.time}</span><b>${t.timef||t.time}</b></div><div><span>${T.ui.who}</span><b>${t.who}</b></div></div>${dial()}`:'';
 const set=h?HK:OF,i=set.indexOf(k),p=set[(i+set.length-1)%set.length],n=set[(i+1)%set.length],nm=x=>(T.hk[x]||T.of[x]).t;
 return`<div class="hk-side${k==='signature'?' book':''}">${k==='signature'?`<img class="b" src="${pic(k,1)}" alt=""><img src="${base}home/img/hk-signature-book.webp" alt="${t.alt||t.t}">`:h?`<img src="${pic(k)}" alt="${t.alt||t.t}">`:`<span class="hk-ic">${svg(I[k],48)}</span>`}</div><button class="hk-x" type="button" aria-label="${T.ui.close}">×</button>
 <div class="hk-txt"><h2 tabindex="-1" id="hk-h">${t.t}</h2><p class="hk-cost">${t.cost}</p>${facts}${t.body.map(b=>b[0]==='h'?`<h3>${b[1]}</h3>`:`<p>${b[1]}</p>`).join('')}
 <div class="hk-go">${h?`<a class="btn hot" data-ord="${w}/menu/kuta/" href="${w}/menu/kuta/#hookah">${T.ui.ordk}</a><a class="btn" data-ord="${w}/menu/seminyak/" href="${w}/menu/seminyak/#hookah">${T.ui.ords}</a>`:`<a class="btn hot" href="${w}/menu/kuta/#offers">${T.ui.kuta}</a><a class="btn" href="${w}/menu/seminyak/#offers">${T.ui.sem}</a>`}</div>
 ${t.links?`<div class="hk-more">${t.links.map(([a,b])=>`<a href="${wa}${a}">${b}</a>`).join('')}</div>`:''}<p class="hk-note">${h?T.ui.note:T.ui.note18}</p>
 <div class="hk-nav"><button type="button" data-go="${p}">← ${nm(p)}</button><button type="button" data-go="${n}">${nm(n)} →</button></div></div>`}
function show(k,push){if(!T||!LOOK[k])return;cur=k;if(!box){box=document.createElement('div');box.className='hk-r';box.hidden=true;document.body.appendChild(box);
  box.addEventListener('click',e=>{const sb=e.target.closest('[data-str]');if(sb){str=+sb.dataset.str;try{localStorage.setItem('hws-str10',str)}catch(_){}setStr();if(window.hwsFx)hwsFx('hookah',sb,.18+str*.05);if(window.hwsTrack)hwsTrack('select_content',{content_type:'strength',content_id:cur+'_'+str});return}const g=e.target.closest('[data-go]');if(g){history.replaceState(null,'','#hk-'+g.dataset.go);show(g.dataset.go);return}if(e.target===box||e.target.closest('.hk-x'))shut();else if(e.target.closest('.hk-side'))puff()});
  box.addEventListener('keydown',e=>{if(e.key==='Escape')shut();if(e.key==='Tab'){const f=$$('button,a[href]',box),a=document.activeElement;if(e.shiftKey&&(a===f[0]||a.id==='hk-h')){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f[f.length-1]){e.preventDefault();f[0].focus()}}})}
 if(box.hidden){last=document.activeElement;if(push)history.pushState({hk:1},'','#hk-'+k)}
 if(window.hwsFx)hwsFx.clear();box.innerHTML=`<div class="hk-box" role="dialog" aria-modal="true" aria-labelledby="hk-h">${html(k)}</div>`;paint(box.firstChild,k);if(k==='signature'&&window.hwsLion)setTimeout(()=>hwsLion($('.hk-side.book img:not(.b)',box),'book',.3));setStr();box.hidden=false;document.documentElement.style.overflow='hidden';$('#hk-h').focus({preventScroll:true});setTimeout(puff,260);
 if(window.hwsTrack)hwsTrack('select_content',{content_type:'home_card',content_id:k})}
function puff(){if(window.hwsFx&&cur&&!box.hidden)at(cur,$('.hk-side',box),1.2)}
/* from the bowl of a photo (upper third) or the middle of an icon */
function at(k,e,z){const r=e.getBoundingClientRect();hwsFx(LOOK[k][2],e,z,r.top+r.height*(HK.includes(k)?.24:.5))}
function hide(){if(!box||box.hidden)return;box.hidden=true;cur=null;document.documentElement.style.overflow='';if(last&&last.focus)last.focus({preventScroll:true})}
function shut(){if(history.state&&history.state.hk)history.back();else{history.replaceState(null,'',location.pathname+location.search);hide()}}
function hash(){const m=/^#hk-(\w+)$/.exec(location.hash);if(m&&LOOK[m[1]]){if(cur!==m[1])show(m[1])}else hide()}
document.addEventListener('click',e=>{const c=e.target.closest('#mixes .mix,.hk-bars button,#offers .offers article');if(!c||!T||e.target.closest('a'))return;const k=c.dataset.k,i=$('.hk-pic,.hk-ic',c);
 if(i&&window.hwsFx){c.classList.add('hot');at(k,i,.8);setTimeout(()=>{c.classList.remove('hot');show(k,1)},420)}else show(k,1)});
addEventListener('popstate',hash);
upgrade();hash();
new MutationObserver(()=>{upgrade();if(cur&&T)show(cur)}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
/* a slow wave over the cards on screen, left to right and row by row, a rest, and again; it waits while a card is touched or open */
if(!matchMedia('(prefers-reduced-motion:reduce)').matches)[['#mixes','.mix'],['#offers','.offers article'],['#everyone','.trio article'],['#journal','.post'],['#reviews','.quotes figure']].forEach(([q,c])=>{const sec=$(q);if(!sec)return;let hold=0,run=[];const all=()=>$$(c,sec);all().forEach(m=>m.classList.add('wv'));
 ['pointerdown','pointermove'].forEach(e=>sec.addEventListener(e,x=>{if(e==='pointerdown'||x.pointerType==='mouse'){hold=Date.now()+2500;all().forEach(m=>m.classList.remove('wave'))}},{passive:true}));
 const seen=()=>all().filter(m=>{const r=m.getBoundingClientRect();return r.width&&r.top+r.height*.35<innerHeight&&r.bottom-r.height*.35>70&&!m.classList.contains('rv')});
 (function step(){let next=650;if(document.hidden||cur||Date.now()<hold){run=[]}else{if(!run.length)run=seen();
   const m=run.shift();if(m){m.classList.add('wv','wave');setTimeout(()=>m.classList.remove('wave'),1150);if(!run.length)next=2900}}
  setTimeout(step,next)})()});
/* a card breathes by itself now and then while the hookah section is on screen */
let n=0;setInterval(()=>{if(document.hidden||!window.hwsFx||cur)return;const v=mixes.filter(m=>{const r=m.getBoundingClientRect();return r.top>40&&r.top+r.width<innerHeight});if(v.length){const m=v[n++%v.length];{const e=$('.hk-pic',m),r=e.getBoundingClientRect();hwsFx(m.dataset.k==='tea'?'coffee':'hookah',e,.42,r.top+r.height*.24)}}},4200);
})();
