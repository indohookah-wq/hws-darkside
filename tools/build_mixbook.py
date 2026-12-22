#!/usr/bin/env python3
"""Build the Mixbook flip-book pages: mixbook/index.html and <lang>/mixbook/index.html.

Page images live in mixbook/p/NN.webp (1000 px wide) and NN-z.webp (1654 px, for zoom).
PAGES below sets the order. "cover" / "back" entries draw an HTML placeholder page instead of an image.

Three books: the main Mixbook (/mixbook/, images in mixbook/p/), the New Year Mixbook
(/mixbook/new-year/, images in mixbook/ny/, mixes listed in NY_MIXES) and Darkside's own
New Year Mix Book 2027 (/mixbook/darkside-2027/, images in mixbook/ds27/, mixes in DS_MIXES).

Run from the repository root:  python3 tools/build_mixbook.py
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_journal import (ROOT, SITE, LANGS, HREFLANG, UI, esc, head, nav, footer,  # noqa: E402
                           cta_html, home_path)
import ds27_pred as PC  # noqa: E402  2027 prediction cards for the Darkside book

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

# Darkside New Year Mix Book 2027 (official book by Darkside Indonesia, 8 pages, sent by Alex 18.12.2026)
DS_PAGES = [f"{n:02d}" for n in range(1, 9)]
DS_URL = "https://darkside.id"
DS_MIXES = [  # number, name, tobacco (Darkside unless named), page
    (1, "The Evergreen Tree", "Nordberry 40% · Needls 20% · Barvy Orange 40%", 2),
    (2, "Mulled Wine by the Fire", "Red Tea 35% · Blackcurrant 30% · Code Cherry 15% · Barvy Orange 20%", 2),
    (3, "Gingerbread House", "Honey Dust 40% · Darkside Kretek 20% · Belgian Waffle 40% (Starline)", 2),
    (4, "Snowball Truffle", "Bounty Hunter 40% · Supernova 20% · Coconut Milk 40% (Starline)", 3),
    (5, "Santa's Strawberry Cake", "Strawberry Millefeuille 50% (Starline) · Generis Raspberry 20% · Butter Cream 30% (Starline)", 3),
    (6, "Frosted Pine Forest", "Mountain Shake 50% (Shake) · Supermint 20% · Forest Shake 30% (Shake)", 3),
    (7, "Candy Cane", "Cherry Rocks 50% · Cream Soda 20% · Supermint 30%", 4),
    (8, "Sugar Plum Fairy", "Grape Core 40% · Banana Marshmallow 30% (Starline) · Cosmo Flower 30%", 4),
    (9, "Midnight Champagne", "Ice Granny 35% · Pear 30% · Lemon 2.0 15% (Starline) · Crystal Grape 20%", 4),
    (10, "First Sunrise Bellini", "Virgin Peach 2.0 50% · Lemon 2.0 20% (Starline) · Crystal Grape 30%", 5),
    (11, "Golden Mimosa", "Orangina 50% · Lemon 2.0 25% · Papaya 25% (all Starline)", 5),
    (12, "Basil Mojito Toast", "Lemonblast 40% · Basil Blast 25% · Supermint 35%", 5),
    (13, "Watermelon Sparkler", "Red Alert 50% · Supernova 20% · Melon 30% (Starline)", 6),
    (14, "Tropical Countdown", "Pineapple 40% · Mango 25% · Coconut Milk 35% (all Starline)", 6),
    (15, "New Dawn Lassi", "Mango Lassi 2.0 50% · Papaya 20% (Starline) · Passion Fruit 30% (Starline)", 7),
    (16, "Strawberry Daiquiri", "Wild Strawberry 40% (Starline) · Lemonblast 20% · Berry Sorbet 40% (Starline)", 7),
]
MB_MIXES = [  # code, name, country, tobacco (Darkside unless named), page with the card; read from the printed book 19.12.2026
    ("1-A", "Java Clove", "Indonesia", "Darkside Kretek 30% · Mango Lassi 35% · Supernova 10% · Asian Shake 25% (Shake)", 3),
    ("1-B", "Sumatra Kopi", "Indonesia", "Raf in the Jungle 40% · Bananapapa 35% · Killer Milk 25%", 3),
    ("1-C", "Teh Botol", "Indonesia", "Dark Supra 40% · Glitch Ice Tea 30% · Lemon 30% (Starline)", 3),
    ("1-D", "Es Teler", "Indonesia", "Exotic Fruits 30% · Mango 25% · Coconut Milk 20% · Pineapple 15% (all Starline) · Killer Milk 10%", 3),
    ("1-E", "Es Markisa", "Indonesia", "Dark Passion 35% · Passion Fruit 25% · Mango 25% · Pineapple 15% (all Starline)", 3),
    ("2", "Paris Cream", "France", "Strawberry Millefeuille 40% (Starline) · Generis Raspberry 30% · Butter Cream 30% (Starline)", 5),
    ("3", "Sangría", "Spain", "Grape Core 30% · Orangina 30% (Starline) · Lemonblast 15% · Berry Sorbet 25% (Starline)", 5),
    ("4", "Pastel de Nata", "Portugal", "Waffle Shuffle 40% · Belgian Waffle 30% (Starline) · Darkside Kretek 5% · Barvy Orange 25%", 5),
    ("5", "Cream Tea", "England", "Generis Raspberry 45% · Wild Strawberry 25% (Starline) · Butter Cream 30% (Starline)", 5),
    ("6", "Brussels Waffle", "Belgium", "Belgian Waffle 35% (Starline) · Generis Raspberry 30% · Raf in the Jungle 35%", 5),
    ("7", "Stroopwafel", "Netherlands", "Waffle Shuffle 40% · Orangina 30% (Starline) · Killer Milk 30%", 5),
    ("8", "Irn-Bru", "Scotland", "Orangina 40% (Starline) · Barvy Orange 30% · Cream Soda 30%", 5),
    ("9", "Alpine Choco", "Switzerland", "Raf in the Jungle 35% · Supermint 30% · Mountain Shake 35% (Shake)", 5),
    ("10", "Apfelschorle", "Germany", "Apple Juice 35% (Starline) · Ice Granny 35% · Supernova 10% · Lemonblast 20%", 7),
    ("11", "Almdudler", "Austria", "Grape Soda 35% (Starline) · Mountain Shake 35% (Shake) · Supernova 10% · Lemon 20% (Starline)", 7),
    ("12", "Kofola", "Czechia", "Darkside Cola 35% · Double Banger 25% · Lemon 20% (Starline) · Bergamonstr 20%", 7),
    ("13", "Maraska", "Croatia", "Code Cherry 40% · Wild Forest 25% · Lemonblast 15% · Wildberry 20%", 7),
    ("14", "Bosanska Malina", "Bosnia", "Raspberry 30% (Starline) · Generis Raspberry 25% · Lemonblast 20% · Wild Strawberry 25% (Starline)", 7),
    ("15", "Fläder & Päron", "Sweden", "Pear 30% · Bassberry 25% · Cosmo Flower 20% · Lemonblast 15% · Supernova 10%", 7),
    ("16", "Fjord Chill", "Norway", "Nordic Shake 50% (Shake) · Supernova 10% · Apple Juice 40% (Starline)", 7),
    ("17", "Lokum & Baklava", "Turkey", "Breaking Red 35% · Butter Cream 30% (Starline) · Polar Cream 35%", 7),
    ("18", "Marrakech Mint", "Morocco", "Dark Supra 40% · Supermint 25% · Mint Lozenge 35% (Starline)", 9),
    ("19", "Teranga Mango", "Senegal", "Mango 35% (Starline) · Lemonblast 35% · Pineapple Pulse 30%", 9),
    ("20", "Qamar el-Din", "Egypt", "Nectarine 40% (Starline) · Lemonblast 30% · Virgin Peach 30%", 9),
    ("21", "Cocoa Coast", "Côte d'Ivoire", "Raf in the Jungle 45% · Bounty Hunter 25% · Bananapapa 30%", 9),
    ("22", "Figue de Barbarie", "Algeria", "Desert Eagle 45% · Torpedo 25% · Supernova 10% · Lemonblast 20%", 9),
    ("23", "Pine Nut Tea", "Tunisia", "Mountain Shake 35% (Shake) · Lemon 30% (Starline) · Needls 35%", 9),
    ("24", "Congo River", "DR Congo", "Papaya 45% (Starline) · Bananapapa 30% · Supernova 10% · Lemonblast 15%", 9),
    ("25", "Rooibos Veld", "South Africa", "Red Tea 45% · Grape Core 30% · Supernova 10% · Lemonblast 15%", 9),
    ("26", "Alvaro", "Ghana", "Pineapple 40% (Starline) · Passion Fruit 30% (Starline) · Supernova 10% · Lemonblast 20%", 11),
    ("27", "Island Ponche", "Cape Verde", "Cuba Libre 35% (Starline) · Tropic Ray 30% · Lemon 15% (Starline) · Pineapple Pulse 20%", 11),
    ("28", "Sencha Garden", "Japan", "Dark Supra 45% · Supermint 20% · Virgin Peach 35%", 11),
    ("29", "Persian Garden", "Iran", "Breaking Red 30% · Cosmo Flower 25% · Grape Core 20% · Code Cherry 15% · Lemon 10% (Starline)", 11),
    ("30", "Seoul Pear", "South Korea", "Pear 50% (Starline) · Supernova 10% · Peach 40% (Starline)", 11),
    ("31", "Karak Majlis", "Qatar", "Killer Milk 35% · Darkside Kretek 30% · Glitch Ice Tea 35%", 11),
    ("32", "Saudi Champagne", "Saudi Arabia", "Apple Juice 50% (Starline) · Supernova 10% · Mint Lozenge 40% (Starline)", 11),
    ("33", "Istikan Chai", "Iraq", "Glitch Ice Tea 35% · Grape Jelly 30% (Starline) · Lemon 35% (Starline)", 11),
    ("34", "Samarkand Melon", "Uzbekistan", "Melon 45% (Starline) · Torpedo 25% · Grape Core 30%", 13),
    ("35", "Levant Limonana", "Jordan", "Lemon 40% (Starline) · Mint Lozenge 30% (Starline) · Supernova 10% · Lemonblast 20%", 13),
    ("36", "Pavlova", "Australia", "Meringue Roulade 35% (Starline) · Falling Star 30% · Passion Fruit 35% (Starline)", 13),
    ("37", "Kiwi & L&P", "New Zealand", "Cyber Kiwi 50% · Supernova 10% · Lemonblast 40%", 13),
    ("38", "Malbec Hour", "Argentina", "Grape Core 35% · Blackcurrant 25% · Lemon 20% (Starline) · Wildberry 20%", 13),
    ("39", "Rio Caipi", "Brazil", "Lemonblast 35% · Falling Star 35% · Supernova 10% · Fruittallity 20%", 13),
    ("40", "Café Finca", "Colombia", "Raf in the Jungle 50% · Lemonblast 20% · Barvy Orange 30%", 13),
    ("41", "Pomelo", "Uruguay", "Kalee Grapefruit 45% · Lemonblast 25% · Supernova 10% · Orangina 20% (Starline)", 13),
    ("42", "Naranjilla", "Ecuador", "Green Bean 30% · Pineapple Pulse 25% · Passion Fruit 20% (Starline) · Lemonblast 25%", 15),
    ("43", "Tereré", "Paraguay", "Lemongrass 30% (Starline) · Supermint 25% · Apple Juice 20% (Starline) · Lemon 25% (Starline)", 15),
    ("44", "Agua de Sandía", "Mexico", "Red Alert 45% · Desert Eagle 25% · Supernova 10% · Lemon 20% (Starline)", 15),
    ("45", "Diner Float", "USA", "Cream Soda 35% · Blueberry Crumble 30% (Starline) · Vanilla Cola 35% (Starline)", 15),
    ("46", "Maple Breakfast", "Canada", "Waffle Shuffle 45% · Banana Marshmallow 20% (Starline) · Blueberry Blast 35%", 15),
    ("47", "Raspado", "Panama", "Wild Shake 45% (Shake) · Supernova 10% · Tropical Smoothie 45% (Starline)", 15),
    ("48", "Blue Curaçao", "Curaçao", "Barvy Orange 30% · Pineapple Pulse 25% · Lemon 20% (Starline) · Kalee Grapefruit 25%", 15),
    ("49", "Barbancourt Punch", "Haiti", "Cuba Libre 40% (Starline) · Lemon 25% (Starline) · Falling Star 35%", 15),
]

# Order a mix from any of the three books (Alex, 19.12.2026): the mix goes into the same basket as the lounge menu
# (localStorage "hws-order-<venue>", read by the menu page), priced as a Signature Mix from the menu.
MIXO = {
    "en": dict(btn="Order", added="Added to your order", where="Which lounge are you in?", open="Open order", change="Change lounge",
               how="Tap «Order» next to a mix: it goes into one order with drinks and food from the menu, and you send it to the lounge on WhatsApp.",
               price="Each mix is served as a Signature Mix, {p}K.", mixes="Mixes in this book", chef="Ten festive mixes by our chef",
               kuta="Kuta", seminyak="Seminyak"),
    "id": dict(btn="Pesan", added="Ditambahkan ke pesanan", where="Anda di lounge mana?", open="Buka pesanan", change="Ganti lounge",
               how="Ketuk «Pesan» di samping mix: mix masuk ke satu pesanan bersama minuman dan makanan dari menu, lalu Anda kirim ke lounge lewat WhatsApp.",
               price="Setiap mix disajikan sebagai Signature Mix, {p}K.", mixes="Mix di buku ini", chef="Sepuluh mix spesial dari chef kami",
               kuta="Kuta", seminyak="Seminyak"),
    "ru": dict(btn="Заказать", added="Добавлено в заказ", where="В каком вы лаунже?", open="Открыть заказ", change="Сменить лаунж",
               how="Нажмите «Заказать» у микса: он попадёт в один заказ с напитками и едой из меню, а заказ уйдёт в лаунж через WhatsApp.",
               price="Каждый микс подаём как Signature Mix, {p}K.", mixes="Миксы в этой книге", chef="Десять праздничных миксов от нашего шефа",
               kuta="Кута", seminyak="Семиньяк"),
    "fr": dict(btn="Commander", added="Ajouté à votre commande", where="Dans quel lounge êtes-vous\u00a0?", open="Ouvrir la commande", change="Changer de lounge",
               how="Touchez «\u00a0Commander\u00a0» à côté d’un mélange\u00a0: il rejoint une seule commande avec les boissons et les plats du menu, que vous envoyez au lounge sur WhatsApp.",
               price="Chaque mélange est servi en Signature Mix, {p}K.", mixes="Les mélanges de ce livre", chef="Dix mélanges festifs de notre chef",
               kuta="Kuta", seminyak="Seminyak"),
    "zh": dict(btn="点单", added="已加入订单", where="您在哪家酒廊？", open="查看订单", change="切换酒廊",
               how="点击口味旁的「点单」，它会和菜单里的饮品、餐点合并成一份订单，再通过 WhatsApp 发送给酒廊。",
               price="每款口味按 Signature Mix 供应，{p}K。", mixes="本册口味", chef="主厨特调的十款节日口味",
               kuta="库塔", seminyak="水明漾"),
    "ja": dict(btn="注文", added="注文に追加しました", where="どちらのラウンジにいますか？", open="注文を見る", change="ラウンジを変更",
               how="ミックスの横の「注文」をタップすると、メニューのドリンクやフードと一緒にひとつの注文にまとまり、WhatsAppでラウンジに送れます。",
               price="どのミックスもSignature Mix（{p}K）としてご提供します。", mixes="この本のミックス", chef="シェフが考えた10種のホリデーミックス",
               kuta="クタ", seminyak="スミニャック"),
    "ar": dict(btn="اطلب", added="أُضيف إلى طلبك", where="في أي صالة أنتم؟", open="افتح الطلب", change="غيّر الصالة",
               how="اضغطوا «اطلب» بجانب الخلطة: تنضم إلى طلب واحد مع المشروبات والأطباق من القائمة، ثم ترسلونه إلى الصالة عبر واتساب.",
               price="تُقدَّم كل خلطة كـ Signature Mix بسعر {p}K.", mixes="الخلطات في هذا الكتاب", chef="عشر خلطات احتفالية من الشيف",
               kuta="كوتا", seminyak="سيمينياك"),
}
BOOK_TAG = {"main": "Mixbook", "ny": "New Year chef's mix", "ds": "Darkside 2027"}


def sig_price():
    """Price (in K) of the Signature Mix hookah on the lounge menu; a mix from a book is ordered at this price."""
    d = json.loads((ROOT / "content" / "kitchen" / "seminyak.json").read_text(encoding="utf-8"))
    for g in d["groups"]:
        if g["id"] == "hookah":
            for sub in g["subs"]:
                for it in sub["items"]:
                    if it["name"] == "Signature Mix":
                        return int(re.sub(r"\D", "", it["price"]))
    raise SystemExit("Signature Mix price not found in content/kitchen/seminyak.json")


def mix_key(book, code):
    return {"main": "mb", "ny": "ny", "ds": "ds"}[book] + str(code).replace("-", "")


def mix_items(price=None):
    """Basket entries for every mix in the three books: key -> {"n": [English line for the WhatsApp order], "p": [price in K]}."""
    price = price or sig_price()
    out = {}
    for book, rows in (("main", [(c, n) for c, n, *_ in MB_MIXES]), ("ny", [(c, n) for c, n, *_ in NY_MIXES]),
                       ("ds", [(c, n) for c, n, *_ in DS_MIXES])):
        for code, name in rows:
            out[mix_key(book, code)] = {"n": [f"Signature Mix · {BOOK_TAG[book]} #{code} {name}"], "p": [price], "s": 1}
    return out


DS = {
    "en": dict(title="Darkside New Year Mix Book 2027 at HWS & Darkside, Bali",
               desc="The official New Year 2027 mix book by Darkside Indonesia: 16 festive mixes on Darkside, Shake and Starline tobacco. Flip through it and order your mix by number in Kuta and Seminyak.",
               h1="Darkside New Year Mix Book 2027", to_ds="Darkside New Year Mix Book 2027: 16 mixes →",
               mixes="Mixes in this book", note="Tobacco is Darkside unless another brand is named.", credit="Mix book by Darkside Indonesia"),
    "id": dict(title="Darkside New Year Mix Book 2027 di HWS & Darkside, Bali",
               desc="Buku mix resmi Tahun Baru 2027 dari Darkside Indonesia: 16 mix spesial dengan tembakau Darkside, Shake dan Starline. Buka bukunya dan pesan mix berdasarkan nomor di Kuta dan Seminyak.",
               h1="Darkside New Year Mix Book 2027", to_ds="Darkside New Year Mix Book 2027: 16 mix →",
               mixes="Mix di buku ini", note="Tembakaunya Darkside, kecuali disebut merek lain.", credit="Buku mix oleh Darkside Indonesia"),
    "ru": dict(title="Новогодний микс-бук Darkside 2027 в HWS & Darkside на Бали",
               desc="Официальный новогодний микс-бук 2027 от Darkside Indonesia: 16 праздничных миксов на табаке Darkside, Shake и Starline. Листайте и заказывайте микс по номеру в Куте и Семиньяке.",
               h1="Darkside New Year Mix Book 2027", to_ds="Новогодний микс-бук Darkside 2027: 16 миксов →",
               mixes="Миксы в этой книге", note="Табак Darkside, если не указан другой бренд.", credit="Микс-бук от Darkside Indonesia"),
    "fr": dict(title="Darkside New Year Mix Book 2027 chez HWS & Darkside, Bali",
               desc="Le carnet officiel du Nouvel An 2027 de Darkside Indonesia : 16 mélanges festifs aux tabacs Darkside, Shake et Starline. Feuilletez-le et commandez votre mélange par numéro à Kuta et à Seminyak.",
               h1="Darkside New Year Mix Book 2027", to_ds="Darkside New Year Mix Book 2027 : 16 mélanges →",
               mixes="Les mélanges de ce livre", note="Tabac Darkside, sauf si une autre marque est indiquée.", credit="Carnet de mélanges par Darkside Indonesia"),
    "zh": dict(title="Darkside 2027 新年口味册｜HWS & Darkside 巴厘岛",
               desc="Darkside Indonesia 官方 2027 新年口味册：16 款节日水烟口味，使用 Darkside、Shake 和 Starline 烟草。翻阅后在库塔和水明漾按编号点单。",
               h1="Darkside New Year Mix Book 2027", to_ds="Darkside 2027 新年口味册：16 款口味 →",
               mixes="本册口味", note="未注明品牌的均为 Darkside 烟草。", credit="口味册来自 Darkside Indonesia"),
    "ja": dict(title="Darkside New Year Mix Book 2027｜HWS & Darkside（バリ）",
               desc="Darkside Indonesia公式の2027年ニューイヤー・ミックスブック。Darkside、Shake、Starlineの葉を使った16種類のホリデーミックスです。ページをめくって、クタ店・スミニャック店で番号を伝えて注文できます。",
               h1="Darkside New Year Mix Book 2027", to_ds="Darkside New Year Mix Book 2027：16種のミックス →",
               mixes="この本のミックス", note="ブランド名のないものはDarkside葉です。", credit="ミックスブック：Darkside Indonesia"),
    "ar": dict(title="كتاب خلطات Darkside لرأس السنة 2027 في HWS & Darkside، بالي",
               desc="كتاب الخلطات الرسمي لرأس السنة 2027 من Darkside Indonesia: ‏16 خلطة احتفالية على تبغ Darkside وShake وStarline. تصفّحه واطلب خلطتك برقمها في كوتا وسيمينياك.",
               h1="Darkside New Year Mix Book 2027", to_ds="كتاب خلطات Darkside لرأس السنة 2027: ‏16 خلطة ←",
               mixes="الخلطات في هذا الكتاب", note="التبغ من Darkside ما لم تُذكر علامة أخرى.", credit="كتاب الخلطات من Darkside Indonesia"),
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


def ds_path(lang):
    return mixbook_path(lang) + "darkside-2027/"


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
    ds = DS[lang]
    if book == "ny":
        m.update(title=ny["title"], desc=ny["desc"])
        page_list, img_dir, path_fn, h1, og = NY_PAGES, "/mixbook/ny", ny_path, ny["h1"], "/mixbook/ny/03-z.webp"
    elif book == "ds":
        m.update(title=ds["title"], desc=ds["desc"])
        page_list, img_dir, path_fn, h1, og = DS_PAGES, "/mixbook/ds27", ds_path, ds["h1"], "/mixbook/ds27/01-z.webp"
    else:
        page_list, img_dir, path_fn, h1, og = PAGES, "/mixbook/p", mixbook_path, "Mixbook", "/mixbook/p/02-z.webp"
    pages = []
    for idx, p in enumerate(page_list, start=1):
        if p in ("cover", "back"):
            pages.append(cover_html(p, lang))
        else:
            alt = f'{h1} — {m["page"]} {idx}' if book == "ds" else f'{h1} HWS x Darkside — {m["page"]} {idx}'
            pages.append(f'<img class="pg" data-src="{img_dir}/{p}.webp" data-zoom="{img_dir}/{p}-z.webp" '
                         f'alt="{esc(alt)}" width="1000" height="1414" decoding="async" draggable="false">')
    ld = {"@context": "https://schema.org", "@type": "WebPage", "inLanguage": HREFLANG[lang],
          "name": m["title"], "description": m["desc"], "url": SITE + path_fn(lang),
          "about": {"@type": "BarOrPub", "name": "HWS & Darkside Lounge Bar", "url": SITE + "/"}}
    extra = (f"<style>{CSS}{MIX_CSS}</style>" +
             '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>")
    if book == "ds":
        extra += ('<script>window.__pcHash=location.hash</script>'
                  '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Lora:ital,wght@1,500&family=Montserrat:wght@600;700;800&display=swap">'
                  f"<style>{PC.CARD_CSS}{PC.MODAL_CSS}</style>")
    h = head(lang, m["title"], m["desc"], path_fn(lang), path_fn, "website", og, extra)
    links = {"main": (mixbook_path(lang), ny["to_main"]), "ny": (ny_path(lang), ny["to_ny"]), "ds": (ds_path(lang), ds["to_ds"])}
    switch = " ".join(f'<a class="mb-switch" href="{href}">{esc(label)}</a>'
                      for k, (href, label) in links.items() if k != book)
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
            + (f'<p class="credit">{esc(ds["credit"])} · <a href="{DS_URL}" rel="noopener">darkside.id</a></p>' if book == "ds" else "")
            + f"<p>{switch}</p>" + cta_html(lang, "both") + "</div>" +
            f"<script>{JS}</script>" + (pred_modal(lang) if book == "ds" else "") + mix_order_ui(lang) + footer(lang))
    return h + body


def order_btn(lang, book, code):
    return f'<button type="button" class="mx-add" data-mix="{mix_key(book, code)}">+ {esc(MIXO[lang]["btn"])}</button>'


def extra_list(lang, book):
    o = MIXO[lang]
    how = f'<p class="mx-how">{esc(o["how"])} {esc(o["price"].format(p=sig_price()))}</p>'
    if book == "ds":
        u = PC.UI[lang]
        items = "".join(
            f'<li><a href="#pred={n}" data-pred="{n}"><span class="n">{n}</span>{esc(name)}</a>'
            f'<small dir="ltr">{esc(tob)}</small>'
            f'<span class="mx-row"><button type="button" class="pred-btn" data-pred="{n}">{esc(u["btn"])}</button>{order_btn(lang, book, n)}</span></li>'
            for n, name, tob, pg in DS_MIXES)
        return (f'<h2>{esc(DS[lang]["mixes"])}</h2>{how}<p class="pred-intro" id="pred">{esc(u["intro"])}</p>'
                f'<p class="credit">{esc(DS[lang]["note"])}</p><ul class="mixes">{items}</ul>')
    if book == "ny":
        items = "".join(
            f'<li><a href="#p={pg}"><span class="n">{n}</span>{esc(name)}</a>'
            f'<small dir="ltr">{esc(ed)} · {esc(fl)}</small><span class="mx-row">{order_btn(lang, book, n)}</span></li>'
            for n, name, ed, fl, pg in NY_MIXES)
        return f'<h2>{esc(NY[lang]["mixes"])}</h2><p class="mx-chef">{esc(o["chef"])}</p>{how}<ul class="mixes">{items}</ul>'
    items = "".join(
        f'<li><a href="#p={pg}"><span class="n">{esc(code)}</span>{esc(name)}</a>'
        f'<small dir="ltr">{esc(country)} · {esc(tob)}</small><span class="mx-row">{order_btn(lang, book, code)}</span></li>'
        for code, name, country, tob, pg in MB_MIXES)
    return (f'<h2>{esc(o["mixes"])}</h2>{how}<p class="credit">{esc(DS[lang]["note"])}</p>'
            f'<ul class="mixes">{items}</ul>')


def mix_order_ui(lang):
    """Bottom bar with the basket count, the «which lounge» chooser and the script that adds a mix to the menu basket."""
    o = MIXO[lang]
    pre = "" if lang == "en" else f"/{lang}"
    data = {"items": {k: {"n": v["n"][0], "p": v["p"][0]} for k, v in mix_items().items()},
            "menu": {v: f"{pre}/menu/{v}/" for v in ("kuta", "seminyak")}, "vn": {v: o[v] for v in ("kuta", "seminyak")}}
    js = MIX_JS.replace("__MX__", json.dumps(data, ensure_ascii=False)).replace("</", "<\\/")
    return (f'<div class="mx-bar" id="mx-bar" hidden><a class="mx-go" id="mx-go" href="#"><span class="c" dir="ltr"></span>'
            f'<span>{esc(o["open"])} {"←" if lang == "ar" else "→"}</span></a><button type="button" class="mx-chg" id="mx-chg">{esc(o["change"])}</button></div>'
            f'<div class="mx-toast" id="mx-toast" hidden role="status">✓ {esc(o["added"])}</div>'
            f'<div class="mx-where" id="mx-where" hidden role="dialog" aria-modal="true" aria-labelledby="mx-wh"><div class="mx-box">'
            f'<button type="button" class="mx-x" id="mx-wx" aria-label="×">×</button><h3 id="mx-wh">{esc(o["where"])}</h3>'
            f'<button type="button" class="mx-v" data-mxv="kuta">{esc(o["kuta"])}</button>'
            f'<button type="button" class="mx-v" data-mxv="seminyak">{esc(o["seminyak"])}</button></div></div>'
            f"<script>{js}</script>")


MIX_CSS = """
.mx-how{color:var(--muted);font-size:15px}
.mx-chef{color:#d8b36a;font-weight:700;margin:-4px 0 8px}
.mx-row{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.mx-row .pred-btn{margin:0}
.mx-add{border:0;border-radius:999px;padding:9px 18px;background:#d8b36a;color:#120d05;font-weight:800;font-size:15px;cursor:pointer}
.mx-add:active{transform:scale(.97)}
.mx-bar{position:fixed;left:12px;right:12px;bottom:12px;z-index:40;display:flex;gap:8px;max-width:560px;margin:0 auto}
.mx-go{flex:1;min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:2px;padding:10px 16px;border-radius:16px;background:#22c55e;color:#04120a;font-weight:800;font-size:17px;text-decoration:none;box-shadow:0 10px 30px rgba(0,0,0,.5)}
.mx-go span{white-space:nowrap;max-width:100%;overflow:hidden;text-overflow:ellipsis}.mx-go .c{font-size:14px;font-weight:700}
.mx-chg{flex:none;width:92px;border:1px solid var(--line);border-radius:16px;background:var(--panel);color:var(--text);padding:0 8px;font-size:12px;line-height:1.25;cursor:pointer}
body.mx-has-bar{padding-bottom:84px}
.mx-toast{position:fixed;left:50%;bottom:86px;transform:translateX(-50%);z-index:41;background:#111;border:1px solid #22c55e;color:#fff;padding:10px 16px;border-radius:999px;font-weight:700;white-space:nowrap}
.mx-where{position:fixed;inset:0;z-index:60;background:rgba(0,0,0,.7);display:flex;align-items:center;justify-content:center;padding:20px}
.mx-where[hidden],.mx-bar[hidden],.mx-toast[hidden]{display:none}
.mx-box{position:relative;background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:22px;width:min(100%,360px);display:grid;gap:10px}
.mx-box h3{margin:0 28px 6px 0;font-size:20px}
.mx-v{border:0;border-radius:12px;padding:14px;background:#d8b36a;color:#120d05;font-weight:800;font-size:17px;cursor:pointer}
.mx-x{position:absolute;top:8px;right:8px;width:36px;height:36px;border-radius:50%;border:1px solid var(--line);background:transparent;color:var(--text);font-size:20px;cursor:pointer}
[dir=rtl] .mx-x{right:auto;left:8px}[dir=rtl] .mx-box h3{margin:0 0 6px 28px}
"""

MIX_JS = r"""
(()=>{const MX=__MX__,VK='hws-venue',$=id=>document.getElementById(id);let pend=null;
const gv=()=>{try{const v=localStorage.getItem(VK);return MX.menu[v]?v:null}catch(e){return null}};
function read(v){let st={items:{},table:'',other:'',name:'',note:'',t:Date.now()};
  try{const x=JSON.parse(localStorage.getItem('hws-order-'+v)||'null');if(x&&x.items&&Date.now()-x.t<6*3600e3)st=Object.assign(st,x)}catch(e){}return st}
function bar(){const v=gv(),b=$('mx-bar');let n=0;if(v){const s=read(v);n=Object.values(s.items).reduce((a,q)=>a+(+q||0),0)}
  b.hidden=!n;document.body.classList.toggle('mx-has-bar',!!n);if(!n)return;
  b.querySelector('.c').textContent='🛒 '+n+' · '+MX.vn[v];$('mx-go').href=MX.menu[v]+'#order'}
function toast(){const t=$('mx-toast');t.hidden=false;clearTimeout(toast.h);toast.h=setTimeout(()=>{t.hidden=true},1700)}
function add(k,v){const s=read(v),key=k+':0',it=MX.items[k];if(!it)return;s.items[key]=(s.items[key]||0)+1;s.t=Date.now();
  try{localStorage.setItem('hws-order-'+v,JSON.stringify(s));localStorage.setItem(VK,v)}catch(e){}
  try{if(window.hwsTrack)hwsTrack('add_to_cart',{currency:'IDR',value:it.p*1000,venue:v,items:[{item_id:key,item_name:it.n,price:it.p*1000,quantity:1,item_category:v}]})}catch(e){}
  bar();toast()}
function ask(){$('mx-where').hidden=false;const b=$('mx-where').querySelector('.mx-v');if(b)b.focus()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-mix]');
  if(b){e.preventDefault();const v=gv();if(v)add(b.dataset.mix,v);else{pend=b.dataset.mix;ask()}return}
  const w=e.target.closest('[data-mxv]');
  if(w){$('mx-where').hidden=true;const v=w.dataset.mxv;try{localStorage.setItem(VK,v)}catch(_){}if(pend){add(pend,v);pend=null}else bar();return}
  if(e.target.id==='mx-where'||e.target.closest('#mx-wx')){$('mx-where').hidden=true;pend=null;return}
  if(e.target.closest('#mx-chg')){pend=null;ask()}});
addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('mx-where').hidden){$('mx-where').hidden=true;pend=null}});
bar();addEventListener('pageshow',bar);addEventListener('storage',bar);})();
"""


def pred_path(lang, n):
    return ds_path(lang) + f"{n}/"


def pred_share_text(lang, n):
    u = PC.UI[lang]
    return u["share"].format(n=n, name=PC.NAMES[n - 1], pred=PC.PRED[lang][n - 1])


def pred_modal(lang):
    import json
    u = PC.UI[lang]
    data = [{"t": pred_share_text(lang, n), "u": SITE + pred_path(lang, n)} for n in range(1, 17)]
    tpl = "".join(f'<template id="pcb{n}">{PC.back_html(lang, n)}</template>' for n in range(1, 17))
    return (f'<div class="pc-ov" id="pcOv" hidden role="dialog" aria-modal="true" aria-label="{esc(u["lbl"])}">'
            f'<div class="pc-wrap"><div class="pc-in"><div class="pc-f"><img src="/mixbook/ds27/card-front.webp" width="630" height="880" alt="Happy New Year 2027 · Prediction card"></div>'
            f'<div class="pc-b"></div></div></div><p class="pc-tap">{esc(u["tap"])}</p>'
            f'<div class="pc-act"><a class="wa" href="#" target="_blank" rel="noopener">{esc(u["send"])}</a>'
            f'<button type="button" class="pc-x">{esc(u["close"])}</button></div><p class="pc-hint">{esc(u["hint"])}</p></div>'
            f'{tpl}<script type="application/json" id="pcData">{json.dumps(data, ensure_ascii=False)}</script>'
            f'<script>{PC.MODAL_JS}</script>')


SHARE_CSS = """
.wrap{max-width:760px}
.pc-img{display:block;width:100%;height:auto;border-radius:16px;margin:14px 0}
.pc-txt{font-size:20px;line-height:1.5;font-style:italic;margin:6px 0 14px}
.pc-links{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0 18px}
.pc-links a{border:1px solid var(--violet);border-radius:999px;padding:10px 16px;text-decoration:none;color:var(--text);font-weight:600}
.pc-links a.hot{background:#d8b36a;border-color:#d8b36a;color:#120d05}
"""


def build_share(lang, n):
    u = PC.UI[lang]
    name, pred = PC.NAMES[n - 1], PC.PRED[lang][n - 1]
    title = u["share_t"].format(name=name)
    img = f"/mixbook/ds27/pred/{lang}-{n}.jpg"
    extra = (f"<style>{SHARE_CSS}</style>"
             '<meta name="robots" content="noindex,follow">'
             '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
             '<meta name="twitter:card" content="summary_large_image">')
    h = head(lang, title, pred, pred_path(lang, n), lambda l: pred_path(l, n), "website", img, extra)
    body = (nav(lang, lambda l: pred_path(l, n)) +
            f'<h1>{esc(title)}</h1>'
            f'<img class="pc-img" src="{img}" width="1200" height="630" alt="{esc(u["lbl"])} · {esc(name)}">'
            f'<p class="credit" dir="ltr">{esc(u["mix"])} {n} · {esc(name)}</p><p class="pc-txt">{esc(pred)}</p>'
            f'<div class="pc-links"><a class="hot" href="{ds_path(lang)}#pred">{esc(u["own"])}</a>'
            f'<a href="{ds_path(lang)}">{esc(u["book"])}</a></div>'
            + cta_html(lang, "both") + footer(lang))
    return h + body


def sitemap_update():
    from build_journal import sitemap_block
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    blocks = re.findall(r"  <url>.*?</url>", sm, flags=re.S)
    keep = [b for b in blocks if "/mixbook/" not in re.search(r"<loc>(.*?)</loc>", b).group(1)]
    from datetime import date
    today = date.today().isoformat()
    add = [sitemap_block(mixbook_path(l), today, mixbook_path) for l in LANGS]
    add += [sitemap_block(ny_path(l), today, ny_path) for l in LANGS]
    add += [sitemap_block(ds_path(l), today, ds_path) for l in LANGS]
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
    for p in DS_PAGES:
        for suf in ("", "-z"):
            if not (ROOT / "mixbook" / "ds27" / f"{p}{suf}.webp").exists():
                sys.exit(f"missing mixbook/ds27/{p}{suf}.webp")
    for lang in LANGS:
        for book, fn in (("main", mixbook_path), ("ny", ny_path), ("ds", ds_path)):
            out = ROOT / fn(lang).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(build_page(lang, book), encoding="utf-8")
    for lang in LANGS:
        for n in range(1, 17):
            if not (ROOT / "mixbook" / "ds27" / "pred" / f"{lang}-{n}.jpg").exists():
                sys.exit(f"missing mixbook/ds27/pred/{lang}-{n}.jpg (run tools/render_ds27_pred.py)")
            out = ROOT / pred_path(lang, n).strip("/") / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(build_share(lang, n), encoding="utf-8")
    sitemap_update()
    print(f"OK: 3 books x {len(LANGS)} languages ({len(PAGES)} + {len(NY_PAGES)} + {len(DS_PAGES)} pages), sitemap updated")


if __name__ == "__main__":
    main()
