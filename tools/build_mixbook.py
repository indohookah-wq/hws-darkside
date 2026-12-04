#!/usr/bin/env python3
"""Build the Mixbook flip-book pages: mixbook/index.html and <lang>/mixbook/index.html.

Page images live in mixbook/p/NN.webp (1000 px wide) and NN-z.webp (1654 px, for zoom).
PAGES below sets the order. "cover" / "back" entries draw an HTML placeholder page instead of an image.

Two books: the main Mixbook (/mixbook/, images in mixbook/p/) and the New Year Mixbook
(/mixbook/new-year/, images in mixbook/ny/, mixes listed in NY_MIXES).

Run from the repository root:  python3 tools/build_mixbook.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_journal import (ROOT, SITE, LANGS, HREFLANG, UI, esc, head, nav, footer,  # noqa: E402
                           cta_html, home_path)

PAGES = [f"{n:02d}" for n in range(1, 17)]  # our printed version (set.pdf, 02.12.2026) with HWS covers
DARKSIDE_URL = "https://darkside.id/mixes/book"

# New Year Mixbook (12 pages, built 04.12.2026 from Alex's photos and cards 50-59)
NY_PAGES = [f"{n:02d}" for n in range(1, 13)]
NY_MIXES = [  # number, name, edition, flavours, page with the card
    (50, "Christmas Gingerbread", "Special Edition", "Cinnamon, Vanilla, Honey, Cookie", 3),
    (51, "Winter Cranberry", "Special Edition", "Cranberry, Orange, Cinnamon, Pomegranate", 3),
    (52, "Santa's Chocolate", "Special Edition", "Chocolate, Vanilla, Mint, Cream", 5),
    (53, "Winter Apple Pie", "Special Edition", "Apple, Pear, Vanilla, Honey, Cinnamon", 5),
    (54, "Midnight Christmas", "Special Edition", "Blackberry, Blueberry, Mint, Blackcurrant", 7),
    (55, "Golden Celebration", "New Year Edition", "Pear, Peach, Lemon, Elderflower", 7),
    (56, "New Year's Paradise", "New Year Edition", "Mango, Passion Fruit, Coconut, Pineapple", 9),
    (57, "Red Velvet Midnight", "New Year Edition", "Raspberry, Vanilla, Strawberry, Cream", 9),
    (58, "Blue Countdown", "New Year Edition", "Blueberry, Lemon, Mint, Lime", 11),
    (59, "Midnight Gold", "New Year Edition", "Black Cherry, Pomegranate, Vanilla, Grape", 11),
]
NY = {
    "en": dict(title="New Year Mixbook: Christmas & New Year shisha mixes at HWS & Darkside, Bali",
               desc="Ten festive shisha mixes for Christmas and New Year: gingerbread, cranberry, hot chocolate, apple pie, tropical fruit and more. Order them by number in Kuta and Seminyak.",
               h1="New Year Mixbook", to_ny="New Year Mixbook: 10 festive mixes →", to_main="Main Mixbook →", mixes="Mixes in this book"),
    "id": dict(title="Mixbook Tahun Baru: mix shisha Natal & Tahun Baru di HWS & Darkside, Bali",
               desc="Sepuluh mix shisha untuk Natal dan Tahun Baru: gingerbread, cranberry, cokelat panas, pai apel, buah tropis, dan lainnya. Pesan berdasarkan nomor di Kuta dan Seminyak.",
               h1="Mixbook Tahun Baru", to_ny="Mixbook Tahun Baru: 10 mix spesial →", to_main="Mixbook utama →", mixes="Mix di buku ini"),
    "ru": dict(title="Новогодний Mixbook: праздничные кальянные миксы в HWS & Darkside, Бали",
               desc="Десять праздничных миксов к Рождеству и Новому году: имбирное печенье, клюква, горячий шоколад, яблочный пирог, тропические фрукты и другие. Заказывайте по номеру в Куте и Семиньяке.",
               h1="Новогодний Mixbook", to_ny="Новогодний Mixbook: 10 праздничных миксов →", to_main="Основной Mixbook →", mixes="Миксы в этой книге"),
    "fr": dict(title="Mixbook Nouvel An : mélanges chicha de Noël et du Nouvel An chez HWS & Darkside, Bali",
               desc="Dix mélanges chicha pour Noël et le Nouvel An : pain d'épices, canneberge, chocolat chaud, tarte aux pommes, fruits tropicaux et plus encore. Commandez-les par numéro à Kuta et à Seminyak.",
               h1="Mixbook Nouvel An", to_ny="Mixbook Nouvel An : 10 mélanges festifs →", to_main="Mixbook principal →", mixes="Les mélanges de ce livre"),
    "zh": dict(title="新年 Mixbook：HWS & Darkside 巴厘岛的圣诞与新年水烟口味",
               desc="十款圣诞与新年节日水烟口味：姜饼、蔓越莓、热巧克力、苹果派、热带水果等。在库塔和水明漾两家店按编号点单。",
               h1="新年 Mixbook", to_ny="新年 Mixbook：10 款节日口味 →", to_main="主 Mixbook →", mixes="本册口味"),
    "ja": dict(title="New Year Mixbook：HWS & Darkside（バリ）のクリスマス＆新年シーシャミックス",
               desc="クリスマスと新年のための10種類のシーシャミックス。ジンジャーブレッド、クランベリー、ホットチョコレート、アップルパイ、トロピカルフルーツなど。クタ店・スミニャック店で番号を伝えて注文できます。",
               h1="New Year Mixbook", to_ny="New Year Mixbook：10種のホリデーミックス →", to_main="メインのMixbook →", mixes="この本のミックス"),
    "ar": dict(title="Mixbook رأس السنة: خلطات شيشة لعيد الميلاد ورأس السنة في HWS & Darkside، بالي",
               desc="عشر خلطات شيشة احتفالية لعيد الميلاد ورأس السنة: خبز الزنجبيل، التوت البري، الشوكولاتة الساخنة، فطيرة التفاح، الفواكه الاستوائية وغيرها. اطلبها برقمها في كوتا وسيمينياك.",
               h1="Mixbook رأس السنة", to_ny="Mixbook رأس السنة: 10 خلطات احتفالية ←", to_main="Mixbook الرئيسي ←", mixes="الخلطات في هذا الكتاب"),
}

MB = {
    "en": dict(title="Mixbook: Darkside shisha mixes at HWS & Darkside, Bali",
               desc="Flip through our shisha mix book made with Darkside Indonesia: mixes from Indonesia and around the world. The same book is on the tables in Kuta and Seminyak.",
               hint="Swipe or use the arrows to turn pages. Tap a page to zoom in.",
               order="Found your mix? Tell the shisha master its name or number.",
               credit="Mixes by Darkside Indonesia", prev="Previous page", next="Next page", close="Close", page="Page"),
    "id": dict(title="Mixbook: mix shisha Darkside di HWS & Darkside, Bali",
               desc="Buka buku mix shisha kami bersama Darkside Indonesia: mix dari Indonesia dan seluruh dunia. Buku yang sama ada di meja Kuta dan Seminyak.",
               hint="Geser atau pakai tanda panah untuk membalik halaman. Ketuk halaman untuk memperbesar.",
               order="Sudah ketemu mix-nya? Sebutkan nama atau nomornya ke shisha master.",
               credit="Mix oleh Darkside Indonesia", prev="Halaman sebelumnya", next="Halaman berikutnya", close="Tutup", page="Halaman"),
    "ru": dict(title="Mixbook: миксы Darkside в HWS & Darkside на Бали",
               desc="Листайте нашу книгу кальянных миксов, сделанную с Darkside Indonesia: миксы из Индонезии и со всего мира. Та же книга лежит на столах в Куте и в Семиньяке.",
               hint="Листайте свайпом или стрелками. Нажмите на страницу, чтобы увеличить.",
               order="Выбрали микс? Назовите кальянному мастеру его название или номер.",
               credit="Миксы от Darkside Indonesia", prev="Предыдущая страница", next="Следующая страница", close="Закрыть", page="Страница"),
    "fr": dict(title="Mixbook : mélanges chicha Darkside chez HWS & Darkside, Bali",
               desc="Feuilletez notre carnet de mélanges chicha créé avec Darkside Indonesia : des mélanges d'Indonésie et du monde entier. Le même livre est sur les tables à Kuta et à Seminyak.",
               hint="Balayez ou utilisez les flèches pour tourner les pages. Touchez une page pour l'agrandir.",
               order="Vous avez trouvé votre mélange ? Donnez son nom ou son numéro au maître chicha.",
               credit="Mélanges par Darkside Indonesia", prev="Page précédente", next="Page suivante", close="Fermer", page="Page"),
    "zh": dict(title="Mixbook：HWS & Darkside 巴厘岛的 Darkside 水烟口味册",
               desc="翻阅我们与 Darkside Indonesia 合作的水烟口味册：从印尼风味到世界各地的口味。库塔和水明漾两家店的桌上都有同一本。",
               hint="左右滑动或点击箭头翻页。点击页面可放大。",
               order="选好口味了？把名称或编号告诉水烟师即可。",
               credit="口味配方来自 Darkside Indonesia", prev="上一页", next="下一页", close="关闭", page="第"),
    "ja": dict(title="Mixbook：HWS & Darkside（バリ）のDarksideシーシャミックス",
               desc="Darkside Indonesia と作ったシーシャミックスの本をめくってみてください。インドネシアから世界各地まで。クタ店・スミニャック店のテーブルにも同じ本があります。",
               hint="スワイプまたは矢印でページをめくれます。ページをタップすると拡大できます。",
               order="気になるミックスが見つかったら、名前か番号をシーシャマスターに伝えてください。",
               credit="ミックス：Darkside Indonesia", prev="前のページ", next="次のページ", close="閉じる", page="ページ"),
    "ar": dict(title="Mixbook: خلطات شيشة Darkside في HWS & Darkside، بالي",
               desc="تصفّح كتاب خلطات الشيشة الذي أعددناه مع Darkside Indonesia: خلطات من إندونيسيا ومن حول العالم. الكتاب نفسه موجود على الطاولات في كوتا وسيمينياك.",
               hint="اسحب أو استخدم الأسهم لتقليب الصفحات. المس الصفحة لتكبيرها.",
               order="وجدت خلطتك؟ أخبر معلّم الشيشة باسمها أو رقمها.",
               credit="الخلطات من Darkside Indonesia", prev="الصفحة السابقة", next="الصفحة التالية", close="إغلاق", page="صفحة"),
}

CSS = """
.wrap{max-width:1200px}
.txt{max-width:760px;margin:0 auto}
.mb{margin:8px auto 18px;overflow:hidden;padding:6px 0 4px}
.mb-stage{position:relative;margin:0 auto;perspective:2400px;touch-action:pan-y;user-select:none;-webkit-user-select:none;outline:none;
  width:min(100%,calc((100vh - 200px)*1000/1414));width:min(100%,calc((100svh - 200px)*1000/1414));aspect-ratio:1000/1414}
.mb-stage.spread{width:min(100%,calc((100vh - 200px)*2000/1414));width:min(100%,calc((100svh - 200px)*2000/1414));aspect-ratio:2000/1414}
.mb-slot{position:absolute;top:0;height:100%;width:50%;container-type:size;background:#050505}
.mb-l{left:0}.mb-r{right:0}
.mb-stage:not(.spread) .mb-l{display:none}
.mb-stage:not(.spread) .mb-r{width:100%}
.mb-slot.empty{background:transparent}
.mb-stage.spread .mb-slot:not(.empty){box-shadow:0 18px 40px rgba(0,0,0,.55)}
.mb-stage.spread::after{content:"";position:absolute;top:0;bottom:0;left:calc(50% - 18px);width:36px;pointer-events:none;
  background:linear-gradient(90deg,transparent,rgba(0,0,0,.45) 45%,rgba(255,255,255,.06) 50%,rgba(0,0,0,.45) 55%,transparent);z-index:3}
.mb-stage .pg{display:block;width:100%;height:100%;object-fit:cover;cursor:zoom-in;-webkit-user-drag:none}
.leaf{position:absolute;top:0;height:100%;width:50%;transform-style:preserve-3d;z-index:5;will-change:transform}
.mb-stage:not(.spread) .leaf{width:100%}
.leaf .face{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden;background:#050505;container-type:size}
.leaf .face.back{transform:rotateY(180deg)}
.leaf .face::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(0,0,0,.35),transparent 25%,transparent 75%,rgba(0,0,0,.35))}
.mb-stage .pg-cover{width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center;padding:14cqh 8cqw 10cqh;
  background:radial-gradient(ellipse at 50% 35%,#2a2a2a 0,#121212 45%,#060606 100%);color:#f1f1f1;font-family:"Arial Black",Arial,sans-serif;cursor:default}
.pg-cover .t1{font-size:11cqw;font-weight:900;letter-spacing:.04em;line-height:1}
.pg-cover .t2{font:400 4.6cqw/1.2 Arial,sans-serif;letter-spacing:.08em;margin-top:2cqh}
.pg-cover .mk{font-size:8.5cqw;font-weight:900;letter-spacing:.03em;line-height:1.1}
.pg-cover .mk i{font:italic 400 9cqw Georgia,serif;margin:0 .15em}
.pg-cover .mk small{display:block;font:700 3.2cqw/1.4 Arial,sans-serif;letter-spacing:.5em;margin-top:1.5cqh}
.pg-cover .ln{font:400 3.6cqw/1.7 Arial,sans-serif;color:#cfcfcf}
.pg-cover .ln b{color:#fff}
.pg-cover a{color:#ff8fc6;text-decoration:none}
.mb-bar{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:14px;font-size:15px;color:var(--muted)}
.mb-btn{width:46px;height:46px;border-radius:50%;border:1px solid var(--line);background:var(--panel);color:var(--text);font-size:26px;line-height:1;cursor:pointer}
.mb-btn:disabled{opacity:.35;cursor:default}
.mb-hint{text-align:center;color:var(--muted);font-size:14px;margin:8px 0 0}
.mb-zoom{position:fixed;inset:0;z-index:50;background:#050508;overflow:auto;-webkit-overflow-scrolling:touch}
.mb-zoom img{display:block;width:min(100%,1654px);height:auto;margin:0 auto}
@media (max-width:899px){.mb-zoom img{width:200vw;max-width:none}}
.mb-close{position:fixed;top:12px;right:12px;z-index:51;width:48px;height:48px;border-radius:50%;border:1px solid var(--line);background:var(--panel);color:#fff;font-size:28px;cursor:pointer}
.credit{color:var(--muted);font-size:14px}
.mb-switch{display:inline-block;margin:4px 0 0;padding:10px 16px;border:1px solid var(--violet);border-radius:999px;text-decoration:none;color:var(--text);font-weight:600;font-size:15px}
.mixes{list-style:none;padding:0;margin:8px 0 24px;display:grid;gap:8px}
.mixes li{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 14px}
.mixes a{color:var(--text);text-decoration:none;font-weight:700}
.mixes .n{display:inline-block;min-width:2.2em;color:#c9a66b;font-weight:800}
.mixes small{display:block;color:var(--muted);font-size:14px;margin-top:2px}
"""

JS = r"""
(()=>{const T=[...document.querySelectorAll('.mb-pages .pg')],N=T.length;
const st=document.getElementById('mbStage'),L=st.querySelector('.mb-l'),R=st.querySelector('.mb-r');
const cnt=document.getElementById('mbCount'),pb=document.getElementById('mbPrev'),nb=document.getElementById('mbNext');
const Z=document.getElementById('mbZoom'),ZI=document.getElementById('mbZimg'),ZC=document.getElementById('mbClose');
const mq=matchMedia('(min-width: 900px)'),still=matchMedia('(prefers-reduced-motion: reduce)');
let sp=mq.matches,i=0,busy=false;
const S=()=>Math.floor(N/2)+1, pair=s=>[s*2-1,s*2];
function load(k){const t=T[k];if(t&&t.dataset.src&&!t.getAttribute('src'))t.src=t.dataset.src}
function node(k){if(k<0||k>=N)return null;load(k);const c=T[k].cloneNode(true);if(c.dataset.src&&!c.getAttribute('src'))c.src=c.dataset.src;c.dataset.k=k;return c}
function fill(el,k){el.replaceChildren();const n=node(k);if(n)el.appendChild(n);el.classList.toggle('empty',!n)}
function page(){return sp?Math.max(0,pair(i)[0]):i}
function bar(){if(sp){const[l,r]=pair(i);cnt.textContent=(l<0?r+1:r>=N?l+1:(l+1)+'–'+(r+1))+' / '+N;pb.disabled=i===0;nb.disabled=i===S()-1}
  else{cnt.textContent=(i+1)+' / '+N;pb.disabled=i===0;nb.disabled=i===N-1}
  history.replaceState(null,'','#p='+(page()+1))}
function render(){st.classList.toggle('spread',sp);if(sp){const[l,r]=pair(i);fill(L,l);fill(R,r);[l-2,l-1,r+1,r+2].forEach(load)}
  else{L.replaceChildren();fill(R,i);[i+1,i+2,i-1].forEach(load)}bar()}
function leaf(side,front,back){const lf=document.createElement('div');lf.className='leaf';
  if(sp){lf.style[side]='0';lf.style.transformOrigin=side==='right'?'left center':'right center'}else{lf.style.left='0';lf.style.transformOrigin='left center'}
  const f=document.createElement('div');f.className='face front';const b=document.createElement('div');b.className='face back';
  const a=node(front),c=node(back);if(a)f.appendChild(a);if(c)b.appendChild(c);lf.append(f,b);st.appendChild(lf);return lf}
function anim(lf,from,to,done){if(still.matches){lf.remove();done();return}
  lf.animate([{transform:'rotateY('+from+'deg)'},{transform:'rotateY('+to+'deg)'}],{duration:700,easing:'cubic-bezier(.35,.1,.2,1)'}).finished.then(()=>{done();lf.remove();busy=false})}
function go(d){if(busy)return;
  if(sp){const s=i+d;if(s<0||s>=S())return;busy=!still.matches;const[l,r]=pair(i),[l2,r2]=pair(s);
    if(d>0){fill(R,r2);const lf=leaf('right',r,l2);i=s;anim(lf,0,-180,()=>{fill(L,l2);bar()})}
    else{fill(L,l2);const lf=leaf('left',l,r2);i=s;anim(lf,0,180,()=>{fill(R,r2);bar()})}
    [l2-2,l2-1,r2+1,r2+2].forEach(load)}
  else{const j=i+d;if(j<0||j>=N)return;busy=!still.matches;
    if(d>0){fill(R,j);const lf=leaf('left',i,-1);i=j;anim(lf,0,-180,()=>bar())}
    else{const lf=leaf('left',j,-1);i=j;anim(lf,-180,0,()=>{fill(R,j);bar()})}
    [i+1,i+2,i-1].forEach(load)}
  if(still.matches){render()}}
pb.onclick=()=>go(-1);nb.onclick=()=>go(1);
let x0=null,y0=0;st.addEventListener('pointerdown',e=>{x0=e.clientX;y0=e.clientY});
st.addEventListener('pointerup',e=>{if(x0===null)return;const dx=e.clientX-x0,dy=e.clientY-y0;x0=null;
  if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)){go(dx<0?1:-1);return}
  if(Math.abs(dx)<8&&Math.abs(dy)<8){const p=e.target.closest('[data-k]');if(p&&p.dataset.zoom)zoom(p.dataset.zoom,p.alt)}});
st.addEventListener('pointercancel',()=>{x0=null});
function zoom(src,alt){ZI.onload=()=>{Z.scrollLeft=(Z.scrollWidth-Z.clientWidth)/2};ZI.src=src;ZI.alt=alt||'';Z.hidden=false;Z.scrollTop=0;document.body.style.overflow='hidden';ZC.focus()}
function unzoom(){Z.hidden=true;ZI.removeAttribute('src');document.body.style.overflow=''}
ZC.onclick=unzoom;
addEventListener('keydown',e=>{if(!Z.hidden){if(e.key==='Escape')unzoom();return}
  if(e.key==='ArrowRight')go(1);else if(e.key==='ArrowLeft')go(-1)});
mq.addEventListener('change',()=>{const p=page();sp=mq.matches;i=sp?Math.floor((p+1)/2):p;render()});
function fromHash(){const h=/p=(\d+)/.exec(location.hash);if(h){const p=Math.min(N,Math.max(1,+h[1]))-1;i=sp?Math.floor((p+1)/2):p}}
addEventListener('hashchange',()=>{fromHash();render();st.scrollIntoView({block:'center'})});fromHash();render()})();
"""


def mixbook_path(lang):
    return "/mixbook/" if lang == "en" else f"/{lang}/mixbook/"


def ny_path(lang):
    return mixbook_path(lang) + "new-year/"


def cover_html(kind, lang):
    if kind == "cover":
        return ('<div class="pg pg-cover" role="img" aria-label="Mixbook — Special Edition 2026 — HWS × Darkside Indonesia">'
                '<div><div class="t1">MIXBOOK</div><div class="t2">SPECIAL EDITION · 2026</div></div>'
                '<div class="mk">HWS<i>x</i>DARKSIDE<small>INDONESIA</small></div></div>')
    return ('<div class="pg pg-cover">'
            '<div class="mk">HWS<i>x</i>DARKSIDE<small>INDONESIA</small></div>'
            '<div class="ln"><b>Kuta</b> · Jl. Pantai Kuta<br><a href="https://wa.me/6282314750131">WhatsApp +62 823-1475-0131</a><br>'
            '<b>Seminyak</b> · Jl. Camplung Tanduk<br><a href="https://wa.me/6282314750132">WhatsApp +62 823-1475-0132</a><br>'
            '15:00 – 03:00</div>'
            '<div class="ln">@hookahwelcomeshisha · @hws_seminyak</div></div>')


def build_page(lang, book="main"):
    import json
    m = dict(MB[lang])
    ny = NY[lang]
    if book == "ny":
        m.update(title=ny["title"], desc=ny["desc"])
        page_list, img_dir, path_fn, h1, og = NY_PAGES, "/mixbook/ny", ny_path, ny["h1"], "/mixbook/ny/03-z.webp"
    else:
        page_list, img_dir, path_fn, h1, og = PAGES, "/mixbook/p", mixbook_path, "Mixbook", "/mixbook/p/02-z.webp"
    pages = []
    for idx, p in enumerate(page_list, start=1):
        if p in ("cover", "back"):
            pages.append(cover_html(p, lang))
        else:
            alt = f'{h1} HWS x Darkside — {m["page"]} {idx}'
            pages.append(f'<img class="pg" data-src="{img_dir}/{p}.webp" data-zoom="{img_dir}/{p}-z.webp" '
                         f'alt="{esc(alt)}" width="1000" height="1414" decoding="async" draggable="false">')
    ld = {"@context": "https://schema.org", "@type": "WebPage", "inLanguage": HREFLANG[lang],
          "name": m["title"], "description": m["desc"], "url": SITE + path_fn(lang),
          "about": {"@type": "BarOrPub", "name": "HWS & Darkside Lounge Bar", "url": SITE + "/"}}
    extra = (f"<style>{CSS}</style>" +
             '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>")
    h = head(lang, m["title"], m["desc"], path_fn(lang), path_fn, "website", og, extra)
    if book == "ny":
        switch = f'<a class="mb-switch" href="{mixbook_path(lang)}">{esc(ny["to_main"])}</a>'
    else:
        switch = f'<a class="mb-switch" href="{ny_path(lang)}">{esc(ny["to_ny"])}</a>'
    body = (nav(lang, path_fn) +
            f'<div class="txt"><h1>{esc(h1)}</h1><p class="lead">{esc(m["desc"])}</p><p>{switch}</p></div>'
            f'<div class="mb" dir="ltr"><div class="mb-stage" id="mbStage" tabindex="0" aria-label="{esc(h1)}">'
            f'<div class="mb-slot mb-l"></div><div class="mb-slot mb-r"></div></div>'
            f'<div class="mb-bar"><button class="mb-btn" id="mbPrev" type="button" aria-label="{esc(m["prev"])}">‹</button>'
            f'<span id="mbCount" aria-live="polite">1 / {len(page_list)}</span>'
            f'<button class="mb-btn" id="mbNext" type="button" aria-label="{esc(m["next"])}">›</button></div>'
            f'<p class="mb-hint">{esc(m["hint"])}</p></div>'
            f'<div class="mb-pages" hidden>{"".join(pages)}</div>'
            f'<div class="mb-zoom" id="mbZoom" hidden><button class="mb-close" id="mbClose" type="button" aria-label="{esc(m["close"])}">×</button><img id="mbZimg" alt=""></div>'
            f'<div class="txt"><p>{esc(m["order"])}</p>' + extra_list(lang, book) +
            (f'<p class="credit">{esc(m["credit"])} · <a href="{DARKSIDE_URL}" rel="noopener">darkside.id</a></p>' if book == "main" else "")
            + f"<p>{switch}</p>" + cta_html(lang, "both") + "</div>" +
            f"<script>{JS}</script>" + footer(lang))
    return h + body


def extra_list(lang, book):
    if book != "ny":
        return ""
    items = "".join(
        f'<li><a href="#p={pg}"><span class="n">{n}</span>{esc(name)}</a>'
        f'<small dir="ltr">{esc(ed)} · {esc(fl)}</small></li>' for n, name, ed, fl, pg in NY_MIXES)
    return f'<h2>{esc(NY[lang]["mixes"])}</h2><ul class="mixes">{items}</ul>'


def sitemap_update():
    from build_journal import sitemap_block
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    blocks = re.findall(r"  <url>.*?</url>", sm, flags=re.S)
    keep = [b for b in blocks if "/mixbook/" not in re.search(r"<loc>(.*?)</loc>", b).group(1)]
    from datetime import date
    today = date.today().isoformat()
    add = [sitemap_block(mixbook_path(l), today, mixbook_path) for l in LANGS]
    add += [sitemap_block(ny_path(l), today, ny_path) for l in LANGS]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(keep + add) + "\n</urlset>\n", encoding="utf-8")


def main():
    for p in PAGES:
        if p not in ("cover", "back"):
            for suf in ("", "-z"):
                if not (ROOT / "mixbook" / "p" / f"{p}{suf}.webp").exists():
                    sys.exit(f"missing mixbook/p/{p}{suf}.webp")
    for p in NY_PAGES:
        for suf in ("", "-z"):
            if not (ROOT / "mixbook" / "ny" / f"{p}{suf}.webp").exists():
                sys.exit(f"missing mixbook/ny/{p}{suf}.webp")
    for lang in LANGS:
        for book, fn in (("main", mixbook_path), ("ny", ny_path)):
            out = ROOT / fn(lang).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(build_page(lang, book), encoding="utf-8")
    sitemap_update()
    print(f"OK: 2 books x {len(LANGS)} languages ({len(PAGES)} + {len(NY_PAGES)} pages), sitemap updated")


if __name__ == "__main__":
    main()
