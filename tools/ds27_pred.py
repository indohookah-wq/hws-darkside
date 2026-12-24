"""2027 prediction cards for the Darkside New Year Mix Book 2027 (Alex, 18.12.2026).

The guest taps 🔮 next to the mix he ordered: the card opens (front: the book's cover art),
turns over to the prediction in the page language, and can be sent to WhatsApp. Each
prediction also has a small share page (/<lang>/mixbook/darkside-2027/<n>/) whose og:image
shows both sides of the card, so WhatsApp shows the card as a big picture.

Images (made once by tools/render_ds27_pred.py, committed):
  mixbook/ds27/card-front.webp            front of the card (630 x 880)
  mixbook/ds27/pred/<lang>-<n>.jpg         share picture, front + back side by side (1200 x 630)
"""
import html

NAMES = ["The Evergreen Tree", "Mulled Wine by the Fire", "Gingerbread House", "Snowball Truffle",
         "Santa's Strawberry Cake", "Frosted Pine Forest", "Candy Cane", "Sugar Plum Fairy",
         "Midnight Champagne", "First Sunrise Bellini", "Golden Mimosa", "Basil Mojito Toast",
         "Watermelon Sparkler", "Tropical Countdown", "New Dawn Lassi", "Strawberry Daiquiri"]

PRED = {
    "en": [
        "Like an evergreen, you stay bright all year. 2027 brings roots where you want them and new growth where you least expect it.",
        "Warm nights and warmer people. In 2027 someone will make you feel at home, far from home.",
        "What you build with your own hands in 2027 turns out sweeter than you planned.",
        "Stay cool and keep it soft. In 2027 one calm decision rolls into something big.",
        "Save room for something special: 2027 serves you a celebration you will talk about for years.",
        "Fresh air, clear head. In 2027 you take a new path, and it leads somewhere wild and wonderful.",
        "2027 comes in stripes: a little sweet, a little fresh, and always worth unwrapping.",
        "A little magic is on its way. In 2027 a dream you almost forgot starts coming true.",
        "When the clock strikes twelve, your luck strikes too. 2027 is the year your big idea takes off.",
        "The first light of 2027 is yours. Say yes to the early start: it changes everything.",
        "Golden news is coming in 2027. Keep your phone close and your plans bright.",
        "Fresh start, fresh crew. In 2027 you meet people who make every plan better.",
        "Your 2027 sparkles: one spontaneous yes lights up the whole year.",
        "Pack light. 2027 holds more sunsets, more islands and more stories with your name on them.",
        "Slow and sweet wins. In 2027 your patience turns into exactly what you were waiting for.",
        "Smile, celebrate, repeat. 2027 gives you a reason to dance at least once a week.",
    ],
    "id": [
        "Seperti pohon cemara, kamu tetap bersinar sepanjang tahun. 2027 membawa akar di tempat yang kamu mau dan pertumbuhan baru di tempat yang tak terduga.",
        "Malam yang hangat dan orang-orang yang lebih hangat lagi. Di 2027, seseorang akan membuatmu merasa di rumah, jauh dari rumah.",
        "Apa yang kamu bangun dengan tanganmu sendiri di 2027 akan jadi lebih manis dari rencanamu.",
        "Tetap tenang dan lembut. Di 2027, satu keputusan yang tenang akan bergulir jadi sesuatu yang besar.",
        "Sisakan ruang untuk sesuatu yang istimewa: 2027 menyajikan perayaan yang akan kamu ceritakan bertahun-tahun.",
        "Udara segar, pikiran jernih. Di 2027 kamu menempuh jalan baru, dan jalan itu membawamu ke tempat yang liar dan menakjubkan.",
        "2027 datang bergaris-garis: sedikit manis, sedikit segar, dan selalu layak dibuka.",
        "Sedikit keajaiban sedang dalam perjalanan. Di 2027, mimpi yang hampir kamu lupakan mulai jadi nyata.",
        "Saat jam berdentang dua belas kali, keberuntunganmu ikut datang. 2027 adalah tahun ide besarmu lepas landas.",
        "Cahaya pertama 2027 milikmu. Katakan ya pada awal yang lebih pagi: itu mengubah segalanya.",
        "Kabar emas akan datang di 2027. Simpan ponselmu dekat-dekat dan rencanamu tetap cerah.",
        "Awal baru, teman-teman baru. Di 2027 kamu bertemu orang-orang yang membuat setiap rencana jadi lebih baik.",
        "2027-mu berkilau: satu \u201cya\u201d yang spontan menerangi sepanjang tahun.",
        "Bawa barang secukupnya. 2027 menyimpan lebih banyak senja, lebih banyak pulau, dan lebih banyak cerita dengan namamu.",
        "Pelan dan manis pasti menang. Di 2027, kesabaranmu berubah jadi persis apa yang kamu tunggu.",
        "Tersenyum, rayakan, ulangi. 2027 memberimu alasan untuk berdansa setidaknya seminggu sekali.",
    ],
    "ru": [
        "Как вечнозелёная ель, ты сияешь круглый год. 2027 даст корни там, где ты хочешь, и новый рост там, где совсем не ждёшь.",
        "Тёплые вечера и ещё более тёплые люди. В 2027 кто-то подарит тебе чувство дома вдали от дома.",
        "То, что ты построишь своими руками в 2027, выйдет слаще, чем ты задумывал.",
        "Сохраняй спокойствие и мягкость. В 2027 одно спокойное решение превратится во что-то большое.",
        "Оставь место для особенного: 2027 подарит праздник, о котором ты будешь рассказывать годами.",
        "Свежий воздух, ясная голова. В 2027 ты выберешь новую дорогу, и она приведёт в дикое и прекрасное место.",
        "2027 будет полосатым: немного сладкого, немного свежего, и каждый день стоит развернуть.",
        "К тебе уже летит немного волшебства. В 2027 начнёт сбываться почти забытая мечта.",
        "Когда часы пробьют двенадцать, придёт и твоя удача. 2027 — год, когда твоя большая идея взлетит.",
        "Первый свет 2027 — твой. Скажи «да» раннему старту: он изменит всё.",
        "В 2027 придут золотые новости. Держи телефон рядом, а планы — яркими.",
        "Новый старт, новая компания. В 2027 ты встретишь людей, с которыми любой план становится лучше.",
        "Твой 2027 искрится: одно спонтанное «да» осветит весь год.",
        "Собирайся налегке. В 2027 будет больше закатов, больше островов и больше историй с твоим именем.",
        "Медленно и сладко — значит наверняка. В 2027 твоё терпение превратится именно в то, чего ты ждал.",
        "Улыбайся, празднуй, повторяй. 2027 даст повод танцевать хотя бы раз в неделю.",
    ],
    "fr": [
        "Comme un sapin toujours vert, tu restes lumineux toute l'année. 2027 t'apporte des racines là où tu le veux et de nouvelles pousses là où tu ne t'y attends pas.",
        "Des soirées chaleureuses et des gens encore plus chaleureux. En 2027, quelqu'un te fera te sentir chez toi, loin de chez toi.",
        "Ce que tu construis de tes propres mains en 2027 sera plus doux que prévu.",
        "Reste cool et tout en douceur. En 2027, une décision prise au calme fera boule de neige.",
        "Garde de la place pour quelque chose de spécial : 2027 te réserve une fête dont tu parleras pendant des années.",
        "Air frais, esprit clair. En 2027, tu prends un nouveau chemin qui te mène vers un lieu sauvage et merveilleux.",
        "2027 arrive en rayures : un peu sucré, un peu frais, et toujours bon à déballer.",
        "Un peu de magie est en route. En 2027, un rêve presque oublié commence à se réaliser.",
        "Quand sonnent les douze coups, ta chance sonne aussi. 2027 est l'année où ta grande idée décolle.",
        "La première lumière de 2027 est à toi. Dis oui au départ matinal : il change tout.",
        "Une nouvelle en or arrive en 2027. Garde ton téléphone près de toi et tes projets lumineux.",
        "Nouveau départ, nouvelle bande. En 2027, tu rencontres des gens qui rendent chaque projet meilleur.",
        "Ton 2027 pétille : un oui spontané illumine toute l'année.",
        "Voyage léger. 2027 te réserve plus de couchers de soleil, plus d'îles et plus d'histoires à ton nom.",
        "Lentement mais sûrement, et avec douceur. En 2027, ta patience devient exactement ce que tu attendais.",
        "Souris, célèbre, recommence. 2027 te donne une raison de danser au moins une fois par semaine.",
    ],
    "zh": [
        "像常青树一样，你全年都闪闪发光。2027年，你会在想扎根的地方扎根，也会在意想不到的地方迎来新的成长。",
        "温暖的夜晚，更温暖的人。2027年，会有人让你在远方也感到家的温暖。",
        "2027年，你亲手打造的东西，会比你计划的更甜。",
        "保持冷静，保持温柔。2027年，一个从容的决定会像雪球一样越滚越大。",
        "给特别的事留点位置：2027年会为你端上一场值得说上好几年的庆祝。",
        "空气清新，头脑清醒。2027年，你会踏上一条新路，它将带你去往狂野又美好的地方。",
        "2027年像一根拐杖糖：有点甜，有点清爽，每一天都值得拆开。",
        "一点魔法正在向你飞来。2027年，一个你几乎忘记的梦想开始成真。",
        "当钟声敲响十二下，你的好运也随之而来。2027年，是你的大想法起飞的一年。",
        "2027年的第一缕阳光属于你。勇敢地早点出发吧，它会改变一切。",
        "2027年，金色的好消息正在路上。手机别离身，计划要闪亮。",
        "新的开始，新的伙伴。2027年，你会遇见让每个计划都更精彩的人。",
        "你的2027年闪闪发光：一次说走就走的“好啊”，会照亮整整一年。",
        "轻装出发吧。2027年会有更多日落、更多海岛，还有更多以你为主角的故事。",
        "慢慢来，甜甜的，终会赢。2027年，你的耐心会变成你一直在等待的那件事。",
        "微笑，庆祝，再来一次。2027年，每周至少给你一个跳舞的理由。",
    ],
    "ja": [
        "常緑樹のように、あなたは一年中輝き続けます。2027年は、望む場所にしっかり根を張り、思いがけない場所で新しい芽が出る年。",
        "あたたかな夜と、もっとあたたかな人たち。2027年、遠く離れた場所で「ここが家だ」と思わせてくれる人に出会います。",
        "2027年、自分の手でつくり上げるものは、思っていたよりずっと甘い結果に。",
        "クールに、やわらかく。2027年、落ち着いて下したひとつの決断が、雪だるま式に大きなものへ。",
        "特別なもののために、少し余白を。2027年は、何年も語りたくなるお祝いがあなたを待っています。",
        "澄んだ空気に、クリアな頭。2027年、新しい道を選んだその先には、ワイルドで素晴らしい景色が待っています。",
        "2027年はキャンディケインみたいにストライプ模様。少し甘くて、少し爽やか。どの日も開けてみる価値あり。",
        "小さな魔法がこちらに向かっています。2027年、忘れかけていた夢が叶い始めます。",
        "時計が12時を打つとき、幸運もやってきます。2027年は、あなたの大きなアイデアが飛び立つ年。",
        "2027年最初の光はあなたのもの。早めのスタートに「イエス」を。それがすべてを変えます。",
        "2027年、黄金色のニュースが届きます。スマホはそばに、計画はいつも明るく。",
        "新しいスタートに、新しい仲間。2027年、どんな計画ももっと楽しくしてくれる人たちに出会います。",
        "あなたの2027年はキラキラ輝きます。思いつきの「いいね！」が一年じゅうを照らします。",
        "荷物は軽めに。2027年は、もっと多くの夕日と島々、そしてあなたが主役の物語が待っています。",
        "ゆっくり、甘く、それが勝ち。2027年、あなたの忍耐は、ずっと待っていたものそのものに変わります。",
        "笑って、祝って、くり返す。2027年は、少なくとも週に一度は踊りたくなる理由がやってきます。",
    ],
    "ar": [
        "مثل شجرة دائمة الخضرة، ستبقى مشرقًا طوال العام. يمنحك 2027 جذورًا حيث تريد، ونموًا جديدًا حيث لا تتوقع.",
        "ليالٍ دافئة وأشخاص أدفأ. في 2027 سيجعلك أحدهم تشعر وكأنك في بيتك، بعيدًا عن بيتك.",
        "ما تبنيه بيديك في 2027 سيكون أحلى مما خططت له.",
        "ابقَ هادئًا ولطيفًا. في 2027 سيكبر قرار واحد هادئ ليصبح شيئًا عظيمًا.",
        "اترك مكانًا لشيء مميز: يقدّم لك 2027 احتفالًا ستتحدث عنه لسنوات.",
        "هواء نقي وذهن صافٍ. في 2027 ستسلك طريقًا جديدًا يقودك إلى مكان جامح ورائع.",
        "يأتي 2027 مخططًا: قليل من الحلاوة، قليل من الانتعاش، ويستحق دائمًا أن تفتحه.",
        "قليل من السحر في طريقه إليك. في 2027 يبدأ حلم كدت تنساه بالتحقق.",
        "حين تدق الساعة الثانية عشرة، يدق الحظ بابك أيضًا. 2027 هو عام انطلاق فكرتك الكبيرة.",
        "أول ضوء في 2027 لك. قل نعم للبداية المبكرة، فهي تغيّر كل شيء.",
        "أخبار ذهبية قادمة في 2027. أبقِ هاتفك قريبًا وخططك مشرقة.",
        "بداية جديدة ورفقة جديدة. في 2027 ستلتقي بأشخاص يجعلون كل خطة أفضل.",
        "عامك 2027 يتلألأ: «نعم» واحدة عفوية تضيء العام كله.",
        "سافر خفيفًا. يحمل لك 2027 مزيدًا من الغروب، ومزيدًا من الجزر، ومزيدًا من الحكايات التي تحمل اسمك.",
        "البطء الحلو يفوز. في 2027 يتحول صبرك إلى ما كنت تنتظره بالضبط.",
        "ابتسم، احتفل، كرّر. يمنحك 2027 سببًا للرقص مرة واحدة على الأقل كل أسبوع.",
    ],
}

UI = {
    "en": dict(btn="🔮 2027 prediction", intro="Ordered a mix from this book? Tap 🔮 next to it and your 2027 prediction card opens right here, in your language.",
               tap="Tap the card to turn it", lbl="Your 2027 prediction", send="Send to WhatsApp",
               hint="Send it to yourself or to friends: the card arrives as a picture.", close="Close",
               book="Open the mix book", own="Get your own 2027 prediction", mix="Mix",
               share_t="My 2027 prediction · {name}",
               share="🔮 My 2027 prediction from HWS & Darkside, Bali\nMix {n} · {name}\n“{pred}”"),
    "id": dict(btn="🔮 Ramalan 2027", intro="Pesan mix dari buku ini? Ketuk 🔮 di sebelahnya, dan kartu ramalan 2027 terbuka di sini dalam bahasamu.",
               tap="Ketuk kartu untuk membaliknya", lbl="Ramalan 2027 untukmu", send="Kirim ke WhatsApp",
               hint="Kirim ke dirimu sendiri atau ke teman: kartunya sampai sebagai gambar.", close="Tutup",
               book="Buka mix book", own="Dapatkan ramalan 2027-mu", mix="Mix",
               share_t="Ramalan 2027-ku · {name}",
               share="🔮 Ramalan 2027-ku dari HWS & Darkside, Bali\nMix {n} · {name}\n“{pred}”"),
    "ru": dict(btn="🔮 Предсказание 2027", intro="Заказали микс из этой книги? Нажмите 🔮 рядом с ним, и карточка с предсказанием на 2027 год откроется прямо здесь, на вашем языке.",
               tap="Нажмите на карточку, чтобы перевернуть", lbl="Твоё предсказание на 2027", send="Отправить в WhatsApp",
               hint="Отправьте себе или друзьям: карточка придёт картинкой.", close="Закрыть",
               book="Открыть микс-бук", own="Получить своё предсказание на 2027", mix="Микс",
               share_t="Моё предсказание на 2027 · {name}",
               share="🔮 Моё предсказание на 2027 от HWS & Darkside, Бали\nМикс {n} · {name}\n«{pred}»"),
    "fr": dict(btn="🔮 Prédiction 2027", intro="Vous avez commandé un mélange de ce livre ? Touchez 🔮 à côté, et votre carte de prédiction 2027 s'ouvre ici, dans votre langue.",
               tap="Touchez la carte pour la retourner", lbl="Ta prédiction pour 2027", send="Envoyer sur WhatsApp",
               hint="Envoyez-la à vous-même ou à vos amis : la carte arrive en image.", close="Fermer",
               book="Ouvrir le carnet de mélanges", own="Obtenir ma prédiction 2027", mix="Mélange",
               share_t="Ma prédiction 2027 · {name}",
               share="🔮 Ma prédiction 2027 de HWS & Darkside, Bali\nMélange {n} · {name}\n« {pred} »"),
    "zh": dict(btn="🔮 2027 预言", intro="点了这本册子里的口味？点一下旁边的 🔮，你的 2027 预言卡就会用你的语言在这里打开。",
               tap="点击卡片翻面", lbl="你的 2027 预言", send="发送到 WhatsApp",
               hint="发给自己或朋友：卡片会以图片形式送达。", close="关闭",
               book="打开口味册", own="领取你的 2027 预言", mix="口味",
               share_t="我的 2027 预言 · {name}",
               share="🔮 我在巴厘岛 HWS & Darkside 抽到的 2027 预言\n口味 {n} · {name}\n“{pred}”"),
    "ja": dict(btn="🔮 2027年の予言", intro="この本のミックスを注文しましたか？横の🔮をタップすると、2027年の予言カードがあなたの言語でここに開きます。",
               tap="カードをタップして裏返す", lbl="あなたの2027年の予言", send="WhatsAppで送る",
               hint="自分や友だちに送れます。カードは画像で届きます。", close="閉じる",
               book="ミックスブックを開く", own="自分の2027年の予言を見る", mix="ミックス",
               share_t="私の2027年の予言 · {name}",
               share="🔮 バリのHWS & Darksideで引いた2027年の予言\nミックス {n} · {name}\n「{pred}」"),
    "ar": dict(btn="🔮 توقّع 2027", intro="طلبت خلطة من هذا الكتاب؟ اضغط 🔮 بجانبها وستُفتح بطاقة توقّعك لعام 2027 هنا بلغتك.",
               tap="اضغط على البطاقة لقلبها", lbl="توقّعك لعام 2027", send="أرسل عبر واتساب",
               hint="أرسلها لنفسك أو لأصدقائك: تصل البطاقة كصورة.", close="إغلاق",
               book="افتح كتاب الخلطات", own="احصل على توقّعك لعام 2027", mix="الخلطة",
               share_t="توقّعي لعام 2027 · {name}",
               share="🔮 توقّعي لعام 2027 من HWS & Darkside، بالي\nالخلطة {n} · {name}\n«{pred}»"),
}

GOLD = "#d8b36a"
SERIF = {"zh": '"Noto Serif CJK SC","Noto Serif SC",serif', "ja": '"Noto Serif CJK JP","Noto Serif JP",serif',
         "ar": '"Noto Naskh Arabic","DejaVu Sans",serif'}

# Card back, sized in em where 1em = 1 mm of a 63 x 88 mm card. The wrapper sets font-size.
CARD_CSS = f"""
.pcb{{position:relative;width:63em;height:88em;overflow:hidden;color:#f3efe6;border-radius:2.6em;
  background:radial-gradient(ellipse at 50% 38%,#20212b 0,#0d0e14 55%,#050508 100%);font-family:Montserrat,"Manrope",Arial,sans-serif;text-align:center}}
.pcb .fl{{position:absolute;color:rgba(255,255,255,.07);line-height:1}}
.pcb .k{{position:absolute;top:2.63em;left:0;right:0;font-weight:700;font-size:1.75em;letter-spacing:.36em;padding-left:.36em;color:{GOLD};direction:ltr}}
.pcb .nu{{position:absolute;top:9.6em;left:50%;margin-left:-4.3em;width:8.6em;height:8.6em;border:.35em solid #f3efe6;border-radius:50%;
  display:flex;align-items:center;justify-content:center;font-weight:800;font-size:1em}}
.pcb .nu b{{font-size:3.6em;line-height:1;font-family:"Archivo Black",Montserrat,Arial,sans-serif}}
.pcb .nm{{position:absolute;top:20.4em;left:4em;right:4em;font-family:"Archivo Black",Montserrat,Arial,sans-serif;font-weight:800;
  font-size:1em;text-transform:uppercase;direction:ltr}}
.pcb .nm span{{font-size:3.7em;line-height:1.12;letter-spacing:.02em}}
.pcb .ru{{position:absolute;top:33.6em;left:50%;width:16em;margin-left:-8em;height:.3em;background:linear-gradient(90deg,transparent,{GOLD},transparent)}}
.pcb .lb{{position:absolute;top:21.28em;left:0;right:0;font-weight:700;font-size:1.72em;letter-spacing:.3em;padding-left:.3em;color:#cfc7b8;text-transform:uppercase}}
.pcb .pr{{position:absolute;top:41em;left:5.2em;right:5.2em;height:30em;display:flex;align-items:center;justify-content:center}}
.pcb .pr span{{font:italic 500 3.35em/1.38 Lora,Georgia,"Times New Roman",serif;color:#fbf6ea}}
.pcb .ft{{position:absolute;left:5em;right:5em;bottom:4.2em;border-top:.2em solid rgba(216,179,106,.45);padding-top:2.2em;direction:ltr}}
.pcb .ft b{{display:block;font-size:2em;color:#fff;letter-spacing:.02em}}
.pcb .ft i{{display:block;font-style:normal;font-size:1.65em;color:{GOLD};margin-top:.5em;letter-spacing:.08em}}
.pcb.cjk .pr span{{font-style:normal;font-weight:500;font-size:3.1em;line-height:1.55}}
.pcb.ar .pr span{{font-style:normal;font-size:3.2em;line-height:1.6;direction:rtl}}
.pcb.ar .lb,.pcb.cjk .lb{{letter-spacing:.08em;padding-left:0;font-size:2em;top:18.3em}}
"""

FLAKES = [(6, 10, 9), (54, 6, 12), (58, 49, 8), (3, 52, 10), (49, 69, 7), (10, 30, 6), (55, 28, 6)]


def back_html(lang, n):
    """n is 1-based."""
    u = UI[lang]
    cls = "pcb" + (" cjk" if lang in ("zh", "ja") else " ar" if lang == "ar" else "")
    fam = f' style="font-family:{SERIF[lang]}"' if lang in SERIF else ""
    fl = "".join(f'<span class="fl" style="left:{x / (s * .35):.2f}em;top:{y / (s * .35):.2f}em;font-size:{s * .35:.2f}em">❄</span>' for x, y, s in FLAKES)
    return (f'<div class="{cls}">{fl}<div class="k">NEW YEAR MIX BOOK 2027</div>'
            f'<div class="nu"><b>{n}</b></div><div class="nm"><span>{html.escape(NAMES[n - 1])}</span></div><div class="ru"></div>'
            f'<div class="lb">{html.escape(u["lbl"])}</div>'
            f'<div class="pr"><span{fam}>{html.escape(PRED[lang][n - 1])}</span></div>'
            f'<div class="ft"><b><span class="hx">HWS &amp; Darkside</span> Lounge Bar</b><i>KUTA · SEMINYAK · BALI · hws-darkside.com</i></div></div>')


MODAL_CSS = """
.pred-intro{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin:10px 0 14px}
.pred-btn{display:inline-block;margin-top:8px;border:1px solid rgba(255,255,255,.62);background:rgba(8,7,14,.6);
  color:#fff;border-radius:999px;padding:7px 11px;font-weight:600;font-size:13px;line-height:1.2;font-family:inherit;cursor:pointer;white-space:nowrap}
.pc-ov{position:fixed;inset:0;z-index:60;background:rgba(3,3,6,.92);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:16px}
.pc-ov[hidden]{display:none}
.pc-wrap{width:min(78vw,330px,calc((100vh - 230px)*63/88));width:min(78vw,330px,calc((100svh - 230px)*63/88));container-type:inline-size;perspective:1400px}
.pc-in{position:relative;width:100%;aspect-ratio:63/88;transform-style:preserve-3d;transition:transform .9s cubic-bezier(.3,.1,.2,1);cursor:pointer}
.pc-in.flip{transform:rotateY(180deg)}
.pc-f,.pc-b{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:4.1cqw;overflow:hidden;
  box-shadow:0 20px 60px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.25)}
.pc-f img{display:block;width:100%;height:100%}
.pc-b{transform:rotateY(180deg)}
.pc-b .pcb{font-size:calc(100cqw / 63);border-radius:0}
.pc-tap{color:#c3bcd2;font-size:13px;margin:0}
.pc-act{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}
.pc-act a,.pc-act button{border-radius:999px;padding:11px 18px;font-weight:700;font-size:15px;line-height:1.2;font-family:inherit;text-decoration:none;cursor:pointer;border:1px solid var(--line);
  background:var(--panel);color:var(--text)}
.pc-act .wa{background:rgba(8,7,14,.75);border-color:rgba(255,255,255,.62);color:#fff}
.pc-hint{color:#c3bcd2;font-size:12.5px;margin:0;text-align:center;max-width:330px}
@media (prefers-reduced-motion:reduce){.pc-in{transition:none}}
"""

MODAL_JS = r"""
(()=>{const ov=document.getElementById('pcOv');if(!ov)return;const D=JSON.parse(document.getElementById('pcData').textContent);
const inn=ov.querySelector('.pc-in'),bk=ov.querySelector('.pc-b'),wa=ov.querySelector('.wa');let t=null;
let cur=0;const trk=(a,p)=>{try{if(window.hwsTrack)hwsTrack(a,p)}catch(e){}};
function open(n){const d=D[n-1];cur=n;trk('prediction_open',{mix:n});bk.replaceChildren(document.getElementById('pcb'+n).content.cloneNode(true));
  wa.href='https://wa.me/?text='+encodeURIComponent(d.t+'\n'+d.u);inn.classList.remove('flip');ov.hidden=false;document.body.style.overflow='hidden';
  clearTimeout(t);t=setTimeout(()=>inn.classList.add('flip'),900);ov.querySelector('.pc-x').focus()}
function close(){ov.hidden=true;clearTimeout(t);document.body.style.overflow=''}
document.querySelectorAll('[data-pred]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();open(+b.dataset.pred)}));
wa.addEventListener('click',()=>trk('share',{method:'whatsapp',content_type:'prediction',item_id:String(cur)}));
inn.addEventListener('click',()=>{clearTimeout(t);inn.classList.toggle('flip')});
ov.querySelector('.pc-x').onclick=close;ov.addEventListener('click',e=>{if(e.target===ov)close()});
addEventListener('keydown',e=>{if(!ov.hidden&&e.key==='Escape')close()});
const h=/pred=(\d+)/.exec(window.__pcHash||location.hash);if(h&&+h[1]>=1&&+h[1]<=16)open(+h[1]);})();
"""
