"""Localized 4:5 posters (Alex, 22.12.2026) for the 'Guess 3 flavors' promo (from Alex's poster art, text re-set in 7 languages)."""
import html, json, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
OUT = HERE / "out"
OUT.mkdir(exist_ok=True)

# text-free middle band of the poster: two hookahs, neon question marks and fruit icons
# band.jpg is made by clean_band.py (crop + shaft lettering removed).
# Run: python3 -I make_posters.py && node shot.js "$PWD"  -> out/<lang>.png, then save as photos/promo-guess3-4x5-<lang>.webp (1080) and -m.webp (540)

T = {
 "en": dict(top="SPECIAL PROMO", h1="GUESS 3 FLAVORS", h2a="AND SMOKE", h2b="FOR FREE!",
            win="WIN?", sub="NEXT HOOKAH FOR ONLY 200,000 IDR!", b1="SUPER BONUS!", b2="NEXT HOOKAH<br>FOR 200K!",
            rt="RULES OF THE GAME:", r1="Master crafts a hookah mix of 3 secret flavors",
            r2="Guess all 3 flavors — <b>THIS HOOKAH IS FREE!</b>", r2b="+ next hookah at special price — <y>200,000 IDR!</y>",
            r3="Miss any? Pay standard price", small="1 hookah = 1 player · 18+",
            f1="PLAY WITH US", f2="BECOME A DARKSIDE EXPERT", loc="KUTA · SEMINYAK · 15:00–03:00"),
 "ru": dict(top="АКЦИЯ", h1="УГАДАЙ 3 ВКУСА", h2a="И КУРИ", h2b="БЕСПЛАТНО!",
            win="ВЫИГРАЛ?", sub="СЛЕДУЮЩИЙ КАЛЬЯН ЗА 200 000 IDR!", b1="СУПЕР БОНУС!", b2="СЛЕДУЮЩИЙ<br>ЗА 200K!",
            rt="ПРАВИЛА ИГРЫ:", r1="Мастер делает кальян из 3 секретных вкусов",
            r2="Угадай все 3 вкуса — <b>этот кальян БЕСПЛАТНО!</b>", r2b="+ следующий кальян по спеццене — <y>200 000 IDR!</y>",
            r3="Не угадаешь — платишь по обычному счёту", small="1 кальян = 1 участник · 18+",
            f1="ИГРАЙ С НАМИ", f2="СТАНЬ ЭКСПЕРТОМ DARKSIDE", loc="КУТА · СЕМИНЬЯК · 15:00–03:00"),
 "id": dict(top="PROMO SPESIAL", h1="TEBAK 3 RASA", h2a="DAN SHISHA", h2b="GRATIS!",
            win="MENANG?", sub="SHISHA BERIKUTNYA CUMA 200.000 IDR!", b1="SUPER BONUS!", b2="SHISHA BERIKUTNYA<br>200K!",
            rt="ATURAN MAIN:", r1="Master meracik mix dari 3 rasa rahasia",
            r2="Tebak ketiga rasanya — <b>SHISHA INI GRATIS!</b>", r2b="+ shisha berikutnya harga spesial — <y>200.000 IDR!</y>",
            r3="Ada yang salah? Bayar harga normal", small="1 shisha = 1 pemain · 18+",
            f1="MAIN BARENG KAMI", f2="JADI DARKSIDE EXPERT", loc="KUTA · SEMINYAK · 15.00–03.00"),
 "fr": dict(top="PROMO SPÉCIALE", h1="DEVINE 3 SAVEURS", h2a="ET TA CHICHA", h2b="EST OFFERTE !",
            win="GAGNÉ ?", sub="LA CHICHA SUIVANTE À 200 000 IDR !", b1="SUPER BONUS !", b2="LA SUIVANTE<br>À 200K !",
            rt="RÈGLES DU JEU :", r1="Le maître prépare un mélange de 3 saveurs secrètes",
            r2="Devine les 3 saveurs — <b>CETTE CHICHA EST OFFERTE !</b>", r2b="+ la chicha suivante à prix spécial — <y>200 000 IDR !</y>",
            r3="Une erreur ? Tu paies le prix normal", small="1 chicha = 1 joueur · 18+",
            f1="JOUE AVEC NOUS", f2="DEVIENS EXPERT DARKSIDE", loc="KUTA · SEMINYAK · 15 H – 3 H"),
 "zh": dict(top="特别活动", h1="猜中 3 种口味", h2a="这支水烟", h2b="免费！",
            win="猜中了？", sub="下一支水烟只要 200,000 IDR！", b1="超级奖励！", b2="下一支<br>200K！",
            rt="游戏规则：", r1="水烟师用 3 种神秘口味调出一支水烟",
            r2="3 种全部猜中 —— <b>这支水烟免费！</b>", r2b="+ 下一支享特价 —— <y>200,000 IDR！</y>",
            r3="猜错任何一种？按原价付款", small="1 支水烟 = 1 位玩家 · 18+",
            f1="一起来玩", f2="成为 DARKSIDE 达人", loc="库塔 · 水明漾 · 15:00–03:00"),
 "ja": dict(top="スペシャルプロモ", h1="3つのフレーバーを当てて", h2a="シーシャ", h2b="無料！",
            win="当たったら？", sub="次のシーシャが 200,000 IDR！", b1="スーパーボーナス！", b2="次の1台<br>200K！",
            rt="ゲームのルール：", r1="マスターが3つの秘密のフレーバーでミックスを作ります",
            r2="3つ全部当てたら — <b>このシーシャは無料！</b>", r2b="+ 次のシーシャは特別価格 — <y>200,000 IDR！</y>",
            r3="1つでも外れたら通常料金です", small="シーシャ1台 = 参加者1名 · 18歳以上",
            f1="一緒に遊ぼう", f2="DARKSIDEエキスパートになろう", loc="クタ · スミニャック · 15:00〜翌3:00"),
 "ar": dict(top="عرض خاص", h1="خمّن 3 نكهات", h2a="والشيشة", h2b="مجانًا!",
            win="فزت؟", sub="الشيشة التالية بـ <bdi dir='ltr'>200,000 IDR</bdi> فقط!", b1="مكافأة كبرى!", b2="الشيشة التالية<br>بـ <bdi dir='ltr'>200K</bdi>!",
            rt="قواعد اللعبة:", r1="معلّم الشيشة يحضّر خلطة من 3 نكهات سرية",
            r2="خمّن النكهات الثلاث — <b>هذه الشيشة مجانًا!</b>", r2b="+ الشيشة التالية بسعر خاص — <y><bdi dir='ltr'>200,000 IDR</bdi>!</y>",
            r3="أخطأت في واحدة؟ تدفع السعر العادي", small="شيشة واحدة = لاعب واحد · 18+",
            f1="العب معنا", f2="كن خبير DARKSIDE", loc="كوتا · سيمينياك · <bdi dir='ltr'>15:00–03:00</bdi>"),
}

FONT = {"zh": "'Noto Sans CJK SC'", "ja": "'Noto Sans CJK JP'", "ar": "'DejaVu Sans'"}

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#07040e}
body{position:relative;font-family:%(font)s,'Montserrat',sans-serif;color:#fff;
 background:radial-gradient(900px 520px at 15%% 8%%,rgba(150,60,220,.42),transparent 70%%),
            radial-gradient(800px 600px at 95%% 20%%,rgba(20,120,200,.35),transparent 70%%),
            radial-gradient(900px 500px at 50%% 100%%,rgba(120,40,200,.35),transparent 70%%),#08050f}
.neon{position:absolute;height:3px;border-radius:3px}
.c{--g:#4ff3ff;color:#5ff6ff;text-shadow:0 0 4px rgba(79,243,255,.9),0 0 14px rgba(79,243,255,.75),0 0 34px rgba(79,243,255,.45)}
.p{--g:#ff5ce1;color:#ff79e8;text-shadow:0 0 4px rgba(255,92,225,.9),0 0 14px rgba(255,92,225,.75),0 0 34px rgba(255,92,225,.45)}
.y{color:#ffe14d;text-shadow:0 0 4px rgba(255,214,60,.95),0 0 16px rgba(255,190,40,.7),0 0 38px rgba(255,170,30,.45)}
.top{position:absolute;top:34px;left:0;right:0;text-align:center;font-weight:800;font-size:34px;letter-spacing:.03em;white-space:nowrap}
.fit{display:block;white-space:nowrap;text-align:center;font-weight:900;line-height:1.05}
#h1{position:absolute;top:104px;left:40px;right:40px;font-size:118px}
#h2{position:absolute;top:236px;left:40px;right:40px;font-size:118px}
#sub{position:absolute;top:380px;left:40px;right:40px;font-size:38px;font-weight:800}
.band{position:absolute;top:446px;left:0;width:1080px;height:398px;background:url(band.jpg) center/cover;
 -webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 14%%,#000 84%%,transparent 100%%)}
.badge{position:absolute;z-index:3;top:726px;right:24px;transform:rotate(6deg);text-align:center;font-weight:900;
 padding:12px 22px 14px;border:3px solid #ff79e8;border-radius:14px;background:rgba(20,6,30,.86);
 box-shadow:0 0 14px rgba(255,92,225,.8),inset 0 0 14px rgba(255,92,225,.35)}
.badge .b1{font-size:32px}
.badge .b2{font-size:24px;color:#fff;margin-top:4px;line-height:1.15}
.rules{position:absolute;top:872px;left:46px;right:46px;min-height:300px;padding:20px 34px 16px;
 background:linear-gradient(180deg,rgba(14,10,30,.92),rgba(22,8,34,.92));border:3px solid #4ff3ff;border-radius:20px;
 box-shadow:0 0 16px rgba(79,243,255,.75),inset 0 0 20px rgba(79,243,255,.18)}
.rules:after{content:"";position:absolute;right:-3px;bottom:-3px;width:46%%;height:58%%;border-right:3px solid #ff5ce1;border-bottom:3px solid #ff5ce1;border-radius:0 0 20px 0}
.rt{text-align:center;font-weight:900;font-size:42px;margin-bottom:14px;white-space:nowrap}
ol{list-style:none;font-size:31px;line-height:1.36;font-weight:600;color:#f3efff}
ol li{display:flex;gap:12px}
ol li .n{flex:0 0 auto;color:#5ff6ff;font-weight:800}
ol li b{color:#fff;font-weight:900}
y{color:#ffe14d;font-weight:800;text-shadow:0 0 10px rgba(255,200,40,.6)}
.indent{padding-inline-start:38px}
.small{margin-top:12px;text-align:center;font-size:23px;color:#cbbfe6;font-weight:600}
.foot{position:absolute;top:1206px;left:30px;right:30px;font-size:40px;font-weight:900}
.loc{position:absolute;top:1278px;left:0;right:0;text-align:center;font-size:26px;font-weight:700;color:#d9d0f2;letter-spacing:.06em}
"""

JS = """
for (const el of document.querySelectorAll('.fit')) {
  const max = el.parentElement === document.body ? el.clientWidth : el.clientWidth;
  let fs = parseFloat(getComputedStyle(el).fontSize);
  const inner = el.firstElementChild || el;
  while (el.scrollWidth > el.clientWidth + 1 && fs > 18) { fs -= 1; el.style.fontSize = fs + 'px'; }
}
const list = document.querySelector('ol'), small = document.querySelector('.small');
let f = parseFloat(getComputedStyle(list).fontSize);
const rules = document.querySelector('.rules');
while (rules.offsetHeight > 318 && f > 16) { f -= 0.5; list.style.fontSize = f + 'px'; }
const b = document.querySelector('.badge'); let bf = 24;
while (b.offsetWidth > 330 && bf > 16) { bf -= 1; b.querySelector('.b2').style.fontSize = bf + 'px'; b.querySelector('.b1').style.fontSize = (bf + 8) + 'px'; }
document.body.dataset.ready = '1';
"""


def page(lang, t):
    rtl = lang == "ar"
    font = FONT.get(lang, "'Montserrat'")
    sep = '<span style="color:#cbbfe6"> · </span>'
    return f"""<!DOCTYPE html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8"><style>{CSS % {'font': font}}</style></head><body>
<div class="neon" style="top:20px;left:40px;width:330px;background:#4ff3ff;box-shadow:0 0 12px #4ff3ff"></div>
<div class="neon" style="top:20px;right:40px;width:330px;background:#ff5ce1;box-shadow:0 0 12px #ff5ce1"></div>
<div class="top"><span class="c">{t['top']}</span>{sep}<span class="p" dir="ltr">HWS &amp; DARKSIDE</span></div>
<div id="h1" class="fit y">{t['h1']}</div>
<div id="h2" class="fit"><span class="c">{t['h2a']}</span> <span class="p">{t['h2b']}</span></div>
<div id="sub" class="fit"><span class="y">{t['win']}</span> <span class="c">{t['sub']}</span></div>
<div class="band"></div>
<div class="badge"><div class="b1 p">{t['b1']}</div><div class="b2">{t['b2']}</div></div>
<div class="rules"><div class="rt c">{t['rt']}</div>
<ol><li><span class="n">1.</span><span>{t['r1']}</span></li>
<li><span class="n">2.</span><span>{t['r2']}<br>{t['r2b']}</span></li>
<li><span class="n">3.</span><span>{t['r3']}</span></li></ol>
<div class="small">{t['small']}</div></div>
<div class="foot fit"><span class="c">{t['f1']}</span>{sep}<span class="p">{t['f2']}</span></div>
<div class="loc">{t['loc']}</div>
<script>{JS}</script></body></html>"""


for lang, t in T.items():
    (HERE / f"poster-{lang}.html").write_text(page(lang, t), encoding="utf-8")
print("ok")
