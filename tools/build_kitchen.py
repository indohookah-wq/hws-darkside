#!/usr/bin/env python3
"""Build the Seminyak kitchen menu page in 8 languages (Hindi since 24.12.2026).

Source: content/kitchen/seminyak.json (dishes, prices, English descriptions, photos)
        content/kitchen/i18n/<lang>.json (translations of UI, group and subgroup titles, notes and descriptions)
Output: menu/<venue>/index.html and <lang>/menu/<venue>/index.html for venue in seminyak, kuta (same menu), sitemap entries.
Photos: menu/seminyak/img/*.webp (cut from the kitchen's PDF on 05.12.2026, to be replaced by our own photos).
Dish names stay in English in every language (that is how guests order them).

Run from the repository root:  python3 tools/build_kitchen.py         (fails on any missing translation)
                                python3 tools/build_kitchen.py --draft (English fallback for missing ones)
"""
import hashlib, json
import urllib.parse, re, sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_journal import ROOT, SITE, MENU_LANGS as LANGS, esc, head, nav, footer, cta_html, sitemap_block
import build_mixbook as BM  # noqa: E402  mixes from the three Mixbooks can be ordered too (Alex, 19.12.2026)

SRC = ROOT / "content" / "kitchen"
IMG = "/menu/seminyak/img/"
FORBIDDEN = [r"\btax", r"service charge", r"\bvip\b", r"royal\s*bharat", r"8191\s*159\s*3122", r"0819\s*1159"]

UI_KEYS = ["title", "desc", "h1", "lead", "veg", "photos_note", "sections", "mixbooks", "collapse", "find", "nofind", "clearfind"]

CSS = """
.km-g{scroll-margin-top:70px;margin:38px 0 0}
.km-g>h2{font-size:21px;text-transform:uppercase;letter-spacing:.1em;margin:0;padding-bottom:12px;border-bottom:1px solid var(--line)}
.km-strip{display:flex;gap:10px;overflow-x:auto;scrollbar-width:none;margin:16px 0 4px}
.km-strip::-webkit-scrollbar{display:none}
.km-strip img{height:128px;width:auto;border-radius:12px;flex:0 0 auto;background:var(--panel)}
.km-s>h3{display:flex;align-items:center;flex-wrap:wrap;gap:8px;font-size:13px;font-weight:600;text-transform:uppercase;letter-spacing:.12em;color:var(--muted);margin:24px 0 2px}
.km-veg{display:inline-flex;align-items:center;gap:6px;font-size:11px;letter-spacing:.1em;color:#8fdcb2;border:1px solid #2c5a43;border-radius:999px;padding:1px 9px}
.km-veg::before{content:"";width:6px;height:6px;border-radius:50%;background:#3ecf8e}
.km-note{color:var(--muted);font-size:14px;margin:4px 0 4px}
.km-mixlink{color:#d8b36a;font-weight:700;text-decoration:none}
.km-i{display:grid;grid-template-columns:1fr auto;column-gap:14px;padding:13px 0;border-bottom:1px solid var(--line)}
.km-i.ph{grid-template-columns:88px 1fr auto;grid-template-rows:auto 1fr}
.km-i img{grid-row:1/3;width:88px;height:88px;object-fit:cover;border-radius:12px;background:var(--panel)}
.km-n{font-weight:700;line-height:1.35}
.km-p{font-weight:700;white-space:nowrap;text-align:end;line-height:1.35}
.km-old{color:var(--muted);font-weight:400;font-size:.9em}
.km-d{grid-column:1/-1;color:var(--muted);font-size:15px;line-height:1.5;margin-top:3px}
.km-i.ph .km-d{grid-column:2/-1;align-self:start}
.km-foot{color:var(--muted);font-size:14px;margin:22px 0 0}
.km-poster{display:block;width:100%;max-width:420px;height:auto;border-radius:16px;margin:18px 0 6px}
.km-book{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0 4px}
.km-book a{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 20px;border-radius:999px;border:1px solid var(--line);color:var(--text);text-decoration:none;font-weight:700;font-size:15px}
.km-book a.hot{background:#25d366;border-color:#25d366;color:#08210f}
.km-hint{color:var(--muted);font-size:15px;margin:6px 0 2px}
.km-p{display:flex;flex-direction:column;align-items:flex-end;gap:8px}
.km-q{display:inline-flex;align-items:center;gap:6px}
.km-q button{min-width:36px;height:36px;padding:0 10px;border-radius:999px;border:1px solid var(--violet);background:transparent;color:var(--text);font-family:inherit;font-weight:700;font-size:18px;line-height:1;cursor:pointer}
.km-q button.p{background:var(--violet);color:#fff;border-color:var(--violet)}
.km-q b{min-width:18px;text-align:center;font-size:16px}
.km-q:not(.on) .m,.km-q:not(.on) b{display:none}
.km-opts{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:10px;margin-top:8px}
.km-i.ph .km-opts{grid-column:2/-1}
.km-opts .km-q button.p{font-size:14px}
.km-cart{position:fixed;left:12px;right:12px;bottom:max(12px,env(safe-area-inset-bottom));z-index:20;display:flex;align-items:center;justify-content:space-between;gap:12px;
 max-width:640px;margin:0 auto;padding:12px 18px;border:0;border-radius:999px;background:#25d366;color:#06210f;font-family:inherit;font-weight:800;font-size:16px;line-height:1.2;box-shadow:0 8px 30px rgba(0,0,0,.45);cursor:pointer}
.km-cart[hidden]{display:none}
.km-sheet{position:fixed;inset:0;z-index:30;background:rgba(5,3,10,.72);display:flex;align-items:flex-end;justify-content:center}
.km-sheet[hidden]{display:none}
.km-box{width:100%;max-width:640px;max-height:92vh;max-height:92dvh;overflow-y:auto;overscroll-behavior:contain;background:var(--panel);border:1px solid var(--line);border-radius:20px 20px 0 0;padding:18px 18px max(18px,env(safe-area-inset-bottom))}
.km-box h2{display:flex;justify-content:space-between;align-items:center;margin:0 0 10px;font-size:20px}
.km-box h2 button{background:none;border:0;color:var(--muted);font-size:26px;line-height:1;cursor:pointer;padding:4px 8px}
.km-line{display:grid;grid-template-columns:1fr auto auto;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line)}
.km-line .t{font-weight:700;line-height:1.3}
.km-line .t small{display:block;color:var(--muted);font-weight:400}
.km-line .s{font-weight:700;white-space:nowrap}
/* New Year's Eve booking */
.km-nb{min-height:46px;padding:11px 22px;border-radius:999px;background:rgba(8,7,14,.6);border:1px solid rgba(255,255,255,.62);color:#fff;box-shadow:0 0 14px -5px rgba(255,255,255,.6);font-family:inherit;font-weight:700;font-size:16px;cursor:pointer}.km-nb:hover,.km-nb:active{background:rgba(255,255,255,.12)}
.km-nb:active{transform:scale(.97)}
.km-cart .v{white-space:nowrap}
.km-sheet.ny{z-index:29}#kn .km-box{border-color:rgba(255,255,255,.55);box-shadow:0 0 28px -8px rgba(255,255,255,.45)}#kn h3{margin:22px 0 10px;font-size:16px;letter-spacing:0;text-transform:none;color:var(--text);border:0;padding:0}
.kn-v{margin:-4px 0 0;color:#ece6f5;font-weight:600;font-size:15px}
.kn-o{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}
.kn-o button,.kn-c button{min-height:54px;padding:9px 8px;border:1px solid var(--line);border-radius:14px;background:transparent;color:var(--text);font-family:inherit;font-weight:700;font-size:15px;line-height:1.25;cursor:pointer}
.kn-o button{grid-column:span 2}.kn-o button:nth-child(n+4){grid-column:span 3}
.kn-o small{display:block;margin-top:3px;font-size:13px;font-weight:600;color:rgba(255,255,255,.72)}
.kn-o button,.kn-c button{border-color:rgba(255,255,255,.3)}.kn-o .on,.kn-c .on{border-color:#fff;background:rgba(255,255,255,.1);box-shadow:0 0 0 1px #fff,0 0 18px -3px rgba(255,255,255,.75)}
.kn-c{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}#kn-pay{grid-template-columns:1fr 1fr}
.kn-g{display:inline-flex;align-items:center;gap:18px}.kn-g button{width:50px;height:50px;border-radius:50%;border:1px solid rgba(255,255,255,.75);box-shadow:0 0 12px -4px rgba(255,255,255,.7);background:transparent;color:var(--text);font-size:24px;line-height:1;cursor:pointer}.kn-g button:disabled{opacity:.3}.kn-g b{min-width:34px;text-align:center;font-size:26px}
.kn-hint{margin:8px 0 0;font-size:14px;line-height:1.5;color:#cbc2da}.kn-hint:empty{display:none}#kn-dt{margin:-4px 0 10px}#kn-ds{margin:8px 0 12px;color:#fff}
#kn-str .km-str{padding:5px 0}#kn select{min-height:50px}#kn .km-go{--nb:255,255,255;min-height:54px;border-radius:999px;background:rgba(8,7,14,.6);border:1px solid rgba(255,255,255,.75);color:#fff;box-shadow:0 0 16px -5px rgba(255,255,255,.7)}
#kn .km-tsel{border-color:rgba(255,255,255,.75);background:rgba(8,7,14,.6);color:#fff;box-shadow:0 0 14px -4px rgba(255,255,255,.65)}
@keyframes knw{0%,100%{box-shadow:0 0 0 0 rgba(255,255,255,0)}30%{box-shadow:0 0 0 1px rgba(255,255,255,.95),0 0 24px 3px rgba(255,255,255,.6)}}
#kn.wave .kw{animation:knw .95s ease-out;animation-delay:calc(var(--i)*120ms)}@media (prefers-reduced-motion:reduce){#kn.wave .kw{animation:none}}#kn [hidden]{display:none}
.km-str{grid-column:1/-1;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 12px;font-size:14px;color:var(--muted)}
.km-str .n{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:6px;flex:1 1 100%}@media (max-width:559px){.km-str .n{grid-template-columns:repeat(5,minmax(0,1fr))}}.km-str button{width:100%;height:44px;border:1px solid var(--line);border-radius:11px;background:transparent;color:var(--text);font:700 16px/1 inherit;font-family:inherit;cursor:pointer}
.km-str button.on{background:linear-gradient(135deg,#22d3ee,#c04dff);border-color:transparent;color:#0b0910}
.km-fee div{display:flex;justify-content:space-between;gap:12px;padding:3px 0;font-size:15px;color:var(--muted)}.km-fee:not(:empty){padding-top:10px}.km-fee .h{color:var(--text,#fff);font-weight:700}.km-fee .h:not(:first-child){margin-top:8px}
.km-tot{display:flex;justify-content:space-between;font-size:18px;font-weight:800;margin:14px 0 4px}
.km-f{display:grid;gap:6px;margin:12px 0 0}
.km-f label{font-size:13px;color:var(--muted)}
.km-f input,.km-f select{width:100%;padding:12px;border-radius:12px;border:1px solid var(--line);background:#0c0912;color:var(--text);font-family:inherit;font-size:16px}
.km-err{color:#ff7a9c;font-size:14px;margin:6px 0 0}
.km-go{width:100%;margin-top:16px;padding:15px;border:0;border-radius:14px;background:linear-gradient(135deg,#25d366,#16a34a);color:#041309;font-family:inherit;font-weight:800;font-size:16px;cursor:pointer}
.km-sec{display:flex;gap:10px;flex-wrap:wrap;margin-top:10px}
.km-sec button{flex:1;padding:12px;border-radius:12px;border:1px solid var(--line);background:transparent;color:var(--text);font-family:inherit;font-weight:600;font-size:15px;cursor:pointer}
.km-ok{color:#8fdcb2;font-size:14px;line-height:1.5;margin:12px 0 0}
body.km-has-cart{padding-bottom:84px}
.km-tsel{width:100%;padding:13px 14px;border-radius:12px;border:1px solid #22d3ee;background:#0b1622;color:#e6fbff;font-family:inherit;font-weight:700;font-size:16px;text-align:start;cursor:pointer;box-shadow:0 0 12px rgba(34,211,238,.25)}
.km-tabs{display:flex;gap:8px;margin:0 0 10px}
.km-tabs button{flex:1;padding:10px 8px;border-radius:12px;border:1px solid var(--line);background:transparent;color:var(--muted);font-family:inherit;font-weight:700;font-size:14px;cursor:pointer}
.km-tabs button.on{border-color:#22d3ee;color:#fff;background:#0b1622;box-shadow:0 0 12px rgba(34,211,238,.3)}
#km-pick .km-box{max-width:760px}
.km-plan .svg-wrap{width:100%;border-radius:12px;overflow:hidden;background:#080b12;border:1px solid #1b2232;direction:ltr}
.km-plan svg.floor-svg{display:block;width:100%;height:auto;user-select:none;direction:ltr}
.km-plan .hidden{display:none!important}
.km-plan .table-group,.km-plan .zone-link{cursor:pointer}
.km-plan .zone-link .zl-glow{animation:zlPulse 2.2s ease-in-out infinite}
.km-plan .table-group .tbl-frame{transition:fill .18s ease,stroke .18s ease,stroke-width .18s ease}
.km-plan .table-group:hover .tbl-frame{stroke:#67e8f9;stroke-width:2.6}
.km-plan .table-group.selected .tbl-frame{fill:#12364a;stroke:#22d3ee;stroke-width:3.4;filter:drop-shadow(0 0 8px rgba(34,211,238,.55))}
.km-plan .table-group.selected .sofa-pad{fill:#2563eb;stroke:#93c5fd}
.km-plan .table-group.selected .pouf-pad{fill:#0e7490;stroke:#22d3ee}
@keyframes zlPulse{0%,100%{opacity:.35}50%{opacity:.9}}
@media (prefers-reduced-motion:reduce){.km-plan .zone-link .zl-glow{animation:none}}
.km-plan .floor-svg.sem .table-group:hover .zone-rect{stroke:#67e8f9;fill:rgba(34,211,238,.18)}
.km-plan .floor-svg.sem .table-group.selected .zone-rect{stroke:#a5f3fc;stroke-width:2.8;fill:rgba(34,211,238,.28)}
.km-plan .floor-svg.sem .table-group.selected .sofa-line{stroke:#a5f3fc;stroke-width:3.2}
.km-plan .floor-svg.sem .table-group.selected .chair-dot{fill:rgba(34,211,238,.38);stroke:#a5f3fc}
.km-plan .floor-svg.sem .table-group.selected .bar-stroke{stroke:#fbcfe8;stroke-width:4.2}
.km-switch{display:inline-block;padding:9px 16px;border:1px solid var(--line);border-radius:999px;color:var(--text);text-decoration:none;font-size:15px}
"""


# Menu sections a guest opens one at a time, so drinks, European and Indian food are not mixed (Alex, 19.12.2026).
# (id, groups in order, group whose first photo is the section picture, English subtitle or None = the group titles joined)
BLOCKS = [
    ("deals", ["nye", "two", "offers"], "two", None),
    ("hookah", ["hookah"], None, "Express, Classic, Signature Mix, Premium, fruit and electronic"),
    ("cocktails", ["cocktails"], None, "Signature and alcohol-free"),
    ("drinks", ["beer", "drinks", "bar-snacks"], None, None),
    ("coffee", ["coffee", "tea", "fresh"], None, None),
    ("euro", ["pizza", "burgers", "pasta", "salads", "bites"], None, None),
    ("indian", ["starters", "indo-chinese-starters", "tandoor", "soups", "veg-curries", "chicken", "mutton-seafood",
                "biryani", "indo-chinese-rice", "breads", "thali"], None, "Starters · Tandoor · Soups · Curries · Biryani · Breads · Thali"),
    ("desserts", ["desserts"], None, "Cakes, tiramisu, ice cream and Indian sweets"),
]
FOOD = {i for b, ids, *_ in BLOCKS if b in ("euro", "indian", "desserts") for i in ids}
# Section covers: Gemini's neon art, text plates cut off by Claude (Alex, 20.12.2026). Sections without one use the first dish photo:
# offers (real two-hookah photo). The beer cover is cropped to the glass, cola, water and nuts: the AI beer bottles had made-up labels.
BLOCK_COVER = {"hookah": "cov-hookah.webp", "cocktails": "cov-cocktails.webp", "drinks": "cov-drinks.webp", "coffee": "cov-coffee.webp",
               "euro": "cov-euro.webp", "indian": "sec-indian.webp", "desserts": "sec-desserts.webp"}
BLOCK_T = {"deals": "Offers", "deals_nye": "Offers & New Year", "hookah": "Hookahs", "cocktails": "Cocktails",
           "drinks": "Beer & drinks", "coffee": "Coffee, tea & juices", "euro": "European food",
           "indian": "Indian food", "desserts": "Desserts"}

BLOCK_CSS = """
.kb{display:grid;grid-template-columns:minmax(0,1fr);gap:10px;margin:14px 0 0}
.kb-b{min-width:0;border:1px solid var(--line);border-radius:18px;background:rgba(255,255,255,.025);overflow:clip}
.kb-b.open{border-color:var(--violet);box-shadow:0 0 0 1px rgba(155,92,255,.25),0 10px 30px rgba(0,0,0,.35)}
.kb-h{display:grid;grid-template-columns:64px minmax(0,1fr) auto;align-items:center;gap:14px;width:100%;min-height:84px;padding:10px 14px 10px 10px;border:0;background:transparent;color:var(--text);font-family:inherit;text-align:start;cursor:pointer}
.kb-h img,.kb-h i{width:64px;height:64px;object-fit:cover;border-radius:12px;background:var(--panel)}
.kb-h b{display:block;font-size:18px;line-height:1.25}
.kb-h small{display:block;color:var(--muted);font-size:13px;line-height:1.35;margin-top:3px}
.kb-h em{font-style:normal;display:flex;align-items:center;gap:8px;color:var(--muted);font-size:13px;white-space:nowrap}
.kb-h em::after{content:"";width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);transition:transform .2s;margin-top:-4px}
.kb-b.open .kb-h em::after{transform:rotate(-135deg);margin-top:4px}
.kb-h:focus-visible{outline:2px solid var(--violet);outline-offset:-2px;border-radius:18px}
.kb-b.open>.kb-h{position:sticky;top:0;z-index:6;min-height:57px;grid-template-columns:40px minmax(0,1fr) auto;padding:8px 14px 8px 10px;background:rgba(12,9,18,.96);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.kb-b.open>.kb-h img,.kb-b.open>.kb-h i{width:40px;height:40px;border-radius:10px}
.kb-b.open>.kb-h small{display:none}
.kb-body{padding:0 14px 16px}
.kb-js .kb-b:not(.open)>.kb-body{display:none}
.kb-chips{position:sticky;top:57px;z-index:5;display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;margin:0 -14px;padding:10px 14px;background:rgba(12,9,18,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.kb-chips::-webkit-scrollbar{display:none}
.kb-chips button{flex:0 0 auto;padding:7px 14px;border:1px solid var(--line);border-radius:999px;background:transparent;color:var(--text);font-family:inherit;font-size:14px;line-height:1.3;white-space:nowrap;cursor:pointer}
.kb-chips button.on{border-color:var(--violet);background:rgba(155,92,255,.18)}
.kb-body .km-g{margin:26px 0 0;scroll-margin-top:118px}
.kb-body .km-g:first-of-type{margin-top:14px}
.kb-body .km-g>h2{font-size:17px}
.kb-b.single .km-g>h2{display:none}
.kb-b.single .kb-body .km-g:first-of-type{margin-top:4px}
.kb-close{display:block;width:100%;margin:18px 0 0;padding:11px;border:1px solid var(--line);border-radius:999px;background:transparent;color:var(--muted);font-family:inherit;font-size:15px;cursor:pointer}
.kb-js .kb-b:not(.open) .kb-close{display:none}
/* Glass look (from Gemini's design, 22.12.2026): our lounge photo behind clear dark glass, neon line under every section name. No backdrop blur: it is slow on phones. */
.kb{position:relative;gap:12px;margin-top:18px}
.kb::before,.kb::after{content:"";position:absolute;width:30px;height:30px;pointer-events:none}
.kb::before{top:-9px;left:-9px;border-top:2px solid #22d3ee;border-left:2px solid #22d3ee;border-top-left-radius:24px}
.kb::after{bottom:-9px;right:-9px;border-bottom:2px solid #c04dff;border-right:2px solid #c04dff;border-bottom-right-radius:24px}
.kb-b{--c:#9b5cff;--d:#22d3ee;position:relative;border-color:rgba(255,255,255,.24);background:rgba(8,7,18,.5);box-shadow:inset 0 1px 0 rgba(255,255,255,.22);transition:box-shadow .35s,background-color .35s}
.kb-b::before{content:"";position:absolute;inset:-1px;border-radius:18px;padding:2px;background:linear-gradient(100deg,var(--c),var(--d));-webkit-mask:linear-gradient(#fff 0 0) content-box,linear-gradient(#fff 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#fff 0 0) content-box exclude,linear-gradient(#fff 0 0);opacity:0;transition:opacity .35s;pointer-events:none;z-index:7}
#b-deals{--c:#ffd15c;--d:#ff5fb8}#b-hookah{--c:#22d3ee;--d:#c04dff}#b-cocktails{--c:#ff5fb8;--d:#38d6ff}#b-drinks{--c:#ffb02e;--d:#ff5fb8}#b-coffee{--c:#e9c9a4;--d:#8aa2ff}#b-euro{--c:#ff7a33;--d:#ff3d81}#b-indian{--c:#ffb81f;--d:#f0452b}#b-desserts{--c:#ff9ccf;--d:#b58cff}
.kb-b.open{border-color:rgba(255,255,255,.24);background:rgba(8,7,18,.8);box-shadow:0 10px 34px rgba(0,0,0,.4)}
.kb-b.open::before,.kb-b.hot::before{opacity:1}
.kb-b.hot{box-shadow:0 0 30px -4px var(--c)}
.kb-h{grid-template-columns:112px minmax(0,1fr) auto;gap:16px;padding:12px 16px 12px 12px;text-shadow:0 1px 4px rgba(0,0,0,.85)}
.kb-h img,.kb-h i{width:112px;height:70px;border:1px solid rgba(255,255,255,.4);transition:transform .45s cubic-bezier(.2,1.8,.4,1)}
.kb-h b{font-size:19px}
.kb-h small{color:#ddd6ea}
.kb-h em{color:#fff;font-weight:700;font-size:15px}
.kb-h em::after{border-color:var(--c)}
.kb-h span::after{content:"";display:block;height:3px;margin-top:9px;border-radius:9px;background:linear-gradient(90deg,var(--c),var(--d))}
.kb-b.open>.kb-h{grid-template-columns:64px minmax(0,1fr) auto}
.kb-b.open>.kb-h img,.kb-b.open>.kb-h i{width:64px;height:40px}
.kb-b.open>.kb-h span::after{margin-top:5px}
.kb-b.hot .kb-h img{transform:scale(1.07)}
.kb-h i.kl{position:relative;display:block;overflow:hidden;transform:translateZ(0)}.kb-h i.kl img,.kb-h i.kl canvas{position:absolute;inset:0;width:100%!important;height:100%!important;border:0;border-radius:0;object-fit:cover}.kb-h i.kl canvas{opacity:0;transition:opacity .8s}.kb-h i.kl canvas.on{opacity:1}#b-hookah .kl img,#b-hookah .kl canvas{object-position:50% 14%}
.kb-body .km-i img{cursor:pointer}
.kb-body .km-d,.kb-body .km-note,.kb-body .km-s>h3{color:#cbc2da}
@media (max-width:520px){.kb-h{grid-template-columns:92px minmax(0,1fr) auto;gap:12px;padding:10px 12px 10px 10px}.kb-h img,.kb-h i{width:92px;height:66px}.kb-h b{font-size:18px}
.kb-b:not(.open) .kb-h small{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
.wrap>.lead,.km-hint,.km-foot,.top,footer{text-shadow:0 1px 5px rgba(0,0,0,.95),0 0 16px rgba(0,0,0,.7)}
.wrap>.lead{color:#fff}.km-hint,.km-foot,.top a,footer,footer a{color:#e2dbee}
.km-switch,.cta{background:rgba(8,7,18,.72)}
.kb-find{position:relative;margin:14px 0 0}
.kb-find input{width:100%;height:52px;padding:0 52px 0 48px;border:1px solid rgba(255,255,255,.3);border-radius:999px;background:rgba(8,7,18,.72);color:#fff;font-family:inherit;font-size:17px;outline:0;-webkit-appearance:none;appearance:none}
.kb-find input::-webkit-search-cancel-button{display:none}
.kb-find input::placeholder{color:#cbc2da;opacity:1}
.kb-find input:focus{border-color:#22d3ee;box-shadow:0 0 18px -4px #22d3ee}
.kb-find svg{position:absolute;left:18px;top:16px;width:20px;height:20px;pointer-events:none}
.kb-find button{position:absolute;right:4px;top:4px;width:44px;height:44px;border:0;background:none;color:#fff;font-size:26px;line-height:1;cursor:pointer}
/* Devanagari letters are joined by a line on top: no spacing between them */
:lang(hi) *{letter-spacing:0!important}
[dir=rtl] .kb-find input{padding:0 48px 0 52px}[dir=rtl] .kb-find svg{left:auto;right:18px}[dir=rtl] .kb-find button{right:auto;left:4px}
.kb-none{margin:14px 0 0;padding:16px;border-radius:16px;background:rgba(8,7,18,.72);text-align:center}
.kb-find [hidden],.kb-none[hidden],.no{display:none!important}
.kb.find .kb-b:not(.no)>.kb-body{display:block}
.kb.find .kb-chips,.kb.find .kb-close,.kb.find .km-poster,.kb.find .km-strip,.kb.find .km-note,.kb.find .km-book{display:none}
.kb.find .kb-b{background:rgba(8,7,18,.8)}
.kb.find .kb-h{pointer-events:none}.kb.find .kb-h em::after{display:none}
.kb-fx{position:fixed;inset:0;width:100%;height:100%;z-index:10;pointer-events:none}
.kb-bg{position:fixed;inset:0;z-index:-1;pointer-events:none}
.kb-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(8,6,16,.5),rgba(8,6,16,.3) 45%,rgba(8,6,16,.5))}
.kb-bg img{width:100%;height:100%;object-fit:cover;object-position:50% 60%}
@media (prefers-reduced-motion:reduce){.kb-h em::after,.kb-b,.kb-b::before,.kb-h img{transition:none}}
"""

# Living section pictures (alive/dishes.js, alive/smoke.js), shared by all menu pages; the number changes with their content, so phones never keep an old copy.
ALIVE_V = hashlib.md5(b"".join((ROOT / "alive" / f).read_bytes() for f in ("smoke.js", "dishes.js"))).hexdigest()[:8]
COVERS_V = hashlib.md5((ROOT / "mixbook" / "covers.js").read_bytes()).hexdigest()[:8]  # the breathing lion on «2 x Signature Mix»
BG = {"seminyak": "sem-bar-logo", "kuta": "hall"}  # our own photo of the lounge behind the glass

BLOCK_JS = r"""(function(){
const bs=[...document.querySelectorAll('.kb-b')];if(!bs.length)return;
const to=(el,off)=>scrollTo({top:el.getBoundingClientRect().top+scrollY-off,behavior:'smooth'});
const off=b=>{const h=b.querySelector('.kb-h'),c=b.querySelector('.kb-chips');return h.offsetHeight+(c?c.offsetHeight:0)+8;};
function close(b){b.classList.remove('open');b.querySelector('.kb-h').setAttribute('aria-expanded','false');}
function open(b,g,o){bs.forEach(o=>{if(o!==b)close(o);});b.classList.add('open');b.querySelector('.kb-h').setAttribute('aria-expanded','true');
  try{if(window.hwsTrack)hwsTrack('select_content',{content_type:'menu_section',item_id:b.dataset.b});}catch(e){}
  requestAnimationFrame(()=>to(g||b,g?off(b):o||8));}  // o: a tapped section stops lower, so its smoke or steam has room to rise
bs.forEach(b=>{
  b.querySelector('.kb-h').addEventListener('click',()=>{if(b.classList.contains('open')){close(b);to(b,8);}else open(b,null,112);});
  b.querySelector('.kb-close').addEventListener('click',()=>{close(b);to(b,8);});
  b.querySelectorAll('[data-go]').forEach(c=>c.addEventListener('click',()=>{
    b.querySelectorAll('[data-go]').forEach(x=>x.classList.toggle('on',x===c));to(document.getElementById(c.dataset.go),off(b));}));});
function fromHash(){const id=(location.hash.match(/^#([\w-]+)$/)||[])[1];if(!id||id==='order')return;
  const el=document.getElementById(id);const b=el&&(el.classList.contains('kb-b')?el:el.closest('.kb-b'));
  if(b)open(b,el===b||b.classList.contains('single')?null:el);}
fromHash();addEventListener('hashchange',fromHash);
// search: names, descriptions and section titles, in the page language and in English dish names
const kb=document.querySelector('.kb'),q=document.getElementById('kb-q'),x=document.getElementById('kb-qx'),none=document.getElementById('kb-none');if(!q)return;
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ё/g,'е');
const latin=/^[\p{Script=Latin}\p{Script=Cyrillic}\d]/u;
let idx=null;
function has(t,w){let i=-1;while((i=t.indexOf(w,i+1))>=0){if(!latin.test(w)||!i||!/[\p{L}\d]/u.test(t[i-1]))return true;}return false;}  // from the start of a word; anywhere for Chinese, Japanese, Arabic
const RU={мохито:'mojito',латте:'latte',капучино:'cappuccino',эспрессо:'espresso',американо:'americano',матча:'matcha',кола:'coca-cola',спрайт:'sprite',фанта:'fanta',швепс:'schweppes',бинтанг:'bintang',хайнекен:'heineken',маргарита:'marg',дайкири:'daiquiri',лагуна:'lagoon',колада:'colada',мартини:'martini',негрони:'negroni',космополитен:'cosmopolitan',маргерита:'margherita',карбонара:'carbonara',болоньезе:'bolognese',альфредо:'alfredo',пеперони:'pepperoni',салями:'salami',цезарь:'caesar',тирамису:'tiramisu',самоса:'samosa',тикка:'tikka',масала:'masala',наан:'naan',клаб:'club',бургер:'burger',манго:'mango',улун:'oolong',пуэр:'puer',редбул:'red bull',курица:'chicken',креветки:'prawn',баранина:'mutton'};
function ru(w){if(w.length<3)return '';const k=Object.keys(RU).find(k=>k.startsWith(w)||(w.length>4&&w.startsWith(k.slice(0,-1))));return k?RU[k]:'';}  // Russian words for names that stay English on the menu
function build(){idx=bs.map(b=>({b,em:b.querySelector('.kb-h em'),n:b.querySelector('.kb-h em').textContent,t:norm(b.querySelector('.kb-h b').textContent),
  g:[...b.querySelectorAll('.km-g')].map(g=>({g,t:norm(g.querySelector('h2').textContent),
    s:[...g.querySelectorAll('.km-s')].map(s=>({s,t:norm(s.querySelector('h3').firstChild.textContent),i:[...s.querySelectorAll('.km-i')].map(e=>({e,n:norm(e.querySelector('.km-n').textContent+(document.documentElement.lang==='hi'?' '+((e.querySelector('.km-d')||{}).textContent||'').split(':')[0]:'')),d:norm((e.querySelector('.km-d')||{}).textContent||'')}))}))}))}));}
function find(){const v=norm(q.value.trim()),ws=v.split(/\s+/).filter(Boolean),on=v.length>1||(v.length===1&&!latin.test(v));x.hidden=!q.value;
  if(!on){if(!kb.classList.contains('find'))return;kb.classList.remove('find');none.hidden=true;kb.querySelectorAll('.no').forEach(e=>e.classList.remove('no'));idx.forEach(o=>{o.em.textContent=o.n;});return;}
  if(!idx)build();if(!kb.classList.contains('find'))bs.forEach(close);kb.classList.add('find');
  const m=(t,w)=>has(t,w)||(ru(w)&&has(t,ru(w)));
  // first names and group titles; if nothing fits, section titles; then descriptions, so «mango» does not bring every drink
  const T=[(o,g,s,i)=>ws.every(w=>ru(w)&&has(i.n,ru(w))),(o,g,s,i)=>ws.every(w=>m(i.n,w)||has(g.t,w)||has(s.t,w)),(o,g,s,i)=>ws.every(w=>m(i.n,w)||has(o.t,w)),(o,g,s,i)=>ws.every(w=>m(i.n+' '+i.d,w))];
  const fit=T.find(f=>idx.some(o=>o.g.some(g=>g.s.some(s=>s.i.some(i=>f(o,g,s,i))))))||(()=>false);let sum=0;
  idx.forEach(o=>{let c=0;o.g.forEach(g=>{let gc=0;g.s.forEach(s=>{let sc=0;s.i.forEach(i=>{const ok=fit(o,g,s,i);i.e.classList.toggle('no',!ok);if(ok)sc++;});s.s.classList.toggle('no',!sc);gc+=sc;});g.g.classList.toggle('no',!gc);c+=gc;});
    o.b.classList.toggle('no',!c);o.em.textContent=c;sum+=c;});none.hidden=!!sum;}
q.addEventListener('input',find);q.addEventListener('keydown',e=>{if(e.key==='Enter')q.blur();if(e.key==='Escape'){q.value='';find();}});
x.addEventListener('click',()=>{q.value='';find();q.focus();});find();
})();"""


VENUES = ("seminyak", "kuta")  # same menu and prices in both lounges (Alex, 09.12.2026)
UI_VENUE_KEYS = ("title", "desc", "h1", "lead")


def path(lang, venue="seminyak"):
    return f"/menu/{venue}/" if lang == "en" else f"/{lang}/menu/{venue}/"


def load():
    data = json.loads((SRC / "seminyak.json").read_text(encoding="utf-8"))
    tr = {}
    for lang in LANGS:
        f = SRC / "i18n" / f"{lang}.json"
        tr[lang] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    return data, tr


def make_t(lang, tr, missing):
    t = tr.get(lang, {})
    en = tr.get("en", {})

    def get(kind, key, fallback):
        if lang != "en":
            v = t.get(kind, {}).get(key)
            if v:
                return v
            if fallback:
                missing.append(f"{lang}:{kind}:{key}")
        if kind == "ui":
            return en["ui"][key]
        return fallback
    return get


NO_ORDER = ("offers", "nye")  # offers are applied by the team; New Year sets are booked separately
WA = {"kuta": "6282314750131", "seminyak": "6282314750132"}


def prices_of(price):
    """'125K' -> [125]; '70K / 80K / 90K' -> [70, 80, 90] (thousands of rupiah); [] when not orderable."""
    parts = [p.strip() for p in price.split("/")] if price else []
    out = []
    for p in parts:
        m = re.fullmatch(r"([\d.,]+)K", p)
        if not m:
            return []
        out.append(int(m.group(1).replace(",", "").replace(".", "")))
    return out


def option_labels(name, n):
    """Labels for multi-price dishes: '(half / full)' or 'A / B' in the name; None means 'show the price'."""
    m = re.search(r"\(([^)]*/[^)]*)\)", name)
    if m and len(m.group(1).split("/")) == n:
        base = name[:m.start()].strip()
        return [f"{base} ({x.strip()})" for x in m.group(1).split("/")], [x.strip() for x in m.group(1).split("/")]
    if "(" not in name and len(name.split(" / ")) == n:
        xs = [x.strip() for x in name.split(" / ")]
        return xs, xs
    return None, None


def build_page(lang, data, tr, missing, venue="seminyak"):
    T = make_t(lang, tr, missing)
    ui = {k: T("ui", k, tr["en"]["ui"][k]) for k in UI_KEYS + ["to_kuta", "to_sem"]}
    if venue != "seminyak":
        for k in UI_VENUE_KEYS:
            ui[k] = tr[lang].get(f"ui_{venue}", {}).get(k) or tr["en"][f"ui_{venue}"][k]
    nyb = {k: T("nyb", k, tr["en"]["nyb"][k]) for k in tr["en"]["nyb"]}
    nyopts = [[it["key"][4:], T("names", it["key"], it["name"]), it["price"]] for g in data["groups"] if g["id"] == "nye" for x in g["subs"] for it in x["items"]]
    oui = {k: T("order", k, tr["en"]["order"][k]) for k in tr["en"]["order"]}
    pv = lambda l: path(l, venue)
    other = "kuta" if venue == "seminyak" else "seminyak"
    switch = f'<p><a class="km-switch" href="{path(lang, other)}">{esc(ui["to_kuta" if other == "kuta" else "to_sem"])}</a></p>'
    sizes = data["photo_size"]

    def img(name, cls=""):
        w, h = sizes.get(name, (480, 360))
        return f'<img src="{IMG}{name}" width="{w}" height="{h}" alt="" loading="lazy" decoding="async"{cls}>'

    gh, gn, gp, gtt = {}, {}, {}, {}  # per group: html, number of dishes, first photo, title
    order = {}  # id -> {"n": English name per option, "p": prices}
    ids = [g["id"] for g in data["groups"]]
    kitchen = set(ids[ids.index(KITCHEN_FROM):])
    for g in data["groups"]:
        gt = T("groups", g["id"], g["title"])
        gtt[g["id"]] = gt
        gn[g["id"]] = sum(len(s["items"]) for s in g["subs"])
        gp[g["id"]] = next((it["photo"] for s in g["subs"] for it in s["items"] if it.get("photo")), None) or (g.get("strip") or [None])[0]
        parts = [f'<section class="km-g" id="{g["id"]}"><h2>{esc(gt)}</h2>']
        if g["id"] == "hookah":
            parts.append(f'<p class="km-note"><a class="km-mixlink" href="{BM.mixbook_path("en" if lang == "hi" else lang)}">{esc(ui["mixbooks"])}</a></p>')
        if g.get("poster"):
            pp = "/photos/" + g["poster"] + "-" + ("en" if lang == "hi" else lang)  # no Hindi posters yet
            parts.append(f'<img class="km-poster" src="{pp}.webp" srcset="{pp}-m.webp 540w, {pp}.webp 1080w" sizes="(max-width:520px) 100vw, 420px" width="1080" height="1350" alt="{esc(T("notes", g["poster_alt"], g["poster_alt"]))}" loading="lazy" decoding="async">')
        if g.get("book"):
            b = g["book"]
            msg = urllib.parse.quote(T("notes", b["msg"], b["msg"]) if lang == "id" else b["msg"])  # the team reads English and Indonesian
            parts.append(f'<p class="km-note">{esc(T("notes", b["text"], b["text"]))}</p>'
                         f'<div class="km-book"><a class="hot" href="https://wa.me/{b["wa"]}?text={msg}" target="_blank" rel="noopener">WhatsApp ↗</a>'
                         f'<a href="tel:{b["tel"]}">{esc(T("notes", b["call"], b["call"]))}</a></div>')
        if g.get("strip"):
            parts.append('<div class="km-strip">' + "".join(img(p) for p in g["strip"]) + "</div>")
        for s in g["subs"]:
            st = T("subs", s["title"], s["title"])
            veg = f'<span class="km-veg">{esc(ui["veg"])}</span>' if s["veg"] else ""
            parts.append(f'<div class="km-s"><h3>{esc(st)}{veg}</h3>')
            if s.get("note"):
                parts.append(f'<p class="km-note">{esc(T("notes", s["note"], s["note"]))}</p>')
            for it in s["items"]:
                d = T("items", it["key"], it["desc"]) if it["desc"] else ""
                nm = T("names", it["key"], it["name"]) if it["key"].startswith(("offer:", "nye:")) else it["name"]
                ph = it.get("photo")
                cls = "km-i ph" if ph else "km-i"
                alt_img = (f'<img src="{IMG}{ph}" width="88" height="88" alt="{esc(nm)}" loading="lazy" decoding="async">'
                           if ph else "")
                ps = prices_of(it["price"]) if g["id"] not in NO_ORDER else []
                old = f'<s class="km-old">{esc(it["old"])}</s> ' if it.get("old") else ""
                ctl, opts = "", ""
                if ps:
                    oid = f"i{len(order)}"
                    full, short = option_labels(it["name"], len(ps)) if len(ps) > 1 else (None, None)
                    order[oid] = {"n": full or ([it.get("oname", it["name"])] if len(ps) == 1 else [f'{it["name"]} ({p}K)' for p in ps]), "p": ps}
                    if g["id"] in kitchen:
                        order[oid]["k"] = 1  # billed by the kitchen's till: service 7%
                    if g["id"] in FOOD:
                        order[oid]["f"] = 1  # counts towards the food minimum of a New Year table
                    if g["id"] in ("hookah", "two"):  # the guest can pick the strength in the order; "h" is the card id of the main page
                        order[oid]["s"] = 2 if g["id"] == "two" else 1  # how many hookahs, each with its own strength
                        order[oid]["h"] = HOME_ID.get(it["name"], "") if g["id"] == "hookah" else ""
                    q = lambda k, label: (f'<span class="km-q" data-q="{oid}:{k}"><button type="button" class="m" aria-label="{esc(oui["less"])}">−</button>'
                                          f'<b>0</b><button type="button" class="p" aria-label="{esc(oui["add"])}">{label}</button></span>')
                    if len(ps) == 1:
                        ctl = q(0, "+")
                    else:
                        opts = '<div class="km-opts" dir="ltr">' + "".join(
                            q(k, "+ " + esc((short[k] + " · ") if short else "") + f"{p}K") for k, p in enumerate(ps)) + "</div>"
                if it["key"].startswith("nye:"):  # opens the booking sheet (nye_ui)
                    nk = it["key"][4:]
                    opts = f'<div class="km-opts"><button type="button" class="km-nb" data-nye="{nk}">{esc(nyb[{"deposit": "bookDep", "own": "bookOwn"}.get(nk, "book")])}</button></div>'
                parts.append(f'<div class="{cls}">{alt_img}<div class="km-n"><bdi>{esc(nm)}</bdi></div>'
                             f'<div class="km-p" dir="ltr"><span>{old}{esc(it["price"])}</span>{ctl}</div>'
                             + (f'<div class="km-d">{esc(d)}</div>' if d else "") + opts + "</div>")
            parts.append("</div>")
        parts.append("</section>")
        gh[g["id"]] = "".join(parts)

    blocks, seen = [], set()
    for bid, gids, pic, en_s in BLOCKS:
        ids = [i for i in gids if i in gh]
        if not ids:
            continue
        seen.update(ids)
        tk = "deals_nye" if bid == "deals" and "nye" in ids else bid
        bt = T("blocks", tk + ".t", BLOCK_T[tk])
        bs = T("blocks", bid + ".s", en_s) if en_s else " · ".join(gtt[i] for i in ids)
        ph = BLOCK_COVER.get(bid) or next((gp[i] for i in ([pic] if pic in ids else []) + ids if gp.get(i)), None)
        pic_html = f'<img src="{IMG}{ph}" width="64" height="64" alt="" loading="lazy" decoding="async">' if ph else "<i></i>"
        chips = ('<div class="kb-chips">' + "".join(f'<button type="button" data-go="{i}">{esc(gtt[i])}</button>' for i in ids)
                 + "</div>") if len(ids) > 1 else ""
        blocks.append(f'<section class="kb-b{" single" if len(ids) < 2 else ""}" id="b-{bid}" data-b="{bid}">'
                      f'<button type="button" class="kb-h" aria-expanded="false" aria-controls="kb-{bid}">{pic_html}'
                      f'<span><b>{esc(bt)}</b><small>{esc(bs)}</small></span><em dir="ltr">{sum(gn[i] for i in ids)}</em></button>'
                      f'<div class="kb-body" id="kb-{bid}">{chips}{"".join(gh[i] for i in ids)}'
                      f'<button type="button" class="kb-close">{esc(ui["collapse"])}</button></div></section>')
    left = [g["id"] for g in data["groups"] if g["id"] not in seen]
    if left:
        sys.exit(f"menu groups that are in no section (BLOCKS): {left}")

    order.update(BM.mix_items(BM.sig_price()))  # hidden entries: a mix ordered from a Mixbook page shows up in this basket
    ld = {"@context": "https://schema.org", "@type": "Menu", "name": ui["title"], "inLanguage": lang,
          "url": SITE + pv(lang), "description": ui["desc"],
          "hasMenuSection": [{"@type": "MenuSection", "name": T("groups", g["id"], g["title"]),
                              "hasMenuItem": [{"@type": "MenuItem", "name": it["name"],
                                               "offers": {"@type": "Offer", "price": it["price"].split("/")[0].strip().replace("K", "000"),
                                                          "priceCurrency": "IDR"}}
                                              for s in g["subs"] for it in s["items"] if re.search(r"\d", it["price"])]}
                             for g in data["groups"] if g["id"] not in ("offers", "nye")]}
    extra = f"<style>{CSS}{BLOCK_CSS}</style>" + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    h = head(lang, ui["title"], ui["desc"], pv(lang), pv, "website", "/photos/" + ("sem-bar-logo" if venue == "seminyak" else "kuta-hookah-bar") + ".webp", extra, LANGS)
    page = (h + nav(lang, pv, LANGS) + promo_html(lang, venue, bool(nyopts)) +
            f'<h1>{esc(ui["h1"])}</h1><p class="lead">{esc(ui["lead"])}</p>' + switch +
            f'<p class="km-hint">{esc(oui["hint"])}</p>' +
            '<script>document.documentElement.classList.add("kb-js")</script>'
            f'<div class="kb-find"><svg viewBox="0 0 20 20" fill="none" stroke="#22d3ee" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="8.5" cy="8.5" r="6"/><path d="M13 13l5 5"/></svg>'
            f'<input type="search" id="kb-q" placeholder="{esc(ui["find"])}" aria-label="{esc(ui["find"])}" autocomplete="off" enterkeyhint="search"><button type="button" id="kb-qx" aria-label="{esc(ui["clearfind"])}" hidden>×</button></div>'
            f'<p class="kb-none" id="kb-none" hidden>{esc(ui["nofind"])}</p>'
            f'<div class="kb" role="navigation" aria-label="{esc(ui["sections"])}">{"".join(blocks)}</div>'
            f'<script>{BLOCK_JS}</script><script src="/alive/smoke.js?v={ALIVE_V}" defer></script><script src="/alive/dishes.js?v={ALIVE_V}" defer></script><script src="/mixbook/covers.js?v={COVERS_V}" defer></script>' +
            f'<div class="kb-bg" aria-hidden="true"><img src="/photos/{BG[venue]}.webp" alt="" decoding="async" fetchpriority="low"></div>' +
            f'<p class="km-foot">{esc(ui["photos_note"])}</p>'
            + cta_html(lang, venue) + order_ui(lang, venue, order, oui, nyb, nyopts) + footer(lang))
    return page


HOME_ID = {"Express Hookah": "express", "Classic": "classic", "Signature Mix": "signature", "Premium Hookah": "premium", "Fruit Hookah": "fruit",
           "Electronic Hookah": "electronic", "Tea & Cloud Harmony Set": "tea", "Tropical Pineapple Combo": "pineapple"}

NYE_WA = "6282274075007"  # the New Year booking number (Alex, 10.12.2026); remove with the nye group after 1 January 2027
VENUE_T = {"en": {"kuta": "Kuta", "seminyak": "Seminyak"}, "id": {"kuta": "Kuta", "seminyak": "Seminyak"}, "ru": {"kuta": "Кута", "seminyak": "Семиньяк"},
           "fr": {"kuta": "Kuta", "seminyak": "Seminyak"}, "zh": {"kuta": "库塔", "seminyak": "水明漾"}, "ja": {"kuta": "クタ", "seminyak": "スミニャック"}, "ar": {"kuta": "كوتا", "seminyak": "سيمينياك"}, "hi": {"kuta": "कुटा", "seminyak": "सेमिन्याक"}}
NYE_TEAM = {
    "en": {"hi": "Hi! New Year's Eve booking, 31 December, HWS & Darkside {v}.", "o": {"set2": "Set for 2", "set4": "Set for 4", "set8": "Set for 8", "deposit": "Deposit", "own": "Own table from the menu"},
           "opt": "Booking", "g": "Guests", "t": "Arrival", "tb": "Table", "help": "please help me choose, send photos", "d": "Dishes to prepare", "ds": "Dishes total", "tot": "To pay in advance", "pay": "Payment", "pt": "bank transfer", "pc": "cash at the lounge",
           "bye": "Please confirm the table and send me the payment details."},
    "id": {"hi": "Halo! Booking malam Tahun Baru, 31 Desember, HWS & Darkside {v}.", "o": {"set2": "Set untuk 2", "set4": "Set untuk 4", "set8": "Set untuk 8", "deposit": "Deposit", "own": "Meja sendiri dari menu"},
           "opt": "Booking", "g": "Tamu", "t": "Datang", "tb": "Meja", "help": "tolong bantu pilih, kirim foto", "d": "Hidangan yang disiapkan", "ds": "Total hidangan", "tot": "Dibayar di muka", "pay": "Pembayaran", "pt": "transfer bank", "pc": "tunai di lounge",
           "bye": "Mohon konfirmasi mejanya dan kirim detail pembayaran."},
}

TEAM = {  # the message to the lounge: English, Indonesian on the Indonesian page
    "en": {"hi": "Hi! New order from the menu, HWS & Darkside {v}.", "table": "Table", "total": "Total", "name": "Name", "note": "Comment", "str": "strength", "nth": "hookah {n}", "lv": ["very light", "light", "medium", "strong", "very strong"]},
    "id": {"hi": "Halo! Pesanan baru dari menu, HWS & Darkside {v}.", "table": "Meja", "total": "Total", "name": "Nama", "note": "Catatan", "str": "kekuatan", "nth": "shisha {n}", "lv": ["sangat ringan", "ringan", "sedang", "kuat", "sangat kuat"]},
}

# Bar and hookahs: service 5% and tax 10%, both of the menu price (Alex, 23.12.2026): only in the order sheet and in the WhatsApp order, never in the menu, articles or posts.
# No rounding: the total must match the Moka till to the rupiah (Alex, 23.12.2026, checked on three bills: 45K = 51.75K, 50K = 57.5K, 125K = 143.75K).
# The New Year sets and the deposit already are final amounts: nothing is added to them.
# The kitchen is a separate till (Alex, 24.12.2026, its receipt: 105K + 7% = 112.35K, + 10% = 123.585K): service 7%, then tax 10% of the price WITH service.
# It applies to KITCHEN_FROM and every section after it, only in the lounges listed in KITCHEN_TILL; bar, bar snacks and hookahs keep 5% + 10%.
# Kuta still bills food in its own Moka, 5% + 10% (Alex, 24.12.2026). When the brothers start there, he will say so: add "kuta" to KITCHEN_TILL and rebuild.
KITCHEN_TILL = {"seminyak"}
KITCHEN_FROM = "pizza"  # the first kitchen section in seminyak.json; all sections after it are the kitchen's too, desserts included
FEES = {  # subtotal, kitchen, service 7%, bar and hookahs, service 5%, tax 10%
    "en": ["Subtotal", "Kitchen", "Service 7%", "Bar & hookahs", "Service 5%", "Tax 10%"],
    "id": ["Subtotal", "Dapur", "Layanan 7%", "Bar & shisha", "Layanan 5%", "Pajak 10%"],
    "ru": ["Сумма по меню", "Кухня", "Сервис 7%", "Бар и кальяны", "Сервис 5%", "Налог 10%"],
    "fr": ["Sous-total", "Cuisine", "Service 7 %", "Bar et chichas", "Service 5 %", "Taxe 10 %"],
    "zh": ["小计", "厨房", "服务费 7%", "酒吧和水烟", "服务费 5%", "税 10%"],
    "ja": ["小計", "キッチン", "サービス料 7%", "バー・シーシャ", "サービス料 5%", "税 10%"],
    "ar": ["المجموع الفرعي", "المطبخ", "الخدمة 7%", "البار والشيشة", "الخدمة 5%", "الضريبة 10%"],
    "hi": ["उप-योग", "रसोई", "सेवा शुल्क 7%", "बार और हुक्का", "सेवा शुल्क 5%", "कर 10%"],
}

ORDER_JS = r"""(function(){
const O=__O__,U=__U__,V=__V__,$=id=>document.getElementById(id),KEY='hws-order-'+V.id;
const N=__N__,NK='hws-nye-'+V.id;
let st={items:{},table:'',other:'',name:'',note:'',t:Date.now()},ny={items:{},opt:'set2',g:2,dep:500,time:'',table:'',name:'',note:'',pay:'t',str:[]},nm=false,pf='st';
/* strength is 1-10 since 23.12.2026: baskets saved on the old 1-5 scale are doubled once */
const up=o=>{if(o.sc!==10){const it={};Object.keys(o.items||{}).forEach(k=>{const a=k.split(':');if(a[2])a[2]=a[2].split('-').map(n=>n*2).join('-');it[a.join(':')]=o.items[k];});o.items=it;if(o.str)o.str=o.str.map(n=>n*2);o.sc=10;}};
const lvl=n=>Math.ceil(n/2)-1;
const B=()=>nm?ny:st;  // nm: the guest is choosing dishes for the New Year table; the + buttons fill that basket
try{Object.assign(ny,JSON.parse(localStorage.getItem(NK)||'{}'));}catch(e){}
try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.items&&Date.now()-x.t<6*3600e3)st=Object.assign(st,x);}catch(e){}
up(st);up(ny);
const qt=(new URLSearchParams(location.search).get('t')||(location.hash.match(/[#&]t=([\w-]+)/)||[])[1]||'').trim();
if(qt){st.table=V.tables&&!V.tables.some(t=>t[0]===qt.toUpperCase())?'?':(V.tables?qt.toUpperCase():qt);if(st.table==='?')st.other=qt;}
function save(){st.t=Date.now();try{localStorage.setItem(NK,JSON.stringify(ny));localStorage.setItem(KEY,JSON.stringify(st));}catch(e){}}
try{localStorage.setItem('hws-venue',V.id);}catch(e){}
function reload(){try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.items&&Date.now()-x.t<6*3600e3)st=Object.assign(st,x);else st.items={};}catch(e){}render();}
const fmt=k=>{const c=Math.round(k*1000),i=Math.floor(c/1000),d=c%1000;return (i>=1000?Math.floor(i/1000)+','+String(i%1000).padStart(3,'0'):String(i))+(d?('.'+String(d).padStart(3,'0')).replace(/0+$/,''):'')+'K';};
/* FEES: shown only here and in the WhatsApp order */
const sum=(ls,c)=>ls.reduce((a,l)=>a+(c===undefined||l.c===c?l.q*l.price:0),0);
/* two tills: the kitchen adds 7% and then 10% on top of that, our bar 5% + 10% of the menu price */
/* V.kt: this lounge has the kitchen's till; without it everything is one bill */
const fees=ls=>(V.kt?[[1,1,2,.07,.107],[0,3,4,.05,.1]]:[[undefined,0,4,.05,.1]]).map(x=>[sum(ls,x[0]),...x.slice(1)]).filter(x=>x[0]);
const gross=ls=>Math.round(fees(ls).reduce((a,x)=>a+x[0]*(1+x[3]+x[4]),0)*1000)/1000;
const feeRows=(ls,f)=>fees(ls).flatMap(([k,h,s,a,b])=>[[f[h],k,h],[f[s],k*a],[f[5],k*b]]);
function drawFees(id,ls){const e=$(id);e.innerHTML='';feeRows(ls,U.fees).forEach(([a,n,h])=>{const d=document.createElement('div'),x=document.createElement('span'),y=document.createElement('span');if(h)d.className='h';x.textContent=a;y.dir='ltr';y.textContent=fmt(n);d.append(x,y);e.appendChild(d);});}
/* strengths of a line: "3" for one hookah, "3-5" for a two-hookah promo, 0 = not chosen */
function strs(v,n){const p=String(v||0).split('-').map(Number);return Array.from({length:n},(_,i)=>(p.length===1?p[0]:p[i])||0);}
function lines(){return Object.keys(B().items).map(k=>{const q=B().items[k],a=k.split(':'),it=O[a[0]];if(!it||!q)return null;const o=+a[1]||0;return {k,q,name:it.n[o]||it.n[0],price:it.p[o],f:it.f||0,c:it.k||0,s:it.s?strs(a[2],it.s):[]};}).filter(Boolean);}
const total=()=>lines().reduce((a,l)=>a+l.q*l.price,0),count=()=>lines().reduce((a,l)=>a+l.q,0);
const trk=(n,p)=>{try{if(window.hwsTrack)hwsTrack(n,p);}catch(e){}};
function itm(k,q){const a=k.split(':'),it=O[a[0]];if(!it)return null;const o=+a[1]||0;return {item_id:k,item_name:it.n[o]||it.n[0],price:(it.p[o]||0)*1000,quantity:q||1,item_category:V.id};}
function setQ(k,d){const q=Math.max(0,(B().items[k]||0)+d);if(q)B().items[k]=q;else delete B().items[k];save();render();
  if(d>0){const i=itm(k,1);if(i)trk('add_to_cart',{currency:'IDR',value:i.price,venue:V.id,items:[i]});}}
/* the strengths are the third part of the key: i5:0:3, i0:0:3-5 */
function setS(k,v){const a=k.split(':'),nk=a[0]+':'+(a[1]||0)+(v.some(Boolean)?':'+v.join('-'):'');if(nk===k)return;const o={};Object.keys(B().items).forEach(x=>{const y=x===k?nk:x;o[y]=(o[y]||0)+B().items[x];});B().items=o;save();render();}
function render(){
  document.querySelectorAll('.km-q').forEach(el=>{const b=el.dataset.q,q=Object.keys(B().items).reduce((a,k)=>a+(k===b||k.startsWith(b+':')?B().items[k]:0),0);el.classList.toggle('on',q>0);el.querySelector('b').textContent=q;});
  const n=count(),bar=$('km-cart');bar.hidden=!n&&!nm;bar.classList.toggle('ny',nm);document.body.classList.toggle('km-has-cart',!bar.hidden);
  bar.querySelector('.c').textContent=nm?'🎄 '+N.bar+' · '+fmt(total()):'🛒 '+n+' · '+fmt(total());bar.querySelector('.v').textContent=nm?N.back:U.view;
  if(!$('kn').hidden)renderNye();
  if(!$('km-sheet').hidden)renderSheet();
}
function strRow(nm,cur,cb){const w=document.createElement('div');w.className='km-str';const c=document.createElement('span');c.textContent=nm+(cur?': '+cur+'/10, '+U.levels[lvl(cur)]:'');const g=document.createElement('span');g.className='n';g.dir='ltr';
  [1,2,3,4,5,6,7,8,9,10].forEach(n=>{const x=document.createElement('button');x.type='button';x.textContent=n;x.className=n<=cur?'on':'';x.setAttribute('aria-label',nm+', '+n+': '+U.levels[lvl(n)]);x.setAttribute('aria-pressed',String(n===cur));x.onclick=()=>cb(n===cur?0:n);g.appendChild(x);});
  w.append(c,g);return w;}
function drawLines(box,ls){box.innerHTML='';
  if(!ls.length){const p=document.createElement('p');p.className='km-note';p.textContent=U.empty;box.appendChild(p);}
  ls.forEach(l=>{const r=document.createElement('div');r.className='km-line';
    const t=document.createElement('div');t.className='t';t.dir='ltr';t.textContent=l.name;const sm=document.createElement('small');sm.textContent=fmt(l.price);t.appendChild(sm);
    const q=document.createElement('span');q.className='km-q on';q.dir='ltr';
    const m=document.createElement('button');m.type='button';m.className='m';m.textContent='−';m.setAttribute('aria-label',U.less);m.onclick=()=>setQ(l.k,-1);
    const b=document.createElement('b');b.textContent=l.q;
    const pl=document.createElement('button');pl.type='button';pl.className='p';pl.textContent='+';pl.setAttribute('aria-label',U.add);pl.onclick=()=>setQ(l.k,1);
    q.append(m,b,pl);const s=document.createElement('div');s.className='s';s.dir='ltr';s.textContent=fmt(l.q*l.price);r.append(t,q,s);
    l.s.forEach((cur,i)=>r.appendChild(strRow(U.strength+(l.s.length>1?' · '+U.nth.replace('{n}',i+1):''),cur,n=>{const v=l.s.slice();v[i]=n;setS(l.k,v);})));
    box.appendChild(r);});
}
function renderSheet(){const ls=lines();drawLines($('km-lines'),ls);
  drawFees('km-fee',ls);$('km-total').textContent=fmt(gross(ls));$('km-go').disabled=!ls.length;
}
const zoneOf=id=>{const t=(V.tables||[]).find(x=>x[0]===id);return t?t[1]:null;};
function tlabel(){const b=$('km-tbtn');if(!b)return;const t=st.table;b.textContent=t&&t!=='?'&&zoneOf(t)?'✓ '+t+' · '+(zoneOf(t)==='indoor'?U.hall:U.terrace)+'  ✎':(t==='?'?'✓ '+U.other+'  ✎':U.pick);$('km-other').hidden=t!=='?';}
function pzone(z){const p=$('km-pick');if(!p)return;$('kp-indoor').classList.toggle('hidden',z!=='indoor');$('kp-outdoor').classList.toggle('hidden',z!=='outdoor');
  p.querySelectorAll('.km-tabs button').forEach(b=>b.classList.toggle('on',b.dataset.zone===z));}
function openPick(k){pf=k==='ny'?'ny':'st';const p=$('km-pick'),ct=(pf==='ny'?ny:st).table;if(!p)return;p.hidden=false;$('km-pother').textContent=pf==='ny'?N.thelp:U.other;pzone(zoneOf(ct)||'indoor');
  p.querySelectorAll('.table-group').forEach(g=>g.classList.toggle('selected',g.dataset.tbl===ct));}
function pickT(id){if(pf==='ny'){ny.table=id;save();$('km-pick').hidden=true;renderNye();return;}st.table=id;$('km-table').value=id;save();tlabel();$('km-err').hidden=true;$('km-pick').hidden=true;}
if($('km-pick')){$('km-tbtn').onclick=()=>openPick();$('km-px').onclick=()=>{$('km-pick').hidden=true;};
  $('km-pother').onclick=()=>{pickT('?');if(pf==='ny')return;setTimeout(()=>$('km-other').focus(),50);};
  $('km-pick').addEventListener('click',e=>{if(e.target.id==='km-pick'){$('km-pick').hidden=true;return;}
    const g=e.target.closest('[data-tbl]');if(g){pickT(g.dataset.tbl);return;}const z=e.target.closest('[data-zone]');if(z)pzone(z.dataset.zone);});
  $('km-pick').addEventListener('keydown',e=>{const g=e.target.closest&&e.target.closest('[data-tbl],[data-zone]');if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault();g.click();}});}
function open_(){$('km-sheet').hidden=false;$('km-err').hidden=true;$('km-ok').hidden=true;
  const tb=$('km-table');tb.value=st.table||'';$('km-other').value=st.other||'';$('km-other').hidden=!(V.tables&&st.table==='?');tlabel();
  $('km-name').value=st.name||'';$('km-note').value=st.note||'';renderSheet();document.body.style.overflow='hidden';}
function close_(){$('km-sheet').hidden=true;document.body.style.overflow='';}
/* ---------- New Year's Eve booking ---------- */
const SET={set2:[2,2,1,1250],set4:[4,4,2,2400],set8:[8,30,4,4590]},LIM=300;  // default guests, most guests, hookahs, price in K
const isSet=()=>!!SET[ny.opt],nyTot=()=>isSet()?SET[ny.opt][3]+(ny.opt==='set8'?Math.max(0,ny.g-8)*575:0):ny.opt==='deposit'?ny.dep:gross(lines());
const foodK=()=>lines().reduce((a,l)=>a+(l.f?l.q*l.price:0),0);
function openNye(o){nm=true;if(o&&o!==ny.opt)setOpt(o);$('kn').hidden=false;document.body.style.overflow='hidden';$('kn-err').hidden=true;
  $('kn-time').value=ny.time;$('kn-name').value=ny.name;$('kn-note').value=ny.note;$('kn-da').value=[500,1000,2000,3000].includes(ny.dep)?'':ny.dep;render();if(o)$('kn').querySelector('.km-box').scrollTop=0;knWave();}
/* white neon wave (Alex, 24.12.2026): the buttons light up one by one, top to bottom, until the guest touches the sheet */
let knT=0;function knWave(){clearTimeout(knT);const k=$('kn');if(k.hidden||matchMedia('(prefers-reduced-motion: reduce)').matches)return;const els=[...k.querySelectorAll('.km-box button:not(#kn-x),.km-box select,.km-box input')].filter(e=>e.offsetParent);els.forEach((e,i)=>{e.classList.add('kw');e.style.setProperty('--i',i);});k.classList.remove('wave');void k.offsetWidth;k.classList.add('wave');knT=setTimeout(knWave,els.length*120+2600);}
function knStop(){clearTimeout(knT);}
function closeNye(stay){knStop();$('kn').classList.remove('wave');$('kn').hidden=true;document.body.style.overflow='';if(!stay)nm=false;render();}
function setOpt(o){ny.opt=o;if(SET[o]){ny.g=SET[o][0];ny.str=ny.str.slice(0,SET[o][2]);}save();}
function renderNye(){
  const o=$('kn-o');o.innerHTML='';V.nyo.forEach(([k,n,p])=>{const b=document.createElement('button');b.type='button';b.className=k===ny.opt?'on':'';b.setAttribute('aria-pressed',String(k===ny.opt));b.textContent=n;if(p){const s=document.createElement('small');s.dir='ltr';s.textContent=p;b.appendChild(s);}b.onclick=()=>{setOpt(k);$('kn-err').hidden=true;render();};o.appendChild(b);});
  $('kn-dep').hidden=ny.opt!=='deposit';const dc=$('kn-dc');dc.innerHTML='';[500,1000,2000,3000].forEach(n=>{const b=document.createElement('button');b.type='button';b.dir='ltr';b.textContent=fmt(n);b.className=n===ny.dep?'on':'';b.onclick=()=>{ny.dep=n;$('kn-da').value='';save();renderNye();};dc.appendChild(b);});
  const mx=isSet()?SET[ny.opt][1]:30;$('kn-n').textContent=ny.g;$('kn-m').disabled=ny.g<=1;$('kn-p').disabled=ny.g>=mx;$('kn-gh').textContent=ny.opt==='set2'?N.more2:ny.opt==='set4'?N.more4:'';
  const sb=$('kn-str');sb.innerHTML='';if(isSet()){const c=SET[ny.opt][2],h=document.createElement('h3');h.textContent=U.strength;sb.appendChild(h);for(let i=0;i<c;i++)sb.appendChild(strRow(U.nth.replace('{n}',i+1).replace(/^./,x=>x.toUpperCase()),ny.str[i]||0,n=>{ny.str[i]=n;save();renderNye();}));}
  $('kn-dish').hidden=isSet();if(!isSet()){const ls=lines(),t=gross(ls);$('kn-dt').textContent=ny.opt==='own'?N.dishOwn:N.dishDep;$('kn-lines').innerHTML='';if(ls.length)drawLines($('kn-lines'),ls);$('kn-menu').textContent=ls.length?N.more:N.pick;
    $('kn-ds').textContent=!ls.length?'':ny.opt==='own'?(foodK()<LIM?N.min.replace('{n}',fmt(LIM-foodK())):''):t<=ny.dep?N.left.replace('{n}',fmt(ny.dep-t)):N.over.replace('{n}',fmt(t-ny.dep));}
  $('kn-table').textContent=ny.table==='?'?N.tset:ny.table?'✓ '+ny.table+' · '+(zoneOf(ny.table)==='indoor'?U.hall:U.terrace)+'  ✎':N.tpick;
  document.querySelectorAll('#kn-pay button').forEach(b=>{b.classList.toggle('on',b.dataset.pay===ny.pay);b.setAttribute('aria-pressed',String(b.dataset.pay===ny.pay));});
  drawFees('kn-fee',ny.opt==='own'?lines():[]);$('kn-total').textContent=fmt(nyTot());$('kn-ex').textContent=ny.opt==='set8'&&ny.g>8?N.extra.replace('{n}',ny.g-8):'';
}
function nyeMsg(){const m=V.team.ny,t=V.team,ls=lines(),out=[m.hi,'',m.opt+': '+m.o[ny.opt]+' — '+fmt(nyTot()),m.g+': '+ny.g,m.t+': '+ny.time,m.tb+': '+(ny.table==='?'?m.help:ny.table)];
  if(isSet())for(let i=0;i<SET[ny.opt][2];i++)if(ny.str[i])out.push(t.nth.replace('{n}',i+1).replace(/^./,x=>x.toUpperCase())+': '+t.str+' '+ny.str[i]+'/10, '+t.lv[lvl(ny.str[i])]);
  if(!isSet()&&ls.length){out.push('',m.d+':');out.push(...bill(ls,t.fees));if(ny.opt==='deposit')out.push(m.ds+': '+fmt(gross(ls)));}
  out.push('',m.tot+': '+fmt(nyTot()),m.pay+': '+(ny.pay==='c'?m.pc:m.pt),t.name+': '+ny.name);if(ny.note)out.push(t.note+': '+ny.note);out.push('',m.bye);return out.join('\n');}
function nyeErr(x,id){const e=$('kn-err');e.textContent=x;e.hidden=false;const f=$(id);f.scrollIntoView({block:'center'});if(f.focus)f.focus({preventScroll:true});}
document.addEventListener('click',e=>{const b=e.target.closest('[data-nye]');if(b)openNye(b.dataset.nye);});
$('kn-x').onclick=()=>closeNye();['pointerdown','keydown'].forEach(t=>$('kn').addEventListener(t,knStop));$('kn').addEventListener('click',e=>{if(e.target.id==='kn')closeNye();});
$('kn-m').onclick=()=>{ny.g=Math.max(1,ny.g-1);save();renderNye();};$('kn-p').onclick=()=>{ny.g++;save();renderNye();};
$('kn-da').addEventListener('input',e=>{const n=parseInt(e.target.value.replace(/\D/g,''),10);ny.dep=n?(n>=100000?Math.round(n/1000):n):0;save();renderNye();});
$('kn-time').onchange=e=>{ny.time=e.target.value;save();};['name','note'].forEach(f=>$('kn-'+f).addEventListener('input',e=>{ny[f]=e.target.value.trim();save();}));
$('kn-pay').addEventListener('click',e=>{const b=e.target.closest('[data-pay]');if(b){ny.pay=b.dataset.pay;save();renderNye();}});
$('kn-table').onclick=()=>openPick('ny');
$('kn-menu').onclick=()=>{closeNye(true);const h=document.querySelector('.kb-b.open>.kb-h');if(h)h.click();const k=document.querySelector('.kb-find')||document.querySelector('.kb');if(k)k.scrollIntoView({block:'start'});};
$('kn-go').onclick=()=>{
  if(ny.opt==='deposit'&&ny.dep<LIM)return nyeErr(N.depMin,'kn-da');
  if(ny.opt==='own'&&!count())return nyeErr(N.eDish,'kn-menu');
  if(ny.opt==='own'&&foodK()<LIM)return nyeErr(N.min.replace('{n}',fmt(LIM-foodK())),'kn-menu');
  if(!ny.time)return nyeErr(N.eTime,'kn-time');if(!ny.table)return nyeErr(N.eTable,'kn-table');if(!ny.name)return nyeErr(N.eName,'kn-name');
  $('kn-err').hidden=true;const url='https://wa.me/__NW__?text='+encodeURIComponent(nyeMsg());
  trk('booking_whatsapp',{venue:V.id,method:'nye_'+ny.opt,table:ny.table==='?'?'other':ny.table,guests:ny.g});
  const w=window.open(url,'_blank');if(w){try{w.opener=null;}catch(_){}}else location.href=url;};
function sm(a){const m=V.team,f=n=>n+'/10, '+m.lv[lvl(n)];if(!a.some(Boolean))return '';
  return a.length===1?' ('+m.str+' '+f(a[0])+')':' ('+m.str+': '+a.map((n,i)=>n?m.nth.replace('{n}',i+1)+' – '+f(n):'').filter(Boolean).join('; ')+')';}
/* the order for the team, split by till, each with its own FEES */
function bill(ls,f){const out=[];fees(ls).forEach(([k,h,s,a,b])=>{if(h)out.push('*'+f[h].toUpperCase()+'*');ls.filter(l=>!h||l.c===(h===1?1:0)).forEach(l=>out.push(l.q+' × '+l.name+sm(l.s)+' — '+fmt(l.q*l.price)));if(!h)out.push('');out.push(f[0]+': '+fmt(k),f[s]+': '+fmt(k*a),f[5]+': '+fmt(k*b));if(h)out.push('= '+fmt(Math.round(k*(1+a+b)*1000)/1000),'');});return out;}
function msg(){const m=V.team,ls=lines(),tb=st.table==='?'?st.other:st.table;
  const out=[m.hi,m.table+': '+tb,'',...bill(ls,m.fees),'*'+m.total+': '+fmt(gross(ls))+'*'];if(st.name)out.push(m.name+': '+st.name);if(st.note)out.push(m.note+': '+st.note);return out.join('\n');}
document.addEventListener('click',e=>{const b=e.target.closest('.km-q button');if(!b||b.closest('#km-lines'))return;const k=b.parentElement.dataset.q;if(b.classList.contains('p')){setQ(k,1);return;}const hit=B().items[k]?k:Object.keys(B().items).find(x=>x.startsWith(k+':'));if(hit)setQ(hit,-1);});
$('km-cart').onclick=()=>nm?openNye():open_();$('km-x').onclick=close_;$('km-more').onclick=close_;
$('km-sheet').addEventListener('click',e=>{if(e.target.id==='km-sheet')close_();});
$('km-clear').onclick=()=>{st.items={};save();render();renderSheet();};
$('km-table').addEventListener('change',e=>{st.table=e.target.value.trim();$('km-other').hidden=!(V.tables&&st.table==='?');save();});
$('km-table').addEventListener('input',e=>{st.table=e.target.value.trim().slice(0,40);save();});
['other','name','note'].forEach(f=>$('km-'+f).addEventListener('input',e=>{st[f]=e.target.value.trim().slice(0,f==='note'?160:60);save();}));
$('km-go').onclick=()=>{const tb=st.table==='?'?st.other:st.table;if(!tb){$('km-err').hidden=false;if($('km-pick')&&st.table!=='?')openPick();else $(st.table==='?'?'km-other':'km-table').focus();return;}
  $('km-err').hidden=true;const url='https://wa.me/'+V.wa+'?text='+encodeURIComponent(msg());
  trk('begin_checkout',{currency:'IDR',value:total()*1000,venue:V.id,table:V.tables?(st.table==='?'?'other':st.table):'text',items:lines().map(l=>itm(l.k,l.q)).filter(Boolean)});
  const w=window.open(url,'_blank');if(w){try{w.opener=null;}catch(_){}}else location.href=url;$('km-ok').hidden=false;};
render();
addEventListener('pageshow',e=>{if(e.persisted)reload();});addEventListener('storage',e=>{if(e.key===KEY)reload();});
/* from a hookah card of the main page: #order&add=fruit:3 puts that hookah (strength 3) into the order once */
const ad=location.hash.match(/[#&]add=(\w+)(?::(10|[1-9]))?/);
if(ad){const id=Object.keys(O).find(k=>O[k].h===ad[1]);history.replaceState(null,'',location.pathname+location.search+'#order');if(id)setQ(id+':0'+(ad[2]?':'+ad[2]:''),1);}
if(/order/.test(location.hash)&&count())open_();
})();"""


PROMO_CSS = """.kp{position:relative;isolation:isolate;margin:16px 0 8px;border-radius:20px;overflow:hidden;border:1px solid rgba(243,198,107,.6);box-shadow:0 0 30px -10px rgba(243,198,107,.7);background:#0c0912}
.kp-bg{position:absolute;left:0;right:0;top:0;width:100%;height:250px;object-fit:cover;z-index:-2}
.kp::before{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(12,9,18,.05) 0,rgba(12,9,18,.35) 120px,rgba(12,9,18,.9) 230px,#0c0912 260px)}
.kp-in{padding:150px 18px 18px}
.kp-k{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#f3c66b}
.kp-cd{padding:3px 11px;border-radius:999px;border:1px solid rgba(243,198,107,.7);background:rgba(243,198,107,.14);color:#fff;letter-spacing:.03em}
.kp-t{display:block;margin:8px 0 6px;font-size:24px;line-height:1.2;color:#fff;text-shadow:0 0 18px rgba(255,79,163,.55)}
.kp-p{margin:0 0 14px;font-size:15px;line-height:1.5;color:#e6def0}
.kp .kp-b{display:flex;align-items:center;justify-content:center;width:100%;min-height:54px;font-size:17px;text-decoration:none}
@media (min-width:640px){.kp-bg{height:300px}.kp::before{background:linear-gradient(180deg,rgba(12,9,18,.05) 0,rgba(12,9,18,.35) 150px,rgba(12,9,18,.9) 280px,#0c0912 310px)}.kp-in{padding:190px 26px 22px}.kp-t{font-size:28px}}
"""
PROMO_JS = r"""(function(){var P=document.getElementById('kp');if(!P)return;var now=Date.now();if(now>=Date.parse(P.dataset.until)){P.remove();return}
var s=P.querySelector('.kp-sets');if(s&&now>=Date.parse(s.dataset.until))s.remove();
var C=JSON.parse(P.dataset.cd),r=P.dataset.pl,b=new Date(now+288e5),c=P.dataset.to.split('-'),
n=Math.max(0,Math.round((Date.UTC(+c[0],c[1]-1,+c[2])-Date.UTC(b.getUTCFullYear(),b.getUTCMonth(),b.getUTCDate()))/864e5)),
k=n===0?'zero':r==='ru'?(n%10==1&&n%100!=11?'one':n%10>=2&&n%10<=4&&(n%100<12||n%100>14)?'few':'many'):r==='ar'?(n==1?'one':n==2?'two':n<=10?'few':'other'):(r==='en'||r==='fr')&&n==1?'one':'other';
P.querySelector('.kp-cd').textContent=(C[k]||C.other).replace('{n}',n);
P.querySelector('.kp-b').addEventListener('click',function(){if(window.hwsTrack)hwsTrack('select_promotion',{promotion_id:P.dataset.id,creative_slot:'menu_top',location_id:P.dataset.venue})});})();"""
PLURAL = {"ru": "ru", "ar": "ar", "en": "en", "fr": "fr"}


def promo_html(lang, venue, has_nye):
    """The ad slot at the top of the menu (content/kitchen/promo.json, Alex 24.12.2026)."""
    f = SRC / "promo.json"
    if not f.exists():
        return ""
    now = datetime.now(timezone(timedelta(hours=8)))
    for p in json.loads(f.read_text(encoding="utf-8"))["promos"]:
        if venue not in p["venues"] or now >= datetime.fromisoformat(p["until"]):
            continue
        if "nye" in p["action"] and not has_nye:
            continue  # the New Year booking sheet is gone
        t = p["t"].get(lang) or p["t"]["en"]
        n = max(0, (date.fromisoformat(p["count_to"]) - now.date()).days) if p.get("count_to") else None
        cd = ""
        if n is not None:
            k = "zero" if n == 0 else ("one" if n == 1 and "one" in t["cd"] else "other")
            cd = f'<b class="kp-cd">{esc(t["cd"].get(k, t["cd"]["other"]).replace("{n}", str(n)))}</b>'
        sets = ""
        if t.get("sets") and (not p.get("sets_until") or now < datetime.fromisoformat(p["sets_until"])):
            sets = f' <span class="kp-sets" data-until="{esc(p["sets_until"])}">{esc(t["sets"])}</span>'
        if "nye" in p["action"]:
            btn = f'<button type="button" class="km-nb kp-b" data-nye="{esc(p["action"]["nye"])}">{esc(t["btn"])}</button>'
        else:
            btn = f'<a class="km-nb kp-b" href="{esc(p["action"]["href"])}">{esc(t["btn"])}</a>'
        photo = p["photo"][venue] if isinstance(p.get("photo"), dict) else p.get("photo")
        pos = (p.get("photo_pos") or {}).get(venue, "center")
        bg = f'<img class="kp-bg" src="/photos/{photo}.webp" alt="" decoding="async" fetchpriority="high" style="object-position:{esc(pos)}">' if photo else ""
        return (f'<aside class="kp" id="kp" data-id="{esc(p["id"])}" data-venue="{venue}" data-until="{esc(p["until"])}" data-to="{esc(p.get("count_to", ""))}"'
                f' data-pl="{PLURAL.get(lang, "other")}" data-cd="{esc(json.dumps(t.get("cd", {"other": ""}), ensure_ascii=False))}">{bg}'
                f'<div class="kp-in"><span class="kp-k">{cd}<span>{esc(t["kicker"][venue])}</span></span>'
                f'<strong class="kp-t">{esc(t["title"][venue])}</strong><p class="kp-p">{esc(t["text"])}{sets}</p>{btn}</div></aside>'
                f'<style>{PROMO_CSS}</style><script>{PROMO_JS}</script>')
    return ""


def venue_plan(lang, venue):
    """The lounge's floor plan (same SVG as /book/<venue>/), labels in the page language, clicks handled by the order script."""
    tpl = (ROOT / "tools" / "booking" / f"{venue}.tpl.html").read_text(encoding="utf-8")
    a = tpl.index('<div class="svg-wrap">')
    b = tpl.index("</svg>", tpl.index('id="svg-outdoor"')) + len("</svg>")
    svg = tpl[a:b] + "</div>"
    S = json.loads((ROOT / "content" / "booking" / f"{venue}.json").read_text(encoding="utf-8"))["strings"]
    for k, v in S.items():
        svg = svg.replace("{{" + k + "}}", esc(v[lang]))
    svg = re.sub(r"onclick=.selectTable\('([A-Z0-9]+)'\).", r'data-tbl="\1" role="button" tabindex="0"', svg)
    svg = re.sub(r"onclick=.goZone\('(\w+)'\).", r'data-zone="\1"', svg)
    svg = svg.replace('id="svg-indoor"', 'id="kp-indoor"').replace('id="svg-outdoor"', 'id="kp-outdoor"')
    if "{{" in svg or "onclick" in svg:
        sys.exit(f"{lang}: {venue} plan for the menu has unfilled labels or handlers")
    return svg, S["tabIn"][lang], S["tabOut"][lang]


def order_ui(lang, venue, order, oui, nyb, nyopts):
    """Order basket: + buttons on the dishes, a bar at the bottom, a sheet with the order; sends it to the lounge's WhatsApp."""
    team = dict(TEAM["id" if lang == "id" else "en"])
    team["hi"] = team["hi"].format(v=venue.capitalize())
    tables = None
    if (ROOT / "content" / "booking" / f"{venue}.json").exists():  # Kuta since 15.12.2026, Seminyak since 20.12.2026
        b = json.loads((ROOT / "content" / "booking" / f"{venue}.json").read_text(encoding="utf-8"))
        tables = [[k, t["zone"]] for k, t in b["tables"].items()]
    picker = ""
    if tables:
        table_field = (f'<input type="hidden" id="km-table"><button type="button" class="km-tsel" id="km-tbtn">{esc(oui["pick"])}</button>'
                       f'<input id="km-other" maxlength="40" placeholder="{esc(oui["otherPh"])}" hidden>')
        svg, tab_in, tab_out = venue_plan(lang, venue)
        picker = (f'<div class="km-sheet" id="km-pick" hidden role="dialog" aria-modal="true" aria-labelledby="km-ph"><div class="km-box">'
                  f'<h2 id="km-ph">{esc(oui["where"])}<button type="button" id="km-px" aria-label="{esc(oui["close"])}">×</button></h2>'
                  f'<div class="km-tabs"><button type="button" data-zone="indoor" class="on">{esc(tab_in)}</button><button type="button" data-zone="outdoor">{esc(tab_out)}</button></div>'
                  f'<div class="km-plan">{svg}</div>'
                  f'<div class="km-sec"><button type="button" id="km-pother">{esc(oui["other"])}</button></div></div></div>')
    else:
        table_field = f'<input id="km-table" maxlength="40" placeholder="{esc(oui["tablePh"])}" autocomplete="off"><input id="km-other" hidden>'
    team["fees"] = FEES["id" if lang == "id" else "en"]
    team["ny"] = dict(NYE_TEAM["id" if lang == "id" else "en"])
    team["ny"]["hi"] = team["ny"]["hi"].format(v=venue.capitalize())
    v = {"id": venue, "kt": int(venue in KITCHEN_TILL), "wa": WA[venue], "tables": tables, "team": team, "nyo": nyopts}
    ex, U = esc, nyb
    nye = (f'<div class="km-sheet ny" id="kn" hidden role="dialog" aria-modal="true" aria-labelledby="kn-h"><div class="km-box">'
           f'<h2 id="kn-h">{ex(U["title"])}<button type="button" id="kn-x" aria-label="{ex(U["close"])}">×</button></h2>'
           f'<p class="kn-v"><span class="hx">HWS &amp; Darkside</span> · {ex(VENUE_T[lang][venue])}</p>'
           f'<h3>{ex(U["opt"])}</h3><div class="kn-o" id="kn-o"></div>'
           f'<div id="kn-dep"><h3>{ex(U["dep"])}</h3><div class="kn-c" id="kn-dc"></div><div class="km-f"><label for="kn-da">{ex(U["depOwn"])}</label><input id="kn-da" inputmode="numeric" maxlength="6" autocomplete="off"></div></div>'
           f'<h3>{ex(U["guests"])}</h3><div class="kn-g" dir="ltr"><button type="button" id="kn-m" aria-label="{ex(U["minus"])}">−</button><b id="kn-n" aria-live="polite"></b><button type="button" id="kn-p" aria-label="{ex(U["plus"])}">+</button></div><p class="kn-hint" id="kn-gh"></p>'
           f'<div id="kn-str"></div>'
           f'<div id="kn-dish"><h3>{ex(U["dishes"])}</h3><p class="kn-hint" id="kn-dt"></p><div id="kn-lines"></div><p class="kn-hint" id="kn-ds"></p><button type="button" class="km-tsel" id="kn-menu"></button></div>'
           f'<h3>{ex(U["time"])}</h3><div class="km-f"><select id="kn-time" aria-label="{ex(U["time"])}"><option value="">{ex(U["timePh"])}</option>' + "".join(f"<option>{h:02d}:00</option>" for h in (*range(15, 24), 0, 1)) + '</select></div>'
           f'<h3>{ex(U["table"])}</h3><button type="button" class="km-tsel" id="kn-table"></button>'
           f'<div class="km-f"><label for="kn-name">{ex(U["name"])}</label><input id="kn-name" maxlength="60" autocomplete="name"></div>'
           f'<div class="km-f"><label for="kn-note">{ex(U["note"])}</label><input id="kn-note" maxlength="200" placeholder="{ex(U["notePh"])}"></div>'
           f'<h3>{ex(U["pay"])}</h3><div class="kn-c" id="kn-pay"><button type="button" data-pay="t">{ex(U["payT"])}</button><button type="button" data-pay="c">{ex(U["payC"])}</button></div>'
           f'<div class="km-fee" id="kn-fee"></div><div class="km-tot"><span>{ex(U["total"])}</span><span id="kn-total" dir="ltr"></span></div><p class="kn-hint" id="kn-ex"></p>'
           f'<p class="km-err" id="kn-err" role="alert" hidden></p><button type="button" class="km-go" id="kn-go">{ex(U["send"])}</button><p class="kn-hint">{ex(U["after"])}</p></div></div>')
    js = (ORDER_JS.replace("__NW__", NYE_WA).replace("__O__", json.dumps(order, ensure_ascii=False))
          .replace("__U__", json.dumps({k: oui[k] for k in ("empty", "view", "add", "less", "hall", "terrace", "other", "pick", "strength", "levels", "nth")} | {"fees": FEES[lang]}, ensure_ascii=False))
          .replace("__V__", json.dumps(v, ensure_ascii=False))).replace("</", "<\\/")
    js = js.replace("__N__", json.dumps({k: x for k, x in nyb.items() if k not in ("title", "venue", "book", "bookDep", "bookOwn", "after", "send")}, ensure_ascii=False).replace("</", "<\\/"))
    return (nye + f'<button type="button" class="km-cart" id="km-cart" hidden><span class="c" dir="ltr"></span><span class="v">{esc(oui["view"])}</span></button>'
            f'<div class="km-sheet" id="km-sheet" hidden role="dialog" aria-modal="true" aria-labelledby="km-h"><div class="km-box">'
            f'<h2 id="km-h">{esc(oui["title"])}<button type="button" id="km-x" aria-label="{esc(oui["close"])}">×</button></h2>'
            f'<div id="km-lines"></div><div class="km-fee" id="km-fee"></div><div class="km-tot"><span>{esc(oui["total"])}</span><span id="km-total" dir="ltr"></span></div>'
            f'<div class="km-f"><label for="km-table">{esc(oui["table"])}</label>{table_field}</div>'
            f'<p class="km-err" id="km-err" hidden>{esc(oui["needTable"])}</p>'
            f'<div class="km-f"><label for="km-name">{esc(oui["name"])}</label><input id="km-name" maxlength="60" autocomplete="name"></div>'
            f'<div class="km-f"><label for="km-note">{esc(oui["note"])}</label><input id="km-note" maxlength="160" placeholder="{esc(oui["notePh"])}"></div>'
            f'<button type="button" class="km-go" id="km-go">{esc(oui["send"])}</button>'
            f'<p class="km-ok" id="km-ok" hidden>{esc(oui["sent"])}</p>'
            f'<div class="km-sec"><button type="button" id="km-more">{esc(oui["more"])}</button><button type="button" id="km-clear">{esc(oui["clear"])}</button></div>'
            f'</div></div>{picker}<script>{js}</script>')


def check(html, lang):
    text = re.sub(r"<[^>]+>", " ", html).lower()
    for f in (*FEES[lang], *FEES["en"]):  # the two lines of the order sheet are allowed, nothing else
        text = text.replace(json.dumps(f, ensure_ascii=False).lower(), "")
    for pat in FORBIDDEN:
        if re.search(pat, text):
            sys.exit(f"{lang}: forbidden text matches {pat}")


def sitemap_update():
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    blocks = re.findall(r"  <url>.*?</url>", sm, flags=re.S)
    keep = [b for b in blocks if not re.search(r"/menu/(seminyak|kuta)/", re.search(r"<loc>(.*?)</loc>", b).group(1))]
    add = [sitemap_block(path(l, v), date.today().isoformat(), lambda x, v=v: path(x, v), LANGS) for v in VENUES for l in LANGS]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(keep + add) + "\n</urlset>\n", encoding="utf-8")


def main():
    draft = "--draft" in sys.argv
    data, tr = load()
    for g in data["groups"]:
        for p in g.get("strip", []) + [it["photo"] for s in g["subs"] for it in s["items"] if it.get("photo")]:
            if not (ROOT / IMG.strip("/") / p).exists():
                sys.exit(f"missing photo {p}")
    missing = []
    pages = {(lang, v): build_page(lang, data, tr, missing, v) for v in VENUES for lang in LANGS}
    if missing and not draft:
        sys.exit(f"{len(missing)} missing translations, first: {missing[:5]}")
    for (lang, v), html in pages.items():
        check(html, lang)
        out = ROOT / path(lang, v).strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
    sitemap_update()
    n = sum(len(s["items"]) for g in data["groups"] for s in g["subs"])
    print(f"OK: menu, {n} items, {len(VENUES)} lounges x {len(LANGS)} languages" + (f", {len(missing)} missing translations (draft)" if missing else ""))


if __name__ == "__main__":
    main()
