/* Mixbook pages: three living covers on a shelf; a tap opens the reader with three tabs, pages to swipe, search and an order button (23.12.2026, Alex; the same as on HWS At Home).
   Books and mixes: window.MBOOKS (mixbook/books.js, made by tools/build_mixbook.py). Texts: window.MBT in the page. The order itself is MIX_JS (data-mix).
   #p=5 opens page 5 of this page's own book, #b=ny&p=3 a page of another one; the Back button closes the reader. */
(()=>{
const B=window.MBOOKS,T=window.MBT,x=document.getElementById('mbr'),$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),src=(b,i,z)=>B[b].dir+String(i).padStart(2,'0')+(z?'-z':'')+'.webp',calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
let bk=null,back=null,pushed=false;
const hash=(b,p)=>'#'+(b===T.own?'':'b='+b+'&')+'p='+p;
$$('#shelf .bk').forEach(e=>window.hwsCover&&hwsCover($('img',e),e.dataset.b));
function draw(b,p){bk={b,p:0,q:''};const D=B[b],first=x.hidden;if(first)back=document.activeElement;
 x.innerHTML=`<div class="mr" role="dialog" aria-modal="true" aria-labelledby="mrh"><header><h2 tabindex="-1" id="mrh" dir="auto">${D.t}</h2><button type="button" class="mr-x" data-r="close" aria-label="${T.close}">×</button></header><div class="mr-tabs">${Object.keys(B).map(k=>`<button type="button" data-r="tab:${k}" aria-pressed="${k===b}">${B[k].tag}</button>`).join('')}</div>
 <div class="mr-w" dir="ltr"><div class="mr-p" id="mrp" tabindex="0" aria-label="${T.pages}">${Array.from({length:D.n},(_,i)=>`<div><img data-s="${src(b,i+1)}" alt="${D.t}, ${T.page} ${i+1}" width="1000" height="1414" draggable="false"></div>`).join('')}</div><button type="button" class="mr-a pv" data-r="turn:-1" aria-label="${T.prev}">‹</button><button type="button" class="mr-a nx" data-r="turn:1" aria-label="${T.next}">›</button><span class="mr-c" id="mrc" aria-live="polite"></span></div>
 <div class="mr-f"><input type="search" id="mrq" autocomplete="off" enterkeyhint="search" placeholder="${T.find}" aria-label="${T.find}"></div><div class="mr-l" id="mrl"></div></div>`;
 if(!first)$('.mr',x).style.animation='none';x.hidden=false;document.documentElement.style.overflow='hidden';
 const g=$('#mrp');let w;g.addEventListener('scroll',()=>{clearTimeout(w);w=setTimeout(()=>{if(bk&&g.isConnected)set(Math.round(g.scrollLeft/g.clientWidth)+1)},70)});
 g.addEventListener('click',e=>{if(e.target.tagName==='IMG')zoom(bk.p)});$('#mrq').addEventListener('input',e=>{bk.q=e.target.value;list()});
 set(p,true);g.scrollLeft=(p-1)*g.clientWidth;if(window.hwsCover)hwsCover($('img',g),b);{const q=$('.mr-tabs',x),w=$('[aria-pressed=true]',q);q.scrollLeft+=w.getBoundingClientRect().left-q.getBoundingClientRect().left-(q.clientWidth-w.offsetWidth)/2}$('#mrh').focus({preventScroll:true});
 if(first&&window.hwsTrack)hwsTrack('select_content',{content_type:'mixbook',content_id:b})}
function set(p,quiet){if(p===bk.p)return;bk.p=p;const n=B[bk.b].n;$$('#mrp img').forEach((e,i)=>{if(Math.abs(i+1-p)<2&&e.dataset.s){e.src=e.dataset.s;delete e.dataset.s}});
 $('#mrc').textContent=p+' / '+n;$('.pv',x).disabled=p===1;$('.nx',x).disabled=p===n;if(!quiet)history.replaceState(history.state,'',hash(bk.b,p));if(bk.q.trim().length<2)list()}
function list(){const D=B[bk.b],q=bk.q.trim().toLowerCase(),f=q.length>1;let m=D.m.filter(z=>f?z.slice(1,5).join(' ').toLowerCase().includes(q):z[4]===bk.p);if(!f&&!m.length)m=D.m.filter(z=>z[4]===bk.p+1);
 $('#mrl').innerHTML=m.length?m.map(z=>`<div class="mr-i"><button type="button" class="pg" dir="ltr" data-r="page:${z[4]}" aria-label="${T.show}: ${z[4]}">${z[1]}</button><div><b dir="auto">${esc(z[2])}</b><small dir="ltr">${esc(z[3])}</small></div><button type="button" class="ad" dir="ltr" data-mix="${z[0]}" aria-label="${T.order}: ${esc(z[2])}">+ ${T.price}K</button></div>`).join(''):`<p>${f?T.none:T.swipe}</p>`}
const to=p=>{const g=$('#mrp');if(p<1||p>B[bk.b].n)return;g.scrollTo({left:(p-1)*g.clientWidth,behavior:calm?'auto':'smooth'});set(p)};
function zoom(p){const z=document.createElement('div');z.className='mr-z';z.innerHTML=`<button type="button" class="mr-x" aria-label="${T.close}">×</button><div dir="ltr"><img src="${src(bk.b,p,1)}" alt="${T.page} ${p}"></div>`;$('.mr',x).append(z);const d=$('div',z),mid=()=>d.scrollLeft=(d.scrollWidth-d.clientWidth)/2,off=()=>{z.remove();$('#mrp')?.focus({preventScroll:true})};$('img',z).onload=mid;z.addEventListener('click',e=>{e.stopPropagation();off()});z.addEventListener('keydown',e=>{if(e.key==='Escape'){e.stopPropagation();off()}});$('button',z).focus()}
function hide(){if(x.hidden)return;x.hidden=true;x.innerHTML='';bk=null;pushed=false;document.documentElement.style.overflow='';back?.isConnected&&back.focus({preventScroll:true})}
function close(){if(pushed)history.back();else{history.replaceState(null,'',location.pathname+location.search);hide()}}
function open(b,p){if(x.hidden){history.pushState({mb:1},'',hash(b,p));pushed=true}else history.replaceState(history.state,'',hash(b,p));draw(b,p)}
function sync(){const m=/^#(?:b=(\w+)&)?p=(\d+)$/.exec(location.hash);if(!m||(m[1]&&!B[m[1]])){hide();return}const b=m[1]||T.own,p=Math.min(B[b].n,Math.max(1,+m[2]));if(!bk||bk.b!==b)draw(b,p);else if(bk.p!==p)to(p)}
document.addEventListener('click',e=>{const s=e.target.closest('#shelf .bk');if(s&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){e.preventDefault();open(s.dataset.b,1);return}
 const b=e.target.closest('[data-r]');if(!b){if(e.target===x)close();return}const[a,v]=b.dataset.r.split(':');
 if(a==='close')close();else if(a==='tab'){if(v!==bk.b){open(v,1);$(`[data-r="tab:${v}"]`,x).focus({preventScroll:true})}}else if(a==='turn')to(bk.p+ +v);else if(a==='page')to(+v)});
x.addEventListener('keydown',e=>{const wh=document.getElementById('mx-where');if(wh&&!wh.hidden)return;if(e.key==='Escape')close();else if(!e.target.matches('input')&&e.key==='ArrowRight')to(bk.p+1);else if(!e.target.matches('input')&&e.key==='ArrowLeft')to(bk.p-1);
 else if(e.key==='Tab'){const f=$$('button:not(:disabled),input,[tabindex="0"]',x),a=document.activeElement;if(e.shiftKey&&(a===f[0]||a.id==='mrh')){e.preventDefault();f.at(-1).focus()}else if(!e.shiftKey&&a===f.at(-1)){e.preventDefault();f[0].focus()}}});
addEventListener('popstate',sync);sync();
})();
