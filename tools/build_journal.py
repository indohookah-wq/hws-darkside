#!/usr/bin/env python3
"""Build the static journal of hws-darkside.com.

Source:  content/journal/<slug>.json  (one file per article, all 7 languages)
Output:  journal/<slug>/index.html            (English)
         <lang>/journal/<slug>/index.html     (id, ru, fr, zh, ja, ar)
         journal/index.html, <lang>/journal/index.html  (article lists)
         sitemap.xml  (non-journal entries are kept as they are)

Run from the repository root:  python3 tools/build_journal.py
Use --check to validate the sources without writing anything.
The script exits with an error if an article breaks the content rules.
"""
import hashlib
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "journal"
SITE = "https://hws-darkside.com"
LANGS = ["en", "id", "ru", "fr", "zh", "ja", "ar"]
HREFLANG = {"en": "en", "id": "id", "ru": "ru", "fr": "fr", "zh": "zh-Hans", "ja": "ja", "ar": "ar", "hi": "hi"}
MENU_LANGS = LANGS + ["hi"]  # Hindi (Alex, 24.12.2026): menus, main page and booking; articles, FAQ and Mixbooks have none, links go to English
LANG_NAME = {"en": "English", "id": "Indonesia", "ru": "Русский", "fr": "Français",
             "zh": "中文", "ja": "日本語", "ar": "العربية", "hi": "हिन्दी"}
WA = {"kuta": "6282314750131", "seminyak": "6282314750132"}
MAPS = {"kuta": "https://maps.app.goo.gl/wMHHKimAWkpjFYsK8",
        "seminyak": "https://maps.app.goo.gl/yQwFXuYr5A3mQApJ8"}
RATING_FALLBACK = {"kr": 5.0, "kn": 720, "sr": 5.0, "sn": 113}  # checked 2026-12-23
FEED = ("https://docs.google.com/spreadsheets/d/14xKAC-mwm7hGK6xHhiOYPaM-dvj7wt6Q0fnoMYiSXjU"
        "/gviz/tq?tqx=out:csv&headers=1&range=E1:F6")

UI = {
    "en": dict(journal="Journal", h1="Notes from the island",
               lead="Guides and stories from HWS & Darkside, two shisha lounges in Kuta and Seminyak, Bali. Open every day from 15:00 to 03:00.",
               published="Published", updated="Updated", min="min read", faq="Quick answers",
               book="Book a table", book_text="Message the lounge on WhatsApp. Open every day from 15:00 to 03:00.",
               home="Main page", all="All articles", faqlink="FAQ", read="Read", more="Read also",
               venue={"kuta": "Kuta", "seminyak": "Seminyak", "both": "Kuta & Seminyak"}),
    "id": dict(journal="Jurnal", h1="Catatan dari pulau",
               lead="Panduan dan cerita dari HWS & Darkside, dua shisha lounge di Kuta dan Seminyak, Bali. Buka setiap hari pukul 15.00–03.00.",
               published="Terbit", updated="Diperbarui", min="menit baca", faq="Jawaban singkat",
               book="Pesan meja", book_text="Kirim pesan ke lounge lewat WhatsApp. Buka setiap hari pukul 15.00–03.00.",
               home="Halaman utama", all="Semua artikel", faqlink="FAQ", read="Baca", more="Baca juga",
               venue={"kuta": "Kuta", "seminyak": "Seminyak", "both": "Kuta & Seminyak"}),
    "hi": dict(home="मुख्य पेज", all="सभी लेख (English)", faqlink="सवाल-जवाब (English)", book="मेज़ बुक करें",  # menu pages only
               venue={"kuta": "कुटा", "seminyak": "सेमिन्याक", "both": "कुटा और सेमिन्याक"}),
    "ru": dict(journal="Журнал", h1="Заметки с острова",
               lead="Гиды и истории от HWS & Darkside, двух кальянных лаунжей на Бали, в Куте и Семиньяке. Открыты каждый день с 15:00 до 03:00.",
               published="Опубликовано", updated="Обновлено", min="мин чтения", faq="Коротко о главном",
               book="Забронировать стол", book_text="Напишите лаунжу в WhatsApp. Открыты каждый день с 15:00 до 03:00.",
               home="На главную", all="Все статьи", faqlink="Вопросы", read="Читать", more="Читайте также",
               venue={"kuta": "Кута", "seminyak": "Семиньяк", "both": "Кута и Семиньяк"}),
    "fr": dict(journal="Journal", h1="Notes de l'île",
               lead="Guides et récits de HWS & Darkside, deux lounges à chicha à Kuta et Seminyak, Bali. Ouverts tous les jours de 15 h à 3 h.",
               published="Publié le", updated="Mis à jour le", min="min de lecture", faq="Réponses rapides",
               book="Réserver une table", book_text="Écrivez au lounge sur WhatsApp. Ouvert tous les jours de 15 h à 3 h.",
               home="Accueil", all="Tous les articles", faqlink="FAQ", read="Lire", more="À lire aussi",
               venue={"kuta": "Kuta", "seminyak": "Seminyak", "both": "Kuta et Seminyak"}),
    "zh": dict(journal="手记", h1="来自岛上的手记",
               lead="HWS & Darkside 的指南与故事：巴厘岛库塔和水明漾的两家水烟酒廊，每天 15:00 至凌晨 03:00 营业。",
               published="发布于", updated="更新于", min="分钟阅读", faq="快速问答",
               book="预订座位", book_text="通过 WhatsApp 联系酒廊。每天 15:00 至凌晨 03:00 营业。",
               home="返回首页", all="全部文章", faqlink="常见问题", read="阅读", more="延伸阅读",
               venue={"kuta": "库塔", "seminyak": "水明漾", "both": "库塔与水明漾"}),
    "ja": dict(journal="ジャーナル", h1="島からのノート",
               lead="バリ島クタとスミニャックにある2軒のシーシャラウンジ、HWS & Darkside のガイドとストーリー。毎日15:00〜翌3:00営業。",
               published="公開日", updated="更新日", min="分で読めます", faq="よくある質問",
               book="席を予約", book_text="WhatsAppでラウンジにご連絡ください。毎日15:00〜翌3:00営業。",
               home="トップページ", all="記事一覧", faqlink="Q&A", read="読む", more="あわせて読みたい",
               venue={"kuta": "クタ", "seminyak": "スミニャック", "both": "クタ・スミニャック"}),
    "ar": dict(journal="المدونة", h1="ملاحظات من الجزيرة",
               lead="أدلة وقصص من HWS & Darkside، صالتا شيشة في كوتا وسيمينياك في بالي. مفتوحتان يوميًا من 15:00 حتى 03:00.",
               published="نُشر في", updated="حُدّث في", min="دقائق قراءة", faq="إجابات سريعة",
               book="احجز طاولة", book_text="راسل الصالة عبر واتساب. مفتوحة يوميًا من 15:00 حتى 03:00.",
               home="الصفحة الرئيسية", all="كل المقالات", faqlink="أسئلة", read="اقرأ", more="اقرأ أيضًا",
               venue={"kuta": "كوتا", "seminyak": "سيمينياك", "both": "كوتا وسيمينياك"}),
}

MONTHS = {
    "en": "January February March April May June July August September October November December".split(),
    "id": "Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember".split(),
    "ru": "января февраля марта апреля мая июня июля августа сентября октября ноября декабря".split(),
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(),
    "ar": "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split(),
}

# Content rules from the team (see the project memo). Any hit stops the build.
FORBIDDEN = [
    (r"\bVIP\b", "VIP is not mentioned on the site (only at private parties)"),
    (r"boarding[\s-]?pass|посадочн|tiket pesawat|carte d'embarquement|登机牌|搭乗券|بطاقة الصعود", "the boarding pass bonus was removed"),
    (r"\btax(es)?\b|\btaxe|\bTVA\b|service charge|frais de service|налог|сервисн\w* сбор|pajak|biaya layanan|服务费|税|サービス料|ضريبة|رسوم الخدمة", "do not mention taxes or service charge"),
    (r"get(ting)? drunk|wasted|hammered|напиться|напьёмся|напьемся|набухат|mabuk|se saouler|bourré|喝醉|酔っ払|سكران", "no calls to get drunk"),
    (r"\bfuck|\bshit\b|бля|хуй|пизд|ебан|сука", "no swearing"),
]
ALLOWED_PHONES = {"6282314750131", "6282314750132", "+6282314750131", "+6282314750132"}

CSS = """
:root{--bg:#0c0912;--panel:#16111f;--line:#2b2238;--text:#f1ecf7;--muted:#b3a8c4;--pink:#fff;--violet:rgba(255,255,255,.55);--cyan:#fff}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans","Noto Sans SC","Noto Sans JP","Noto Sans Arabic",Arial,sans-serif}
a{color:var(--cyan)}
.wrap{max-width:760px;margin:0 auto;padding:24px 16px 64px}
.top{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px 16px;font-size:14px}
.top a{color:var(--muted);text-decoration:none}
.top a:hover{color:var(--text)}
.brand{font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--text)!important}
.langs{display:flex;flex-wrap:wrap;gap:4px 12px}
.langs b{color:var(--text);font-weight:600}
.crumbs{margin:28px 0 0;font-size:14px;color:var(--muted)}
.crumbs a{color:var(--muted)}
h1{font-size:clamp(30px,7vw,44px);line-height:1.15;margin:10px 0 10px;background:linear-gradient(90deg,var(--pink),var(--violet));-webkit-background-clip:text;background-clip:text;color:transparent}
.meta{color:var(--muted);font-size:14px;margin:0 0 20px}
.lead{font-size:19px;color:#ddd5e8;margin:0 0 28px}
.hero{width:100%;height:auto;border-radius:16px;display:block;margin:8px 0 24px;aspect-ratio:16/9;object-fit:cover;background:var(--panel)}
h2{font-size:24px;line-height:1.3;margin:36px 0 10px}
p{margin:0 0 16px}
ul{margin:0 0 16px;padding-inline-start:22px}
li{margin:0 0 6px}
figure{margin:24px 0}
figure img{width:100%;height:auto;border-radius:14px;display:block;background:var(--panel)}
figure.poster img{max-width:420px;margin:0 auto}
figure.poster figcaption{text-align:center}
figcaption{color:var(--muted);font-size:14px;margin-top:8px}
blockquote{margin:24px 0;padding:16px 20px;border-inline-start:3px solid var(--pink);background:var(--panel);border-radius:12px}
blockquote p{margin:0 0 6px;font-style:italic}
blockquote cite{color:var(--muted);font-size:14px;font-style:normal}
.tip{background:linear-gradient(135deg,rgba(255,255,255,.1),rgba(255,255,255,.03));border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:24px 0}
dl.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:0 0 28px}
dl.facts div{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 14px}
dl.facts dt{color:var(--muted);font-size:13px}
dl.facts dd{margin:2px 0 0;font-weight:600}
details{background:var(--panel);border:1px solid var(--line);border-radius:14px;margin:0 0 10px;padding:0 18px}
details[open]{border-color:var(--violet)}
summary{cursor:pointer;list-style:none;padding-block:14px;padding-inline-end:28px;font-weight:600;position:relative}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;inset-inline-end:0;top:12px;font-size:22px;color:var(--pink)}
details[open] summary::after{content:"–"}
details p{color:#ddd5e8}
.cta{background:var(--panel);border:1px solid var(--violet);border-radius:18px;padding:20px;margin:36px 0}
.cta h2{margin:0 0 6px}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.btn{display:inline-block;padding:12px 18px;border-radius:999px;font-weight:700;text-decoration:none;font-size:15px}
.btn.wa{background:var(--pink);color:#160812}
.btn.map{border:1px solid var(--line);color:var(--text)}
.cards{display:grid;gap:16px;margin:28px 0}
.card{display:grid;grid-template-columns:140px 1fr;gap:16px;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:12px;text-decoration:none;color:var(--text)}
.card:hover{border-color:var(--violet)}
.card img{width:140px;height:100px;object-fit:cover;border-radius:10px;background:var(--bg)}
.card h2{font-size:19px;margin:2px 0 6px}
.card p{color:var(--muted);font-size:15px;margin:0 0 6px}
.card small{color:var(--muted)}
.card h3{font-size:19px;line-height:1.3;margin:2px 0 6px}
.more{margin-top:40px}
.about{border-top:1px solid var(--line);margin-top:36px;padding-top:18px;color:var(--muted);font-size:15px}
.about h2{font-size:18px;margin:0 0 8px;color:var(--text)}
.about p{margin:0 0 10px}
.about a{margin-inline-end:14px}
.more .cards{margin-top:12px}
@media (max-width:520px){.card{grid-template-columns:1fr}.card img{width:100%;height:160px}}
footer{border-top:1px solid var(--line);margin-top:40px;padding-top:20px;color:var(--muted);font-size:14px;display:flex;flex-wrap:wrap;gap:8px 18px}
footer a{color:var(--muted)}
"""

RATING_JS = (
    "<script>(()=>{const G=%s;fetch('%s',{cache:'no-store'}).then(r=>r.ok?r.text():Promise.reject()).then(t=>{const m={};"
    "t.split(/\\r?\\n/).forEach(l=>{const c=(l.match(/\"((?:[^\"]|\"\")*)\"|[^,]+/g)||[]).map(x=>x.replace(/^\"|\"$/g,'').trim());if(c.length>1)m[c[0]]=c[1]});"
    "const rt=v=>parseFloat(String(v||'').replace(',','.')),ct=v=>parseInt(String(v||'').replace(/\\D/g,''),10);"
    "const kr=rt(m.kuta_rating),kn=ct(m.kuta_reviews),sr=rt(m.seminyak_rating),sn=ct(m.seminyak_reviews);"
    "if(kr>=1&&kr<=5&&kn>0){G.kr=kr;G.kn=kn}if(sr>=1&&sr<=5&&sn>0){G.sr=sr;G.sn=sn}"
    "const tn=G.kn+G.sn,tr=Math.round((G.kr*G.kn+G.sr*G.sn)/tn*10)/10,v={kr:G.kr.toFixed(1),sr:G.sr.toFixed(1),tr:tr.toFixed(1),kn:G.kn,sn:G.sn,tn:tn};"
    "document.querySelectorAll('[data-g]').forEach(e=>{if(v[e.dataset.g]!==undefined)e.textContent=v[e.dataset.g]})}).catch(()=>{})})();</script>"
)


def esc(s):
    return html.escape(str(s), quote=True)


def alive(doc):
    """Pages with the hookah, tea or sunset picture get the script that brings it to life (alive/journal.js)."""
    if not re.search(r'<img[^>]+/photos/j-(?:hookah|tea|night)', doc):
        return doc
    v = hashlib.md5((ROOT / "alive" / "journal.js").read_bytes()).hexdigest()[:8]
    return doc.replace("</body>", f'<script src="/alive/journal.js?v={v}" defer></script>\n</body>')


def page_path(lang, slug=None):
    base = "/" if lang in ("en", "hi") else f"/{lang}/"
    return base + "journal/" + (f"{slug}/" if slug else "")


def home_path(lang):
    return "/" if lang == "en" else f"/{lang}/"


def faq_path(lang):
    return "/faq/" if lang in ("en", "hi") else f"/{lang}/faq/"


def fmt_date(lang, iso):
    y, m, d = (int(x) for x in iso.split("-"))
    if lang in ("zh", "ja"):
        return f"{y}年{m}月{d}日"
    mon = MONTHS[lang][m - 1]
    if lang == "en":
        return f"{d} {mon} {y}"
    return f"{d} {mon} {y}"


def rating_tokens(s):
    tn = RATING_FALLBACK["kn"] + RATING_FALLBACK["sn"]
    tr = round((RATING_FALLBACK["kr"] * RATING_FALLBACK["kn"] + RATING_FALLBACK["sr"] * RATING_FALLBACK["sn"]) / tn, 1)
    vals = {"kr": f'{RATING_FALLBACK["kr"]:.1f}', "sr": f'{RATING_FALLBACK["sr"]:.1f}', "tr": f"{tr:.1f}",
            "kn": str(RATING_FALLBACK["kn"]), "sn": str(RATING_FALLBACK["sn"]), "tn": str(tn)}

    def rep(m):
        k = m.group(1)
        if k in ("ks", "ss", "ts"):
            return "★"
        return f'<span data-g="{k}">{vals[k]}</span>'
    return re.sub(r"\{(kr|kn|sr|sn|tr|tn|ks|ss|ts)\}", rep, s)


def venues(v):
    return ["kuta", "seminyak"] if v == "both" else [v]


# Booking box (Alex, 18.12.2026): Kuta opens the interactive hall plan (/book/kuta/),
# Seminyak opens its own table plan (/book/seminyak/, 20.12.2026).
BOOK_CTA = {
    "en": dict(kt='Tap your table on the hall plan and send the booking on WhatsApp. Open every day from 15:00 to 03:00.', st='Tap your table on the plan of the hall or terrace and send the booking on WhatsApp. Open every day from 15:00 to 03:00.',
               plan="Choose your table · {}", sem="Book a table · {}",
               text="Kuta and Seminyak: tap your table on the plan and send the booking on WhatsApp. Open every day from 15:00 to 03:00."),
    "id": dict(kt='Pilih meja di denah ruangan dan kirim reservasi lewat WhatsApp. Buka setiap hari pukul 15.00–03.00.', st='Pilih meja di denah ruangan atau teras dan kirim reservasi lewat WhatsApp. Buka setiap hari pukul 15.00–03.00.',
               plan="Pilih meja · {}", sem="Pesan meja · {}",
               text="Kuta dan Seminyak: pilih meja langsung di denah dan kirim reservasi lewat WhatsApp. Buka setiap hari pukul 15.00–03.00."),
    "hi": dict(kt="हॉल के नक्शे पर अपनी मेज़ चुनें और WhatsApp पर बुकिंग भेजें। हर दिन 15:00 से 03:00 तक खुला।", st="हॉल या टैरेस के नक्शे पर अपनी मेज़ चुनें और WhatsApp पर बुकिंग भेजें। हर दिन 15:00 से 03:00 तक खुला।",
               plan="नक्शे पर मेज़ चुनें · {}", sem="बुक करें · {}", text=""),
    "ru": dict(kt='Выберите стол на схеме зала и отправьте бронь в WhatsApp. Открыты каждый день с 15:00 до 03:00.', st='Выберите стол на схеме зала или террасы и отправьте бронь в WhatsApp. Открыты каждый день с 15:00 до 03:00.',
               plan="Выбрать стол на схеме · {}", sem="Забронировать · {}",
               text="Кута и Семиньяк: выберите стол прямо на схеме и отправьте бронь в WhatsApp. Открыты каждый день с 15:00 до 03:00."),
    "fr": dict(kt='Choisissez votre table sur le plan de la salle et envoyez la réservation sur WhatsApp. Ouvert tous les jours de 15 h à 3 h.', st='Choisissez votre table sur le plan de la salle ou de la terrasse et envoyez la réservation sur WhatsApp. Ouvert tous les jours de 15 h à 3 h.',
               plan="Choisir sa table · {}", sem="Réserver · {}",
               text="Kuta et Seminyak : choisissez votre table sur le plan et envoyez la réservation sur WhatsApp. Ouvert tous les jours de 15 h à 3 h."),
    "zh": dict(kt='在大厅平面图上选好桌子，通过 WhatsApp 发送预订。每天 15:00 至凌晨 03:00 营业。', st='在大厅或露台平面图上选好桌子，通过 WhatsApp 发送预订。每天 15:00 至凌晨 03:00 营业。',
               plan="在平面图上选座 · {}", sem="预订 · {}",
               text="库塔和水明漾：直接在平面图上选桌，通过 WhatsApp 发送预订。每天 15:00 至凌晨 03:00 营业。"),
    "ja": dict(kt='ホールの見取り図で席を選び、WhatsAppで予約を送信。毎日15:00〜翌3:00営業。', st='店内またはテラスの見取り図で席を選び、WhatsAppで予約を送信。毎日15:00〜翌3:00営業。',
               plan="見取り図で席を選ぶ · {}", sem="予約する · {}",
               text="クタもスミニャックも、見取り図から席を選んでWhatsAppで予約を送信。毎日15:00〜翌3:00営業。"),
    "ar": dict(kt='اختر طاولتك على مخطط القاعة وأرسل الحجز عبر واتساب. مفتوحة يوميًا من 15:00 حتى 03:00.', st='اختر طاولتك على مخطط القاعة أو التراس وأرسل الحجز عبر واتساب. مفتوحة يوميًا من 15:00 حتى 03:00.',
               plan="اختر طاولتك على المخطط · {}", sem="احجز · {}",
               text="كوتا وسيمينياك: اختر طاولتك مباشرة على المخطط وأرسل الحجز عبر واتساب. مفتوحة يوميًا من 15:00 حتى 03:00."),
}


def cta_html(lang, venue, title=None, text=None):
    u = UI[lang]
    b = BOOK_CTA[lang]
    pre = "" if lang == "en" else f"/{lang}"
    btns = []
    for v in venues(venue):
        name = u["venue"][v]
        if v == "kuta":
            btns.append(f'<a class="btn wa" href="{pre}/book/kuta/">{esc(b["plan"].format(name))}</a>')
        else:
            btns.append(f'<a class="btn wa" href="{pre}/book/seminyak/">{esc(b["plan"].format(name))}</a>')
        btns.append(f'<a class="btn map" href="{MAPS[v]}" rel="noopener">Google Maps · {esc(name)}</a>')
    default = b["text"] if venue == "both" else b["kt"] if venue == "kuta" else b["st"]
    return (f'<aside class="cta"><h2>{esc(title or u["book"])}</h2><p>{text or esc(default)}</p>'
            f'<div class="btns">{"".join(btns)}</div></aside>')


def render_body(lang, art, has_rating):
    u = UI[lang]
    out = []
    cta_done = False
    for b in art["body"]:
        kind = b[0]
        if kind == "h":
            out.append(f"<h2>{b[1]}</h2>")
        elif kind == "p":
            out.append(f"<p>{b[1]}</p>")
        elif kind == "list":
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>")
        elif kind == "tip":
            out.append(f'<div class="tip">{b[1]}</div>')
        elif kind == "quote":
            who = f"<cite>— {esc(b[2])}</cite>" if len(b) > 2 and b[2] else ""
            out.append(f"<blockquote><p>{esc(b[1])}</p>{who}</blockquote>")
        elif kind == "facts":
            rows = "".join(f"<div><dt>{esc(k)}</dt><dd>{v}</dd></div>" for k, v in b[1])
            out.append(f'<dl class="facts">{rows}</dl>')
        elif kind == "img":
            cap = f"<figcaption>{esc(b[2])}</figcaption>" if len(b) > 2 and b[2] else ""
            alt = esc(b[2]) if len(b) > 2 else ""
            cls = ' class="poster"' if len(b) > 3 and b[3] == "poster" else ""
            out.append(f'<figure{cls}><img src="/photos/{esc(b[1])}.webp" alt="{alt}" loading="lazy" decoding="async">{cap}</figure>')
        elif kind == "faq":
            items = "".join(f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in b[1])
            out.append(f'<h2>{esc(u["faq"])}</h2>{items}')
        elif kind == "cta":
            out.append(cta_html(lang, art["_venue"], b[1], esc(b[2]) if len(b) > 2 else None))
            cta_done = True
        else:
            raise ValueError(f"unknown block type {kind!r}")
    if not cta_done:
        out.append(cta_html(lang, art["_venue"]))
    s = "\n".join(out)
    return rating_tokens(s)


def lang_links(lang, path_fn, langs=LANGS):
    parts = []
    for l in langs:
        if l == lang:
            parts.append(f"<b>{LANG_NAME[l]}</b>")
        else:
            parts.append(f'<a href="{path_fn(l)}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}">{LANG_NAME[l]}</a>')
    return "".join(parts)


GA_ID = "G-P05WQGTK9D"  # Google Analytics 4, stream «HWS site» (Alex, 19.12.2026)
GA_HEAD = """<script>/* Google Analytics 4 (Alex, 19.12.2026): runs only on hws-darkside.com; hwsTrack(name, params) sends an event */
(function(){var I='""" + GA_ID + """';window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
window.hwsTrack=function(n,p){try{gtag('event',n,p||{})}catch(e){}};
if(!/(^|\\.)hws-darkside\\.com$/.test(location.hostname))return;
gtag('js',new Date());gtag('config',I);
var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+I;document.head.appendChild(s)})();</script>"""


def head(lang, title, desc, canon_path, alt_fn, og_type, image, extra="", langs=LANGS):
    alts = "\n".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{SITE}{alt_fn(l)}">' for l in langs)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}{alt_fn("en")}">'
    d = ' dir="rtl"' if lang == "ar" else ""
    return f"""<!DOCTYPE html>
<html lang="{HREFLANG[lang]}"{d}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{canon_path}">
{alts}
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="HWS &amp; Darkside">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE}{canon_path}">
<meta property="og:image" content="{SITE}{image}">
<meta name="theme-color" content="#0c0912">
{GA_HEAD}
<style>{CSS}</style>
<link rel="stylesheet" href="/brand/logo.css?v=10"><script src="/brand/top.js?v=1" defer></script>
{extra}
</head>
<body>
<div class="wrap">
"""


def nav(lang, path_fn, langs=LANGS):
    return (f'<nav class="top"><a class="brand" href="{home_path(lang)}" dir="ltr" aria-label="HWS x Darkside"><i class="nr" aria-hidden="true"></i><img src="/brand/hws-x-darkside.svg" width="1235" height="230" alt=""></a>'
            f'<span class="langs">{lang_links(lang, path_fn, langs)}</span></nav>')


def footer(lang):
    u = UI[lang]
    return (f'<footer><a href="{home_path(lang)}">{esc(u["home"])}</a><a href="{page_path(lang)}">{esc(u["all"])}</a>'
            f'<a href="{faq_path(lang)}">{esc(u["faqlink"])}</a><span dir="ltr">15:00–03:00</span></footer>\n</div>\n</body>\n</html>\n')


def reading_minutes(art_en):
    text = " ".join(json.dumps(b, ensure_ascii=False) for b in art_en["body"]) + art_en.get("lead", "")
    words = len(re.sub(r"<[^>]+>", " ", text).split())
    return max(3, round(words / 180))


ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "HWS & Darkside Lounge Bar",
       "alternateName": ["HWS", "HWS Bali", "HWS Darkside"], "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/brand/logo-512.png", "width": 512, "height": 512}}


# Brand box under every article (Alex, 23.12.2026: we must be found by «HWS»): the name, both addresses, hours.
ABOUT = {
    "en": ("About HWS & Darkside", "<b>HWS & Darkside</b> is two shisha and hookah lounges in Bali: HWS & Darkside Kuta on Jl. Pantai Kuta, a short walk from Kuta Beach, and HWS & Darkside Seminyak on Jl. Camplung Tanduk. Darkside tobacco, cocktails and food; open every day from 15:00 to 03:00.", "Menu"),
    "id": ("Tentang HWS & Darkside", "<b>HWS & Darkside</b> adalah dua lounge shisha di Bali: HWS & Darkside Kuta di Jl. Pantai Kuta, cukup jalan kaki dari Pantai Kuta, dan HWS & Darkside Seminyak di Jl. Camplung Tanduk. Tembakau Darkside, cocktail, dan makanan; buka setiap hari pukul 15.00–03.00.", "Menu"),
    "ru": ("О HWS & Darkside", "<b>HWS & Darkside</b> — две кальянные на Бали: HWS & Darkside Kuta на Jl. Pantai Kuta, в нескольких минутах пешком от пляжа Кута, и HWS & Darkside Seminyak на Jl. Camplung Tanduk. Табак Darkside, коктейли и кухня; открыты каждый день с 15:00 до 03:00.", "Меню"),
    "fr": ("À propos de HWS & Darkside", "<b>HWS & Darkside</b>, ce sont deux lounges à chicha à Bali : HWS & Darkside Kuta, Jl. Pantai Kuta, à quelques minutes à pied de la plage de Kuta, et HWS & Darkside Seminyak, Jl. Camplung Tanduk. Tabac Darkside, cocktails et cuisine ; ouverts tous les jours de 15 h à 3 h.", "Menu"),
    "zh": ("关于 HWS & Darkside", "<b>HWS & Darkside</b> 是巴厘岛的两家水烟酒廊：位于 Jl. Pantai Kuta、步行即可到库塔海滩的 HWS & Darkside Kuta，以及位于 Jl. Camplung Tanduk 的 HWS & Darkside Seminyak。Darkside 烟草、鸡尾酒和餐食；每天 15:00 至凌晨 03:00 营业。", "菜单"),
    "ja": ("HWS & Darkside について", "<b>HWS & Darkside</b> は、バリ島にある2軒のシーシャラウンジです。クタビーチから歩いてすぐの Jl. Pantai Kuta にある HWS & Darkside Kuta と、Jl. Camplung Tanduk にある HWS & Darkside Seminyak。Darkside のタバコ、カクテル、フード。毎日15:00〜翌3:00営業。", "メニュー"),
    "ar": ("عن HWS & Darkside", "<b>HWS & Darkside</b> صالتا شيشة في بالي: HWS & Darkside Kuta في Jl. Pantai Kuta على بُعد دقائق سيرًا من شاطئ كوتا، و HWS & Darkside Seminyak في Jl. Camplung Tanduk. تبغ Darkside وكوكتيلات وطعام؛ مفتوحتان يوميًا من ⁦15:00⁩ حتى ⁦03:00⁩.", "القائمة"),
}


def about_html(lang):
    u = UI[lang]
    title, text, menu = ABOUT[lang]
    pre = "" if lang == "en" else f"/{lang}"
    links = (f'<a href="{home_path(lang)}">{esc(u["home"])}</a>'
             f'<a href="{pre}/menu/kuta/">{esc(menu)} · {esc(u["venue"]["kuta"])}</a>'
             f'<a href="{pre}/menu/seminyak/">{esc(menu)} · {esc(u["venue"]["seminyak"])}</a>')
    text = text.replace("&", "&amp;").replace("<b>HWS &amp; Darkside</b>", "<b>HWS &amp; Darkside</b>")
    return f'<section class="about"><h2>{esc(title)}</h2><p>{text}</p><p>{links}</p></section>'


def related(a, articles, n=3):
    """Up to n other articles for «Read also»: same lounge (or both) first, newest first."""
    others = [x for x in articles if x["slug"] != a["slug"]]
    others.sort(key=lambda x: (x["date"], x["slug"]), reverse=True)
    def fits(x):
        return a["venue"] == "both" or x["venue"] in (a["venue"], "both")
    picked = [x for x in others if fits(x)][:n]
    picked += [x for x in others if x not in picked][: n - len(picked)]
    return picked


def related_html(lang, a, articles):
    u = UI[lang]
    cards = []
    for x in related(a, articles):
        art = x["i18n"][lang]
        pic = x.get("card") or x.get("image")
        img = f'<img src="/photos/{pic}.webp" alt="" loading="lazy" decoding="async">' if pic else ""
        cards.append(f'<a class="card" href="{page_path(lang, x["slug"])}">{img}<div><h3>{esc(art["title"])}</h3>'
                     f'<p>{esc(art["description"])}</p><small>{fmt_date(lang, x["date"])} · {u["venue"][x["venue"]]}</small></div></a>')
    if not cards:
        return ""
    return f'<section class="more"><h2>{esc(u["more"])}</h2><div class="cards">{"".join(cards)}</div></section>'


def build_article(a, articles=()):
    slug = a["slug"]
    mins = a.get("minutes") or reading_minutes(a["i18n"]["en"])
    pages = {}
    for lang in LANGS:
        art = dict(a["i18n"][lang])
        art["_venue"] = a["venue"]
        u = UI[lang]
        image = f'/photos/{a["image"]}.webp' if a.get("image") else "/photos/og.jpg"
        has_rating = bool(re.search(r"\{(kr|kn|sr|sn|tr|tn|ks|ss|ts)\}", json.dumps(art, ensure_ascii=False)))
        ld = {
            "@context": "https://schema.org", "@type": "BlogPosting", "inLanguage": HREFLANG[lang],
            "headline": art["title"], "description": art["description"],
            "datePublished": a["date"], "dateModified": a.get("updated", a["date"]),
            "image": SITE + image, "url": SITE + page_path(lang, slug),
            "mainEntityOfPage": SITE + page_path(lang, slug),
            "author": ORG, "publisher": ORG,
            "isPartOf": {"@type": "WebSite", "@id": SITE + "/#website", "name": "HWS & Darkside", "url": SITE + "/"},
            "about": [{"@type": "BarOrPub", "@id": f"{SITE}/#{v}",
                       "name": f"HWS & Darkside Lounge Bar {v.capitalize()}"} for v in venues(a["venue"])],
        }
        crumbs_ld = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "HWS & Darkside", "item": SITE + home_path(lang)},
            {"@type": "ListItem", "position": 2, "name": u["journal"], "item": SITE + page_path(lang)},
            {"@type": "ListItem", "position": 3, "name": art["title"], "item": SITE + page_path(lang, slug)}]}
        del ld["@context"]
        graph = {"@context": "https://schema.org", "@graph": [ld, crumbs_ld]}
        extra = '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False) + "</script>"
        if has_rating:
            extra += RATING_JS % (json.dumps(RATING_FALLBACK), FEED)
        h = head(lang, f'{art["title"]} — HWS & Darkside', art["description"], page_path(lang, slug),
                 lambda l: page_path(l, slug), "article", image, extra)
        meta = f'<time datetime="{a["date"]}">{u["published"]} {fmt_date(lang, a["date"])}</time>'
        if a.get("updated") and a["updated"] != a["date"]:
            meta += f' · {u["updated"]} {fmt_date(lang, a["updated"])}'
        meta += f' · {mins} {u["min"]} · {u["venue"][a["venue"]]}'
        hero = ""
        if a.get("image"):
            hero = f'<img class="hero" src="{image}" alt="{esc(art.get("image_alt", art["title"]))}" width="1280" height="720" decoding="async">'
        body = render_body(lang, art, has_rating)
        lead = f'<p class="lead">{art["lead"]}</p>' if art.get("lead") else ""
        doc = (h + nav(lang, lambda l: page_path(l, slug)) +
               f'<p class="crumbs"><a href="{home_path(lang)}">HWS &amp; Darkside</a> › <a href="{page_path(lang)}">{esc(u["journal"])}</a></p>'
               f'<article><h1>{esc(art["title"])}</h1><p class="meta">{meta}</p>{hero}{lead}\n{body}\n</article>\n' +
               about_html(lang) + "\n" + related_html(lang, a, articles) + "\n" +
               footer(lang))
        pages[lang] = doc
    return pages


def build_index(articles):
    pages = {}
    for lang in LANGS:
        u = UI[lang]
        cards = []
        for a in articles:
            art = a["i18n"][lang]
            img = f'<img src="/photos/{a.get("card") or a.get("image")}.webp" alt="" loading="lazy" decoding="async">' if (a.get("card") or a.get("image")) else ""
            cards.append(
                f'<a class="card" href="{page_path(lang, a["slug"])}">{img}<div><h2>{esc(art["title"])}</h2>'
                f'<p>{esc(art["description"])}</p><small>{fmt_date(lang, a["date"])} · {u["venue"][a["venue"]]}</small></div></a>')
        items = [{"@type": "ListItem", "position": i + 1, "url": SITE + page_path(lang, a["slug"])} for i, a in enumerate(articles)]
        ld = {"@context": "https://schema.org", "@type": "Blog", "inLanguage": HREFLANG[lang],
              "name": f'{u["journal"]} — HWS & Darkside', "url": SITE + page_path(lang),
              "blogPost": [{"@type": "BlogPosting", "headline": a["i18n"][lang]["title"],
                            "url": SITE + page_path(lang, a["slug"]), "datePublished": a["date"]} for a in articles]}
        extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
        h = head(lang, f'{u["journal"]} — HWS & Darkside Lounge Bar, Bali', u["lead"], page_path(lang),
                 page_path, "website", "/photos/og.jpg", extra)
        doc = (h + nav(lang, page_path) +
               f'<h1>{esc(u["h1"])}</h1><p class="lead">{esc(u["lead"])}</p>'
               f'<div class="cards">{"".join(cards)}</div>' + cta_html(lang, "both") + footer(lang))
        pages[lang] = doc
    return pages


def sitemap_block(loc, lastmod, alt_fn, langs=LANGS):
    links = "\n".join(f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{SITE}{alt_fn(l)}"/>' for l in langs)
    links += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{alt_fn("en")}"/>'
    return f"  <url><loc>{SITE}{loc}</loc><lastmod>{lastmod}</lastmod>\n{links}\n  </url>"


def build_sitemap(articles):
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    blocks = re.findall(r"  <url>.*?</url>", sm, flags=re.S)
    keep = [b for b in blocks if "/journal/" not in re.search(r"<loc>(.*?)</loc>", b).group(1)]
    newest = max(a.get("updated", a["date"]) for a in articles)
    add = [sitemap_block(page_path(l), newest, page_path) for l in LANGS]
    for a in articles:
        lm = a.get("updated", a["date"])
        add += [sitemap_block(page_path(l, a["slug"]), lm, lambda x, s=a["slug"]: page_path(x, s)) for l in LANGS]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(keep + add) + "\n</urlset>\n")


def validate(a, path):
    errs = []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.get("slug", "")):
        errs.append("slug must be lowercase latin words joined by hyphens")
    if path.stem != a.get("slug"):
        errs.append(f"file name must be {a.get('slug')}.json")
    try:
        date.fromisoformat(a.get("date", ""))
        if a.get("updated"):
            date.fromisoformat(a["updated"])
    except ValueError:
        errs.append("date/updated must be YYYY-MM-DD")
    if a.get("venue") not in ("kuta", "seminyak", "both"):
        errs.append("venue must be kuta, seminyak or both")
    for key in ("image", "card"):
        if a.get(key) and not (ROOT / "photos" / f"{a[key]}.webp").exists():
            errs.append(f"{key}: /photos/{a[key]}.webp does not exist")
    for lang in LANGS:
        art = a.get("i18n", {}).get(lang)
        if not art:
            errs.append(f"missing language {lang}")
            continue
        for k in ("title", "description", "body"):
            if not art.get(k):
                errs.append(f"{lang}: missing {k}")
        if lang in ("en", "id", "ru", "fr") and art.get("title") and len(art["title"]) > 75:
            errs.append(f"{lang}: title longer than 75 characters")
        for b in art.get("body", []):
            if b and b[0] == "img" and not (ROOT / "photos" / f"{b[1]}.webp").exists():
                errs.append(f"{lang}: image /photos/{b[1]}.webp does not exist")
        text = json.dumps(art, ensure_ascii=False)
        for pat, why in FORBIDDEN:
            m = re.search(pat, text, flags=re.I)
            if m:
                errs.append(f"{lang}: '{m.group(0)}' — {why}")
        for ph in re.findall(r"wa\.me/(\+?\d+)", text):
            if ph not in ALLOWED_PHONES:
                errs.append(f"{lang}: unknown WhatsApp number {ph}")
    return errs


def main():
    check_only = "--check" in sys.argv
    files = sorted(SRC.glob("*.json"))
    if not files:
        sys.exit("no articles in content/journal/")
    articles, errors = [], []
    for f in files:
        try:
            a = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errors.append(f"{f.name}: invalid JSON ({e})")
            continue
        for e in validate(a, f):
            errors.append(f"{f.name}: {e}")
        articles.append(a)
    slugs = [a["slug"] for a in articles]
    if len(slugs) != len(set(slugs)):
        errors.append("duplicate slugs")
    if errors:
        print("BUILD STOPPED:\n  " + "\n  ".join(errors))
        sys.exit(1)
    articles.sort(key=lambda a: (a["date"], a["slug"]), reverse=True)
    if check_only:
        print(f"OK: {len(articles)} articles valid")
        return
    written = 0
    for a in articles:
        for lang, doc in build_article(a, articles).items():
            p = ROOT / page_path(lang, a["slug"]).strip("/") / "index.html"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(alive(doc), encoding="utf-8")
            written += 1
    for lang, doc in build_index(articles).items():
        p = ROOT / page_path(lang).strip("/") / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(alive(doc), encoding="utf-8")
        written += 1
    (ROOT / "sitemap.xml").write_text(build_sitemap(articles), encoding="utf-8")
    print(f"OK: {len(articles)} articles, {written} pages written, sitemap updated")


if __name__ == "__main__":
    main()
