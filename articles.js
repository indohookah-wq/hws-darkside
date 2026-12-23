/* HWS & Darkside — journal articles, 5 languages.
   Block types: ["h", text] ["p", html] ["facts", [[label, value]...]] ["img", file, caption, "poster"|"wide"]
   ["quote", text, who] ["tip", html] ["list", [html...]] ["faq", [[q, a]...]] ["cta", title, text] */
(function () {
const A = {
en: {
  "journal.intro": "Straight answers to what guests ask Google before they come: prices, where to go at night, and what is actually in the bowl.",
  "article.toc": "In this story", "article.faq": "Quick answers", "article.min": "min read",
  art: {
  "hookah-kuta": { img: "j-hookah", card: "j-hookah-card", meta: "Guide · 5 min read",
    title: "Hookah in Kuta, 2026: prices, hours and what you get",
    desc: "What a bowl costs on Bali, how late lounges stay open, and how to order the strength you like.",
    lead: "Most people search for this an hour before they want to sit down. So here is the short version first, and the details after.",
    body: [
      ["facts", [["Open", "Daily 15:00 – 03:00"], ["Average bill", "from IDR 250,000 / person"], ["Where", "Jl. Pantai Kuta, Kuta"], ["Rating", "★ {kr} · {kn} Google reviews"]]],
      ["h", "What a hookah costs on Bali"],
      ["p", "Prices on the island depend on where you sit. Beach bars and street cafés are the cheapest, premium lounges with heavy tobacco and a dedicated hookah master cost more, and delivery to a villa sits in between. Before you go anywhere, ask what is included: the bowl, the coals refresh, a fresh mouth tip, and how long the bowl is meant to last."],
      ["p", "With us an evening usually comes to <b>IDR 250,000 per person and up</b>, with drinks. Message us on WhatsApp and the team will send the current menu with prices."],
      ["h", "What is in the bowl"],
      ["p", "We pack <b>Darkside</b>, a dense, dark-leaf tobacco known for strong, clean flavour. That is why your master starts by asking one question: <i>how strong do you like it?</i> Light mixes are softened with fruit-forward leaf; strong ones keep more of the dark."],
      ["quote", "The hookah is excellent, and they asked right away what strength I wanted. That alone earns a plus.", "Natalia K., Google review"],
      ["h", "Hookah and cocktail, together"],
      ["img", "j-combo", "Hookah & Cocktail Combo: a bowl and a drink, one order.", "poster"],
      ["p", "Most guests pair a bowl with something cold. Ask the bar for the <b>Hookah & Cocktail Combo</b>, and keep the loyalty card: <b>every sixth hookah is on us</b>."],
      ["h", "How late you can stay"],
      ["p", "We open at 15:00 and the last guests leave at 03:00, every day. Early evening is quiet and good for laptops; after 22:00 the music gets louder and the big tables fill up."],
      ["tip", "Coming as a group of four or more on Friday or Saturday? Book the table on WhatsApp so a big sofa is waiting."],
      ["faq", [
        ["How much is a hookah in Kuta?", "It depends on the venue and the tobacco. Ask for the current menu on WhatsApp; an evening with us is usually from IDR 250,000 per person with drinks."],
        ["Can I choose how strong it is?", "Yes. The master asks before packing and can make it lighter or stronger during the session."],
        ["Do you take cards?", "Yes, cards and NFC payments, as well as cash."],
        ["Is there Wi-Fi?", "Free Wi-Fi throughout the lounge."]]],
      ["cta", "Your table on Jl. Pantai Kuta", "Tell us the time and how many of you are coming. We will have the bowl ready."]
    ] },
  "kuta-night": { img: "j-night", card: "j-night-card", meta: "Route · 4 min read",
    title: "Kuta at night: from sunset to 3 a.m.",
    desc: "A simple evening plan for Kuta: the beach at golden hour, dinner, a slow bowl and, if you want, the clubs.",
    lead: "Kuta is the part of Bali that never really goes to sleep. Here is one easy way to spend the night there without a single long drive.",
    body: [
      ["facts", [["Sunset", "≈ 18:00 – 18:30"], ["Walk to the beach", "Jl. Pantai Kuta"], ["Getting around", "Grab, Gojek, on foot"], ["We close", "03:00"]]],
      ["h", "17:30 · Golden hour on Kuta Beach"],
      ["p", "Kuta faces west, so the sun goes down straight into the ocean. Take off your shoes, find a spot on the sand and watch the surfers catch the last sets. On Bali the sun sets around six all year, so there is no need to rush."],
      ["h", "19:00 · Dinner"],
      ["p", "Walk along Jl. Pantai Kuta for anything from a mall food court to a local warung. Try nasi campur, sate lilit or a fresh coconut. Prices in a warung are a fraction of those in a tourist restaurant."],
      ["h", "21:00 · A slow bowl"],
      ["p", "This is where we come in. Bean bags on the terrace, low tables inside, a Darkside bowl packed to your strength. Cocktails go well with it: ask about the <b>3+1 cocktail set</b>, buy three and the fourth is free."],
      ["img", "j-cocktails", "Tropical Cocktail Collective: buy three, get the fourth free.", "poster"],
      ["h", "00:00 · Louder, or stay put"],
      ["p", "If you want to dance, the clubs on Jl. Legian are a short ride away. If not, stay: we are open until three, the playlist gets better after midnight and the sofas do not get any less comfortable."],
      ["h", "For couples"],
      ["p", "Swap the clubs for a late walk on the beach and ask us for a corner sofa. One bowl, two hoses, nobody in a hurry."],
      ["img", "j-door", "The lit door on Jl. Pantai Kuta. Open daily until 03:00.", "wide"],
      ["tip", "Traffic on Jl. Pantai Kuta is slow after sunset. If you are coming from Seminyak or Canggu, leave a little earlier or take a bike taxi on Gojek or Grab."],
      ["faq", [
        ["Is Kuta worth visiting at night?", "Yes, if you like beaches, street food and late venues close together. Everything on this route is a few minutes apart."],
        ["What is open late in Kuta?", "Bars and clubs on Jl. Legian, plus lounges like ours until 03:00."],
        ["Is it safe to walk at night?", "The main streets are busy and lit. Keep your phone and bag close, as you would in any nightlife area."]]],
      ["cta", "Make us your 21:00 stop", "Send the time on WhatsApp and we will keep a table for you."]
    ] },
  "hookah-shisha-tea": { img: "j-tea", card: "j-tea-card", meta: "Explained · 5 min read",
    title: "Hookah, shisha, nargile: what is the difference?",
    desc: "One pipe, many names. What is really in the bowl, how it is heated, and why we pour tea next to it.",
    lead: "Hookah, shisha, nargile, hubbly-bubbly. You can order any of them with us and get the same thing. The names just travelled different roads.",
    body: [
      ["h", "One pipe, many names"],
      ["list", ["<b>Hookah</b> comes from India, from the Hindi word <i>huqqa</i>. It is what most English speakers say.",
        "<b>Shisha</b> comes from the Persian word for glass, <i>shisheh</i>. It is used across the Arab world, the UK and Southeast Asia, including Bali.",
        "<b>Nargile</b> comes from <i>nargil</i>, coconut, because the first water bases were made from coconut shells. It is the word in Turkey and the Levant."]],
      ["p", "So the difference between a hookah and a shisha is geography, not the pipe."],
      ["h", "What is in the bowl"],
      ["p", "Flavoured tobacco leaf mixed with glycerin and molasses or honey. We use <b>Darkside</b>, made from darker, stronger leaf than classic sweet shisha, so the flavour lasts and stays clean."],
      ["p", "The bowl is heated by <b>natural coconut-shell coals</b>, not quick-light tablets. Indonesia is one of the world's biggest makers of them, so ours come from close by."],
      ["h", "Does shisha have nicotine?"],
      ["p", "Yes. Shisha tobacco contains nicotine, and the water does not filter it out. A long session also means a lot of smoke: the World Health Organization notes that one hour of hookah can mean inhaling far more smoke than a single cigarette. We serve guests over 18 only, and we are always happy to make your bowl lighter."],
      ["h", "Why we pour tea"],
      ["img", "j-cloud", "Tea & Cloud Harmony Set: a bowl and a pot of Chinese tea.", "poster"],
      ["p", "Hot tea and a hookah is the oldest pairing there is, from Istanbul tea houses to Chinese tea rooms. Warm tea keeps your mouth from drying out and resets your taste between puffs."],
      ["p", "Our <b>Tea & Cloud Harmony Set</b> puts a bowl next to a pot of Chinese tea: roasted Da Hong Pao oolong, earthy pu-erh, or jasmine pearls that open in the water. Ask the master which tea goes with your mix."],
      ["tip", "Dark, strong mixes go well with roasted oolong or pu-erh. Fruity, light mixes go well with jasmine or green tea."],
      ["faq", [
        ["Is hookah the same as shisha?", "Yes. It is the same water pipe; the names come from different languages."],
        ["Is shisha safer than cigarettes?", "No. It contains nicotine and produces a lot of smoke. If you smoke, a lighter bowl and shorter sessions are kinder to you."],
        ["What does shisha taste like?", "Like the flavour you choose, from mango and berries to mint and tea, on a soft tobacco base."]]],
      ["cta", "Try a bowl with tea", "Ask for the Tea & Cloud Harmony Set when you book."]
    ] }
  } },

ru: {
  "journal.intro": "Честные ответы на то, что гости гуглят перед визитом: цены, куда пойти ночью и что на самом деле в чаше.",
  "article.toc": "В статье", "article.faq": "Коротко о главном", "article.min": "мин",
  art: {
  "hookah-kuta": { img: "j-hookah", card: "j-hookah-card", meta: "Гид · 5 мин",
    title: "Кальян в Куте в 2026: цены, часы работы и что входит",
    desc: "Сколько стоит кальян на Бали, до скольки работают лаунжи и как заказать нужную крепость.",
    lead: "Обычно это гуглят за час до того, как хочется сесть. Поэтому сначала коротко, а подробности ниже.",
    body: [
      ["facts", [["Открыто", "Ежедневно 15:00 – 03:00"], ["Средний чек", "от 250 000 Rp на человека"], ["Где", "Jl. Pantai Kuta, Кута"], ["Рейтинг", "★ {kr} · отзывы в Google: {kn}"]]],
      ["h", "Сколько стоит кальян на Бали"],
      ["p", "Цена на острове зависит от места. Дешевле всего в пляжных барах и уличных кафе, дороже в премиальных лаунжах с крепким табаком и отдельным кальянщиком, доставка на виллу где-то посередине. Прежде чем заказывать, уточните, что входит: чаша, замена углей, новый мундштук и сколько примерно курится забивка."],
      ["p", "У нас вечер обычно выходит <b>от 250 000 Rp на человека</b> с напитками. Напишите в WhatsApp, и команда пришлёт актуальное меню с ценами."],
      ["h", "Что в чаше"],
      ["p", "Мы забиваем <b>Darkside</b>: плотный тёмный лист с насыщенным чистым вкусом. Поэтому мастер сначала задаёт один вопрос: <i>какую крепость любите?</i> В лёгких миксах тёмный лист смягчают фруктовым, в крепких его оставляют больше."],
      ["quote", "Кальян прекрасный, уточнили сразу, какая нужна крепость, — за это сразу плюсик.", "Наталья К., отзыв в Google"],
      ["h", "Кальян и коктейль вместе"],
      ["img", "j-combo", "Hookah & Cocktail Combo: кальян и напиток одним заказом.", "poster"],
      ["p", "Большинство гостей берут к кальяну что-то холодное. Спросите у бара <b>Hookah & Cocktail Combo</b> и сохраните карту лояльности: <b>каждый шестой кальян бесплатно</b>."],
      ["h", "До скольки можно сидеть"],
      ["p", "Открываемся в 15:00, последние гости уходят в 03:00, каждый день. Ранним вечером тихо и удобно с ноутбуком, после 22:00 музыка громче и большие столы заполняются."],
      ["tip", "Идёте компанией от четырёх человек в пятницу или субботу? Забронируйте стол в WhatsApp, и большой диван будет ждать."],
      ["faq", [
        ["Сколько стоит кальян в Куте?", "Зависит от заведения и табака. Попросите актуальное меню в WhatsApp; вечер у нас обычно от 250 000 Rp на человека с напитками."],
        ["Можно выбрать крепость?", "Да. Мастер спрашивает до забивки и может сделать легче или крепче прямо по ходу."],
        ["Можно оплатить картой?", "Да, картой и NFC, наличные тоже принимаем."],
        ["Есть Wi-Fi?", "Бесплатный Wi-Fi во всём лаунже."]]],
      ["cta", "Ваш стол на Jl. Pantai Kuta", "Напишите время и сколько вас будет. Кальян будет готов к приходу."]
    ] },
  "kuta-night": { img: "j-night", card: "j-night-card", meta: "Маршрут · 4 мин",
    title: "Кута ночью: от заката до трёх утра",
    desc: "Простой план вечера в Куте: пляж на закате, ужин, неспешный кальян и, если хочется, клубы.",
    lead: "Кута — часть Бали, которая толком не ложится спать. Вот простой способ провести здесь ночь без долгих поездок.",
    body: [
      ["facts", [["Закат", "≈ 18:00 – 18:30"], ["До пляжа", "пешком по Jl. Pantai Kuta"], ["Передвижение", "Grab, Gojek, пешком"], ["Мы закрываемся", "в 03:00"]]],
      ["h", "17:30 · Золотой час на пляже Кута"],
      ["p", "Кута смотрит на запад, поэтому солнце садится прямо в океан. Снимите обувь, найдите место на песке и посмотрите, как сёрферы ловят последние волны. На Бали солнце круглый год садится около шести, так что спешить некуда."],
      ["h", "19:00 · Ужин"],
      ["p", "Прогуляйтесь по Jl. Pantai Kuta: тут есть всё, от фудкорта в торговом центре до местного варунга. Попробуйте наси чампур, сате лилит или свежий кокос. В варунге цены в разы ниже, чем в туристическом ресторане."],
      ["h", "21:00 · Неспешный кальян"],
      ["p", "Тут появляемся мы. Бинбэги на террасе, низкие столы внутри, Darkside с нужной вам крепостью. С кальяном хорошо идут коктейли: спросите про <b>сет 3+1</b>, берёте три, четвёртый бесплатно."],
      ["img", "j-cocktails", "Tropical Cocktail Collective: три коктейля и четвёртый в подарок.", "poster"],
      ["h", "00:00 · Громче или остаться"],
      ["p", "Если хочется танцевать, клубы на Jl. Legian в паре минут езды. Если нет, оставайтесь: мы работаем до трёх, после полуночи плейлист только лучше, а диваны не становятся менее удобными."],
      ["h", "Для пар"],
      ["p", "Замените клубы ночной прогулкой по пляжу и попросите угловой диван. Один кальян, две трубки, никто никуда не торопится."],
      ["img", "j-door", "Светящаяся дверь на Jl. Pantai Kuta. Открыто каждый день до 03:00.", "wide"],
      ["tip", "После заката на Jl. Pantai Kuta пробки. Если едете из Семиньяка или Чангу, выезжайте пораньше или берите байк-такси в Gojek или Grab."],
      ["faq", [
        ["Стоит ли ехать в Куту вечером?", "Да, если любите пляж, уличную еду и поздние заведения рядом друг с другом. Всё на этом маршруте в паре минут."],
        ["Что открыто допоздна в Куте?", "Бары и клубы на Jl. Legian и лаунжи вроде нашего до 03:00."],
        ["Безопасно ли гулять ночью?", "Главные улицы людные и освещены. Держите телефон и сумку при себе, как в любом тусовочном районе."]]],
      ["cta", "Сделайте нас остановкой на 21:00", "Напишите время в WhatsApp, и мы придержим для вас стол."]
    ] },
  "hookah-shisha-tea": { img: "j-tea", card: "j-tea-card", meta: "Разбор · 5 мин",
    title: "Кальян, шиша, наргиле: в чём разница?",
    desc: "Одна трубка, много имён. Что на самом деле в чаше, чем её греют и зачем мы наливаем к ней чай.",
    lead: "Кальян, шиша, хука, наргиле. Закажите у нас любое и получите одно и то же. Просто названия пришли разными дорогами.",
    body: [
      ["h", "Одна трубка, много имён"],
      ["list", ["<b>Hookah (хука)</b> пришло из Индии, от хинди <i>huqqa</i>. Так говорит большинство англоязычных гостей.",
        "<b>Шиша</b> — от персидского <i>shisheh</i>, «стекло». Так говорят в арабском мире, Британии и Юго-Восточной Азии, в том числе на Бали.",
        "<b>Наргиле</b> — от <i>nargil</i>, «кокос»: первые колбы делали из скорлупы кокоса. Так говорят в Турции и на Ближнем Востоке.",
        "<b>Кальян</b> — персидское <i>qalyān</i>, слово, которое прижилось в русском языке."]],
      ["p", "Так что разница между кальяном и шишей в географии, а не в самой трубке."],
      ["h", "Что в чаше"],
      ["p", "Ароматизированный табачный лист с глицерином и патокой или мёдом. Мы используем <b>Darkside</b> из более тёмного и крепкого листа, чем классическая сладкая шиша, поэтому вкус держится дольше и остаётся чистым."],
      ["p", "Чашу греют <b>натуральные угли из кокосовой скорлупы</b>, а не быстроразжигаемые таблетки. Индонезия — один из крупнейших производителей таких углей в мире, так что наши везут недалеко."],
      ["h", "Есть ли в шише никотин?"],
      ["p", "Да. В табаке для кальяна есть никотин, и вода его не отфильтровывает. Долгая сессия — это ещё и много дыма: по данным Всемирной организации здравоохранения, за час кальяна вдыхается гораздо больше дыма, чем от одной сигареты. Мы обслуживаем только гостей старше 18 лет и всегда рады сделать забивку легче."],
      ["h", "Зачем мы наливаем чай"],
      ["img", "j-cloud", "Tea & Cloud Harmony Set: кальян и чайник китайского чая.", "poster"],
      ["p", "Горячий чай и кальян — самая старая пара на свете, от стамбульских чайхан до китайских чайных. Тёплый чай не даёт пересохнуть во рту и освежает вкус между затяжками."],
      ["p", "Наш <b>Tea & Cloud Harmony Set</b> — это кальян и чайник китайского чая: прожаренный улун Да Хун Пао, землистый пуэр или жасминовые жемчужины, которые раскрываются в воде. Спросите мастера, какой чай подойдёт к вашему миксу."],
      ["tip", "К тёмным крепким миксам хорошо идут прожаренный улун или пуэр. К фруктовым и лёгким — жасминовый или зелёный."],
      ["faq", [
        ["Кальян и шиша — это одно и то же?", "Да. Это одна и та же трубка с водой, названия пришли из разных языков."],
        ["Шиша безопаснее сигарет?", "Нет. В ней есть никотин и много дыма. Если курите, лёгкая забивка и короткие сессии щадят вас больше."],
        ["Какой вкус у шиши?", "Тот, что выберете: от манго и ягод до мяты и чая, на мягкой табачной основе."]]],
      ["cta", "Попробуйте кальян с чаем", "При бронировании попросите Tea & Cloud Harmony Set."]
    ] }
  } },

zh: {
  "journal.intro": "客人来之前常在 Google 上搜索的问题，我们直接回答：价格、晚上去哪儿，以及烟碗里到底装了什么。",
  "article.toc": "本文内容", "article.faq": "快速问答", "article.min": "分钟阅读",
  art: {
  "hookah-kuta": { img: "j-hookah", card: "j-hookah-card", meta: "指南 · 5 分钟阅读",
    title: "2026 年库塔水烟：价格、营业时间与套餐内容",
    desc: "巴厘岛一份水烟多少钱、酒廊营业到几点，以及如何点到合适的浓度。",
    lead: "大多数人都是在想坐下来的前一小时才搜索这个问题。所以先给简短答案，细节在后面。",
    body: [
      ["facts", [["营业时间", "每天 15:00 – 03:00"], ["人均消费", "每人 250,000 印尼盾起"], ["地址", "Jl. Pantai Kuta，库塔"], ["评分", "★ {kr} · {kn} 条 Google 评价"]]],
      ["h", "巴厘岛水烟的价格"],
      ["p", "岛上的价格取决于你坐在哪里。海滩酒吧和街边咖啡馆最便宜；使用浓烈烟草并配有专属水烟师的高端酒廊更贵；送到别墅的外送介于两者之间。点单前先问清楚包含什么：烟碗、换炭、新的烟嘴，以及一碗大约能抽多久。"],
      ["p", "在我们这里，含饮品的一晚通常 <b>每人 250,000 印尼盾起</b>。通过 WhatsApp 联系我们，团队会发送最新的价目表。"],
      ["h", "烟碗里装的是什么"],
      ["p", "我们使用 <b>Darkside</b>：一种浓密的深色烟叶，以浓郁而纯净的味道著称。所以水烟师会先问你一个问题：<i>喜欢多浓？</i> 淡味配方会加入果香型烟叶来柔化，浓味配方则保留更多深色烟叶。"],
      ["quote", "水烟非常好，一开始就问了想要的浓度，这一点加分。", "Natalia K.，Google 评价"],
      ["h", "水烟配鸡尾酒"],
      ["img", "j-combo", "Hookah & Cocktail Combo：一份水烟加一杯饮品，一次点齐。", "poster"],
      ["p", "大多数客人会配一杯冰饮。向吧台询问 <b>Hookah & Cocktail Combo</b>，并保留会员卡：<b>每第六份水烟免费</b>。"],
      ["h", "可以待到几点"],
      ["p", "我们每天 15:00 开门，最后一批客人 03:00 离开。傍晚很安静，适合带笔记本工作；22:00 以后音乐变大，大桌也会坐满。"],
      ["tip", "周五或周六四人以上一起来？请提前通过 WhatsApp 订位，大沙发会为你留着。"],
      ["faq", [
        ["库塔的水烟多少钱？", "取决于场所和烟草。可在 WhatsApp 上索取最新菜单；在我们这里，含饮品的一晚通常每人 250,000 印尼盾起。"],
        ["可以选择浓度吗？", "可以。水烟师在装碗前会询问，过程中也可以调淡或调浓。"],
        ["可以刷卡吗？", "可以，支持银行卡和 NFC 支付，也收现金。"],
        ["有 Wi-Fi 吗？", "整个酒廊都有免费 Wi-Fi。"]]],
      ["cta", "Jl. Pantai Kuta 上的专属座位", "告诉我们时间和人数，我们会提前备好水烟。"]
    ] },
  "kuta-night": { img: "j-night", card: "j-night-card", meta: "路线 · 4 分钟阅读",
    title: "库塔之夜：从日落到凌晨三点",
    desc: "库塔的简单夜晚计划：黄金时刻的海滩、晚餐、一碗慢慢抽的水烟，想去的话再去夜店。",
    lead: "库塔是巴厘岛上从不真正入睡的地方。这里有一条轻松的夜晚路线，全程不用长途奔波。",
    body: [
      ["facts", [["日落", "约 18:00 – 18:30"], ["步行到海滩", "Jl. Pantai Kuta"], ["交通", "Grab、Gojek、步行"], ["我们打烊", "03:00"]]],
      ["h", "17:30 · 库塔海滩的黄金时刻"],
      ["p", "库塔面朝西方，太阳直接落入大海。脱掉鞋子，在沙滩上找个位置，看冲浪者赶最后几道浪。巴厘岛全年日落都在六点左右，不必着急。"],
      ["h", "19:00 · 晚餐"],
      ["p", "沿着 Jl. Pantai Kuta 走一走，从商场美食广场到本地小吃店（warung）应有尽有。试试什锦饭（nasi campur）、巴厘鱼肉沙爹（sate lilit）或一个新鲜椰子。小吃店的价格只是游客餐厅的零头。"],
      ["h", "21:00 · 一碗慢慢抽的水烟"],
      ["p", "这就轮到我们了。露台上的懒人沙发、室内的矮桌，一碗按你口味浓度装好的 Darkside。鸡尾酒和水烟很搭：问问 <b>3+1 鸡尾酒套餐</b>，买三杯送一杯。"],
      ["img", "j-cocktails", "Tropical Cocktail Collective：买三送一。", "poster"],
      ["h", "00:00 · 更热闹，还是留下"],
      ["p", "想跳舞的话，Jl. Legian 上的夜店离这里只有几分钟车程。不想的话就留下：我们营业到三点，午夜后的歌单更好听，沙发也一样舒服。"],
      ["h", "情侣版"],
      ["p", "把夜店换成海边夜间散步，再向我们要一个角落沙发。一碗水烟，两根烟管，谁也不赶时间。"],
      ["img", "j-door", "Jl. Pantai Kuta 上那扇亮着灯的门。每天营业至 03:00。", "wide"],
      ["tip", "日落后 Jl. Pantai Kuta 交通很慢。如果从水明漾（Seminyak）或仓古（Canggu）过来，请早点出发，或在 Gojek、Grab 上叫摩托出租车。"],
      ["faq", [
        ["晚上值得去库塔吗？", "值得，如果你喜欢海滩、街头美食和集中在一起的深夜场所。这条路线上的每一站都只隔几分钟。"],
        ["库塔有哪些营业到很晚的地方？", "Jl. Legian 上的酒吧和夜店，以及像我们这样营业到 03:00 的酒廊。"],
        ["晚上步行安全吗？", "主要街道人多且有照明。和在任何夜生活区一样，看好手机和包。"]]],
      ["cta", "把我们定为 21:00 的一站", "在 WhatsApp 上告诉我们时间，我们为你保留座位。"]
    ] },
  "hookah-shisha-tea": { img: "j-tea", card: "j-tea-card", meta: "科普 · 5 分钟阅读",
    title: "Hookah、Shisha、Nargile：有什么区别？",
    desc: "同一种烟具，多种名字。烟碗里到底是什么，用什么加热，以及为什么我们会配上茶。",
    lead: "Hookah、shisha、nargile，在我们这里点哪个都一样。这些名字只是沿着不同的路传到了今天。",
    body: [
      ["h", "同一种烟具，多种名字"],
      ["list", ["<b>Hookah</b> 源自印度，来自印地语 <i>huqqa</i>，是大多数英语使用者的说法。",
        "<b>Shisha</b> 来自波斯语 <i>shisheh</i>，意为“玻璃”。阿拉伯世界、英国和东南亚（包括巴厘岛）都这么叫。",
        "<b>Nargile</b> 来自 <i>nargil</i>，意为“椰子”，因为最早的水瓶是用椰壳做的。土耳其和黎凡特地区用这个词。",
        "中文常说的<b>水烟</b>，指的也是同一种烟具。"]],
      ["p", "所以 hookah 和 shisha 的区别在于地理，而不在于烟具本身。"],
      ["h", "烟碗里装的是什么"],
      ["p", "加入甘油和糖蜜或蜂蜜的调味烟叶。我们使用 <b>Darkside</b>，它的烟叶比传统的甜味 shisha 更深、更浓，所以味道更持久、更纯净。"],
      ["p", "烟碗用 <b>天然椰壳炭</b> 加热，而不是速燃炭片。印度尼西亚是全球最大的椰壳炭生产国之一，所以我们的炭就产自附近。"],
      ["h", "Shisha 含尼古丁吗？"],
      ["p", "含有。水烟烟草中含有尼古丁，水并不能把它过滤掉。长时间吸食也意味着大量烟雾：世界卫生组织指出，抽一小时水烟吸入的烟雾远多于一支香烟。我们只接待 18 岁以上的客人，也随时乐意把烟调淡。"],
      ["h", "为什么我们会配茶"],
      ["img", "j-cloud", "Tea & Cloud Harmony Set：一碗水烟配一壶中国茶。", "poster"],
      ["p", "热茶配水烟是最古老的搭配，从伊斯坦布尔的茶馆到中国的茶室皆是如此。热茶能防止口干，并在两口之间让味觉重新清爽。"],
      ["p", "我们的 <b>Tea & Cloud Harmony Set</b> 是一碗水烟配一壶中国茶：焙火的大红袍乌龙、醇厚的普洱，或在水中舒展开的茉莉龙珠。问问水烟师哪款茶最配你的口味。"],
      ["tip", "浓郁的深色配方适合焙火乌龙或普洱；果味清淡的配方适合茉莉花茶或绿茶。"],
      ["faq", [
        ["Hookah 和 shisha 是一样的吗？", "是的。它们是同一种水烟具，名字来自不同的语言。"],
        ["Shisha 比香烟更安全吗？", "不是。它含有尼古丁，并会产生大量烟雾。如果你吸烟，淡一些的配方和较短的时间对你更友好。"],
        ["Shisha 是什么味道？", "取决于你选的口味，从芒果、莓果到薄荷和茶，底子是柔和的烟草味。"]]],
      ["cta", "试试水烟配茶", "订位时请点 Tea & Cloud Harmony Set。"]
    ] }
  } },

ar: {
  "journal.intro": "إجابات مباشرة عمّا يبحث عنه الضيوف في Google قبل زيارتنا: الأسعار، وأين تذهب ليلًا، وما الذي في الرأس فعلًا.",
  "article.toc": "في هذا المقال", "article.faq": "إجابات سريعة", "article.min": "دقائق قراءة",
  art: {
  "hookah-kuta": { img: "j-hookah", card: "j-hookah-card", meta: "دليل · 5 دقائق قراءة",
    title: "الشيشة في كوتا 2026: الأسعار وساعات العمل وما تحصل عليه",
    desc: "كم تكلف الشيشة في بالي، وحتى متى تبقى الصالات مفتوحة، وكيف تطلب القوة التي تحبها.",
    lead: "يبحث معظم الناس عن هذا قبل ساعة من رغبتهم في الجلوس. لذلك إليك الخلاصة أولًا، ثم التفاصيل.",
    body: [
      ["facts", [["مفتوح", "يوميًا 15:00 – 03:00"], ["متوسط الفاتورة", "من 250,000 روبية للشخص"], ["العنوان", "Jl. Pantai Kuta، كوتا"], ["التقييم", "★ {kr} · مراجعات Google‏: {kn}"]]],
      ["h", "كم تكلف الشيشة في بالي"],
      ["p", "تعتمد الأسعار في الجزيرة على المكان. بارات الشاطئ ومقاهي الشارع هي الأرخص، والصالات الفاخرة ذات التبغ القوي ومعلم الشيشة المخصص أغلى، والتوصيل إلى الفيلا بينهما. قبل الطلب اسأل عمّا يشمله السعر: الرأس، وتبديل الفحم، ومبسم جديد، وكم يدوم الرأس تقريبًا."],
      ["p", "عندنا تبلغ السهرة عادةً <b>من 250,000 روبية للشخص</b> مع المشروبات. راسلنا على واتساب وسيرسل لك الفريق القائمة الحالية بالأسعار."],
      ["h", "ما الذي في الرأس"],
      ["p", "نحضّر <b>Darkside</b>، وهو تبغ كثيف داكن الأوراق معروف بنكهة قوية ونقية. لذلك يبدأ المعلم بسؤال واحد: <i>ما القوة التي تفضلها؟</i> الخلطات الخفيفة تُلطَّف بأوراق فاكهية، والقوية تحتفظ بالمزيد من الورق الداكن."],
      ["quote", "الشيشة ممتازة، وسألوا فورًا عن القوة المطلوبة، وهذه نقطة تُحسب لهم.", "ناتاليا ك.، مراجعة على Google"],
      ["h", "الشيشة والكوكتيل معًا"],
      ["img", "j-combo", "Hookah & Cocktail Combo: رأس شيشة ومشروب في طلب واحد.", "poster"],
      ["p", "يطلب معظم الضيوف مشروبًا باردًا مع الشيشة. اسأل البار عن <b>Hookah & Cocktail Combo</b>، واحتفظ ببطاقة الولاء: <b>كل شيشة سادسة على حسابنا</b>."],
      ["h", "حتى متى يمكنك البقاء"],
      ["p", "نفتح في 15:00 ويغادر آخر الضيوف في 03:00، كل يوم. بداية المساء هادئة ومناسبة للعمل على الحاسوب، وبعد 22:00 ترتفع الموسيقى وتمتلئ الطاولات الكبيرة."],
      ["tip", "ستأتون أربعة أشخاص أو أكثر يوم الجمعة أو السبت؟ احجزوا الطاولة عبر واتساب ليكون الكنب الكبير بانتظاركم."],
      ["faq", [
        ["كم سعر الشيشة في كوتا؟", "يعتمد على المكان ونوع التبغ. اطلب القائمة الحالية عبر واتساب؛ السهرة عندنا عادةً من 250,000 روبية للشخص مع المشروبات."],
        ["هل يمكنني اختيار القوة؟", "نعم. يسألك المعلم قبل التحضير، ويمكنه جعلها أخف أو أقوى أثناء الجلسة."],
        ["هل تقبلون البطاقات؟", "نعم، البطاقات والدفع عبر NFC، وكذلك النقد."],
        ["هل يوجد واي فاي؟", "واي فاي مجاني في كامل الصالة."]]],
      ["cta", "طاولتك في Jl. Pantai Kuta", "أخبرنا بالوقت وعدد الأشخاص، وسيكون الرأس جاهزًا عند وصولك."]
    ] },
  "kuta-night": { img: "j-night", card: "j-night-card", meta: "مسار · 4 دقائق قراءة",
    title: "كوتا ليلًا: من الغروب حتى الثالثة فجرًا",
    desc: "خطة مسائية بسيطة في كوتا: الشاطئ في الساعة الذهبية، والعشاء، وشيشة على مهل، والنوادي إن رغبت.",
    lead: "كوتا هي الجزء من بالي الذي لا ينام فعلًا. إليك طريقة سهلة لقضاء الليل فيها دون أي مشوار طويل.",
    body: [
      ["facts", [["الغروب", "≈ 18:00 – 18:30"], ["إلى الشاطئ سيرًا", "Jl. Pantai Kuta"], ["التنقل", "Grab وGojek وسيرًا"], ["نغلق", "03:00"]]],
      ["h", "17:30 · الساعة الذهبية على شاطئ كوتا"],
      ["p", "تواجه كوتا الغرب، فتغرب الشمس مباشرة في المحيط. اخلع حذاءك، واجلس على الرمل، وشاهد راكبي الأمواج يلحقون آخر الموجات. تغرب الشمس في بالي نحو السادسة طوال العام، فلا داعي للعجلة."],
      ["h", "19:00 · العشاء"],
      ["p", "تمشَّ على Jl. Pantai Kuta لتجد كل شيء، من ردهة الطعام في المول إلى الوارونغ المحلي. جرّب ناسي تشامبور أو ساتيه ليليت أو جوز هند طازجًا. الأسعار في الوارونغ جزء صغير من أسعار المطاعم السياحية."],
      ["h", "21:00 · شيشة على مهل"],
      ["p", "هنا يأتي دورنا. أكياس جلوس على الشرفة، وطاولات منخفضة في الداخل، ورأس Darkside بالقوة التي تحبها. الكوكتيلات تناسب الشيشة: اسأل عن <b>عرض 3+1</b>، اشترِ ثلاثة والرابع مجانًا."],
      ["img", "j-cocktails", "Tropical Cocktail Collective: اشترِ ثلاثة واحصل على الرابع مجانًا.", "poster"],
      ["h", "00:00 · صخب أكثر أم البقاء"],
      ["p", "إن أردت الرقص، فنوادي Jl. Legian على بعد مشوار قصير. وإن لم ترغب، فابقَ: نحن مفتوحون حتى الثالثة، وقائمة الأغاني تتحسن بعد منتصف الليل، والكنب لا يصبح أقل راحة."],
      ["h", "للأزواج"],
      ["p", "استبدل النوادي بنزهة متأخرة على الشاطئ، واطلب منا كنبة في الزاوية. رأس واحد، وخرطومان، ولا أحد مستعجل."],
      ["img", "j-door", "الباب المضاء في Jl. Pantai Kuta. مفتوح يوميًا حتى 03:00.", "wide"],
      ["tip", "حركة السير على Jl. Pantai Kuta بطيئة بعد الغروب. إن كنت قادمًا من سمينياك أو تشانغو، فانطلق أبكر قليلًا أو اطلب دراجة أجرة عبر Gojek أو Grab."],
      ["faq", [
        ["هل تستحق كوتا الزيارة ليلًا؟", "نعم، إن كنت تحب الشاطئ وطعام الشارع والأماكن المتأخرة القريبة من بعضها. كل محطة في هذا المسار على بعد دقائق."],
        ["ما الذي يبقى مفتوحًا لوقت متأخر في كوتا؟", "البارات والنوادي في Jl. Legian، وصالات مثل صالتنا حتى 03:00."],
        ["هل المشي ليلًا آمن؟", "الشوارع الرئيسية مزدحمة ومضاءة. احتفظ بهاتفك وحقيبتك قريبين منك كما في أي منطقة سهر."]]],
      ["cta", "اجعلنا محطتك في 21:00", "أرسل لنا الوقت على واتساب وسنحجز لك طاولة."]
    ] },
  "hookah-shisha-tea": { img: "j-tea", card: "j-tea-card", meta: "شرح · 5 دقائق قراءة",
    title: "هوكا، شيشة، نرجيلة: ما الفرق؟",
    desc: "أداة واحدة وأسماء كثيرة. ما الذي في الرأس فعلًا، وكيف يُسخَّن، ولماذا نقدّم الشاي بجانبه.",
    lead: "هوكا، شيشة، نرجيلة. اطلب أيًّا منها عندنا وستحصل على الشيء نفسه. الأسماء فقط سلكت طرقًا مختلفة.",
    body: [
      ["h", "أداة واحدة وأسماء كثيرة"],
      ["list", ["<b>هوكا</b> جاءت من الهند، من الكلمة الهندية <i>huqqa</i>، وهي ما يقوله معظم المتحدثين بالإنجليزية.",
        "<b>شيشة</b> من الكلمة الفارسية <i>shisheh</i> وتعني «زجاج»، وتُستخدم في العالم العربي وبريطانيا وجنوب شرق آسيا، ومنها بالي.",
        "<b>نرجيلة</b> من <i>nargil</i> أي «جوز الهند»، لأن أولى القواعد المائية صُنعت من قشر جوز الهند، وهي الكلمة المستخدمة في تركيا وبلاد الشام."]],
      ["p", "إذن الفرق بين الهوكا والشيشة هو الجغرافيا، لا الأداة."],
      ["h", "ما الذي في الرأس"],
      ["p", "أوراق تبغ منكّهة ممزوجة بالغليسرين والدبس أو العسل. نستخدم <b>Darkside</b> المصنوع من أوراق أغمق وأقوى من الشيشة الحلوة التقليدية، فتدوم النكهة وتبقى نقية."],
      ["p", "يُسخَّن الرأس بـ <b>فحم طبيعي من قشر جوز الهند</b>، لا بأقراص الإشعال السريع. وإندونيسيا من أكبر منتجيه في العالم، لذا يأتي فحمنا من مكان قريب."],
      ["h", "هل تحتوي الشيشة على النيكوتين؟"],
      ["p", "نعم. يحتوي تبغ الشيشة على النيكوتين، والماء لا يصفّيه. والجلسة الطويلة تعني كثيرًا من الدخان: تشير منظمة الصحة العالمية إلى أن ساعة من الشيشة قد تعني استنشاق دخان أكثر بكثير من سيجارة واحدة. نخدم الضيوف فوق 18 عامًا فقط، ويسعدنا دائمًا تخفيف رأسك."],
      ["h", "لماذا نقدّم الشاي"],
      ["img", "j-cloud", "Tea & Cloud Harmony Set: رأس شيشة وإبريق شاي صيني.", "poster"],
      ["p", "الشاي الساخن مع الشيشة أقدم ثنائي على الإطلاق، من مقاهي إسطنبول إلى غرف الشاي الصينية. يمنع الشاي الدافئ جفاف الفم وينعش التذوق بين الأنفاس."],
      ["p", "يضع <b>Tea & Cloud Harmony Set</b> رأس شيشة بجانب إبريق شاي صيني: أولونغ دا هونغ باو المحمّص، أو بو-إره الترابي، أو لآلئ الياسمين التي تتفتح في الماء. اسأل المعلم أي شاي يناسب خلطتك."],
      ["tip", "الخلطات الداكنة القوية تناسبها أولونغ المحمّص أو بو-إره. والخلطات الفاكهية الخفيفة يناسبها الياسمين أو الشاي الأخضر."],
      ["faq", [
        ["هل الهوكا هي نفسها الشيشة؟", "نعم. هي الأداة المائية نفسها، والأسماء من لغات مختلفة."],
        ["هل الشيشة أكثر أمانًا من السجائر؟", "لا. فهي تحتوي على النيكوتين وتنتج كثيرًا من الدخان. إن كنت تدخن، فالرأس الأخف والجلسات الأقصر أرفق بك."],
        ["ما طعم الشيشة؟", "طعم النكهة التي تختارها، من المانجو والتوت إلى النعناع والشاي، على قاعدة تبغ ناعمة."]]],
      ["cta", "جرّب الشيشة مع الشاي", "اطلب Tea & Cloud Harmony Set عند الحجز."]
    ] }
  } },

ja: {
  "journal.intro": "来店前にGoogleで調べられがちな疑問に正直に答えます。料金、夜どこへ行くか、そしてボウルの中身。",
  "article.toc": "この記事の内容", "article.faq": "よくある質問", "article.min": "分で読めます",
  art: {
  "hookah-kuta": { img: "j-hookah", card: "j-hookah-card", meta: "ガイド · 5分",
    title: "2026年版 クタのシーシャ：料金・営業時間・内容",
    desc: "バリ島のシーシャの相場、ラウンジは何時まで開いているか、好みの強さの頼み方。",
    lead: "たいていの人は、座りたくなる1時間前にこれを検索します。だから先に要点を、詳細はそのあとで。",
    body: [
      ["facts", [["営業時間", "毎日 15:00 – 03:00"], ["平均予算", "お一人様 250,000ルピア〜"], ["場所", "Jl. Pantai Kuta、クタ"], ["評価", "★ {kr} · Googleレビュー{kn}件"]]],
      ["h", "バリ島のシーシャの料金"],
      ["p", "島での料金は座る場所次第です。ビーチバーや路面カフェがいちばん安く、強めのタバコと専属のシーシャマスターがいるプレミアムラウンジは高め、ヴィラへのデリバリーはその中間です。注文前に、ボウル、炭の交換、新しいマウスピース、そして1ボウルの持ち時間が含まれるか確認しましょう。"],
      ["p", "当店ではドリンク込みで<b>お一人様 250,000ルピア〜</b>が目安です。WhatsAppでご連絡いただければ、最新の料金表をお送りします。"],
      ["h", "ボウルの中身"],
      ["p", "当店は<b>Darkside</b>を使います。濃厚でクリアな味わいで知られる、密度の高いダークリーフのタバコです。だからマスターはまずひとつ質問します。<i>強さはどのくらいがお好みですか？</i> 軽めのミックスはフルーティーな葉でやわらげ、強めのミックスはダークリーフを多めに残します。"],
      ["quote", "シーシャは最高で、最初に好みの強さを聞いてくれたのが嬉しいポイント。", "Natalia K.、Googleレビュー"],
      ["h", "シーシャとカクテルを一緒に"],
      ["img", "j-combo", "Hookah & Cocktail Combo：シーシャとドリンクをひとつの注文で。", "poster"],
      ["p", "多くのゲストは冷たいドリンクを合わせます。バーで<b>Hookah & Cocktail Combo</b>をお尋ねください。ポイントカードもお忘れなく。<b>6本目のシーシャは無料</b>です。"],
      ["h", "何時までいられる？"],
      ["p", "毎日15:00に開店し、最後のゲストが帰るのは03:00です。夕方は静かでノートパソコン作業にぴったり。22:00を過ぎると音楽が大きくなり、大きなテーブルが埋まっていきます。"],
      ["tip", "金曜・土曜に4名以上でお越しなら、WhatsAppで予約を。大きなソファをご用意しておきます。"],
      ["faq", [
        ["クタのシーシャはいくら？", "お店とタバコによります。WhatsAppで最新メニューをお問い合わせください。当店ではドリンク込みでお一人様 250,000ルピア〜が目安です。"],
        ["強さは選べますか？", "はい。マスターが詰める前にお聞きし、途中で軽くも強くも調整できます。"],
        ["カードは使えますか？", "はい、カードとNFC決済、現金もご利用いただけます。"],
        ["Wi-Fiはありますか？", "ラウンジ全体で無料Wi-Fiをご利用いただけます。"]]],
      ["cta", "Jl. Pantai Kuta であなたの席を", "時間と人数を教えてください。到着に合わせてボウルをご用意します。"]
    ] },
  "kuta-night": { img: "j-night", card: "j-night-card", meta: "ルート · 4分",
    title: "夜のクタ：夕日から午前3時まで",
    desc: "クタのシンプルな夜プラン。ゴールデンアワーのビーチ、ディナー、ゆっくりシーシャ、気が向けばクラブへ。",
    lead: "クタは、バリ島で本当に眠ることのない場所。長距離移動なしで夜を過ごす、簡単なルートをご紹介します。",
    body: [
      ["facts", [["日の入り", "≈ 18:00 – 18:30"], ["ビーチまで徒歩", "Jl. Pantai Kuta"], ["移動手段", "Grab、Gojek、徒歩"], ["閉店", "03:00"]]],
      ["h", "17:30 · クタビーチのゴールデンアワー"],
      ["p", "クタは西向きなので、太陽はまっすぐ海に沈みます。靴を脱いで砂浜に座り、サーファーが最後の波に乗るのを眺めましょう。バリ島の日没は一年中6時ごろなので、急ぐ必要はありません。"],
      ["h", "19:00 · ディナー"],
      ["p", "Jl. Pantai Kuta を歩けば、モールのフードコートから地元のワルンまで何でもあります。ナシチャンプル、サテリリット、新鮮なココナッツをぜひ。ワルンの料金は観光客向けレストランのほんの一部です。"],
      ["h", "21:00 · ゆっくりシーシャ"],
      ["p", "ここで当店の出番です。テラスのビーズクッション、店内のローテーブル、好みの強さで詰めたDarkside。カクテルとも相性抜群です。<b>カクテル3+1セット</b>をお尋ねください。3杯頼むと4杯目が無料です。"],
      ["img", "j-cocktails", "Tropical Cocktail Collective：3杯注文で4杯目無料。", "poster"],
      ["h", "00:00 · もっと賑やかに、またはこのまま"],
      ["p", "踊りたいなら、Jl. Legian のクラブはすぐそこ。そうでなければこのままどうぞ。当店は3時まで営業、深夜を過ぎるとプレイリストはさらに良くなり、ソファの心地よさも変わりません。"],
      ["h", "カップルなら"],
      ["p", "クラブの代わりに夜のビーチを散歩して、当店で角のソファをリクエスト。ボウルはひとつ、ホースは2本、誰も急ぎません。"],
      ["img", "j-door", "Jl. Pantai Kuta の灯りのともる扉。毎日03:00まで営業。", "wide"],
      ["tip", "日没後の Jl. Pantai Kuta は渋滞します。スミニャックやチャングーから来るなら、少し早めに出るか、GojekやGrabのバイクタクシーを。"],
      ["faq", [
        ["夜のクタは行く価値がある？", "あります。ビーチ、屋台料理、深夜営業の店が近くに集まっているのが好きなら。このルートはどこも数分の距離です。"],
        ["クタで遅くまで開いている店は？", "Jl. Legian のバーやクラブ、そして当店のように03:00まで営業するラウンジです。"],
        ["夜歩いても安全？", "大通りは人通りが多く明るいです。どのナイトライフエリアと同じく、スマホとバッグは身近に。"]]],
      ["cta", "21:00の立ち寄り先に", "WhatsAppで時間を送っていただければ、席をお取りします。"]
    ] },
  "hookah-shisha-tea": { img: "j-tea", card: "j-tea-card", meta: "解説 · 5分",
    title: "フーカー、シーシャ、ナルギレの違いとは？",
    desc: "ひとつのパイプに、たくさんの名前。ボウルの中身、温め方、そして私たちがお茶を添える理由。",
    lead: "フーカー、シーシャ、ナルギレ。当店ではどれを頼んでも同じものが出てきます。名前が違う道を旅してきただけです。",
    body: [
      ["h", "ひとつのパイプ、たくさんの名前"],
      ["list", ["<b>フーカー（Hookah）</b>はインド由来、ヒンディー語の <i>huqqa</i> から。英語圏で最も一般的な呼び方です。",
        "<b>シーシャ（Shisha）</b>はペルシア語で「ガラス」を意味する <i>shisheh</i> から。アラブ世界、英国、そしてバリ島を含む東南アジアで使われます。日本でもこの呼び方が定着しています。",
        "<b>ナルギレ（Nargile）</b>は「ココナッツ」を意味する <i>nargil</i> から。最初の水ボトルがココナッツの殻で作られたためで、トルコやレバント地方の呼び方です。"]],
      ["p", "つまり、フーカーとシーシャの違いはパイプではなく地域なのです。"],
      ["h", "ボウルの中身"],
      ["p", "グリセリンと糖蜜またははちみつを混ぜた、フレーバー付きのタバコ葉です。当店の<b>Darkside</b>は、昔ながらの甘いシーシャよりも濃く強い葉を使っているので、味が長持ちし、クリアなままです。"],
      ["p", "ボウルは速燃性のタブレット炭ではなく、<b>天然のココナッツシェル炭</b>で温めます。インドネシアは世界有数の生産国なので、当店の炭はすぐ近くから届きます。"],
      ["h", "シーシャにニコチンは含まれる？"],
      ["p", "含まれます。シーシャ用タバコにはニコチンが含まれ、水では取り除かれません。長いセッションは大量の煙を意味します。世界保健機関（WHO）によると、1時間のシーシャではタバコ1本よりはるかに多くの煙を吸い込むことがあります。当店は18歳以上のお客様のみご利用いただけます。ボウルを軽くするのもいつでも歓迎です。"],
      ["h", "なぜお茶を添えるのか"],
      ["img", "j-cloud", "Tea & Cloud Harmony Set：シーシャと中国茶のポット。", "poster"],
      ["p", "熱いお茶とシーシャは、イスタンブールのチャイハネから中国の茶館まで続く最古の組み合わせ。温かいお茶は口の渇きを防ぎ、ひと吸いごとに味覚をリセットしてくれます。"],
      ["p", "<b>Tea & Cloud Harmony Set</b>は、シーシャに中国茶のポットを添えたセット。焙煎の効いた大紅袍（ウーロン茶）、土の香りのプーアル茶、お湯の中でほどけるジャスミンパール。どのお茶がミックスに合うか、マスターにお尋ねください。"],
      ["tip", "濃く強いミックスには焙煎ウーロンやプーアル茶。フルーティーで軽いミックスにはジャスミン茶や緑茶を。"],
      ["faq", [
        ["フーカーとシーシャは同じもの？", "はい。同じ水パイプで、名前の由来となった言語が違うだけです。"],
        ["シーシャはタバコより安全？", "いいえ。ニコチンを含み、多くの煙を出します。吸うなら、軽めのボウルと短めのセッションのほうが体に優しいです。"],
        ["シーシャはどんな味？", "選んだフレーバーの味です。マンゴーやベリーからミントやお茶まで、やわらかなタバコのベースにのせて。"]]],
      ["cta", "お茶と一緒にシーシャを", "ご予約の際に Tea & Cloud Harmony Set をお申し付けください。"]
    ] }
  } }
};
for (const l in A) if (window.I18N[l]) Object.assign(window.I18N[l], A[l]);
})();

/* ---- Dec 2026: articles in Bahasa Indonesia & Français ---- */
(function () {
const A = {
 "id": {
  "journal.intro": "Jawaban lugas untuk hal yang ditanyakan tamu ke Google sebelum datang: harga, ke mana saat malam, dan apa sebenarnya isi bowl.",
  "article.toc": "Dalam cerita ini",
  "article.faq": "Jawaban singkat",
  "article.min": "menit baca",
  "art": {
   "hookah-kuta": {
    "img": "j-hookah",
    "card": "j-hookah-card",
    "meta": "Panduan · 5 menit baca",
    "title": "Hookah di Kuta 2026: harga, jam buka, dan apa yang kamu dapat",
    "desc": "Berapa harga satu bowl di Bali, sampai jam berapa lounge buka, dan cara memesan kekuatan yang kamu suka.",
    "lead": "Kebanyakan orang mencari ini satu jam sebelum ingin duduk. Jadi ini versi singkatnya dulu, detailnya menyusul.",
    "body": [
     [
      "facts",
      [
       [
        "Buka",
        "Setiap hari 15.00 – 03.00"
       ],
       [
        "Rata-rata tagihan",
        "mulai Rp250.000 / orang"
       ],
       [
        "Lokasi",
        "Jl. Pantai Kuta, Kuta"
       ],
       [
        "Rating",
        "★ {kr} · {kn} ulasan Google"
       ]
      ]
     ],
     [
      "h",
      "Berapa harga hookah di Bali"
     ],
     [
      "p",
      "Harga di pulau ini tergantung di mana kamu duduk. Bar pantai dan kafe pinggir jalan paling murah, lounge premium dengan tembakau berat dan hookah master khusus lebih mahal, sementara layanan antar ke vila ada di tengah-tengah. Sebelum pergi ke mana pun, tanyakan apa saja yang termasuk: bowl, penggantian arang, mouth tip baru, dan berapa lama satu bowl bertahan."
     ],
     [
      "p",
      "Di tempat kami, satu malam biasanya sekitar <b>Rp250.000 per orang ke atas</b>, sudah dengan minuman. Kirim pesan WhatsApp dan tim kami akan mengirimkan menu terbaru beserta harganya."
     ],
     [
      "h",
      "Apa isi bowl"
     ],
     [
      "p",
      "Kami memakai <b>Darkside</b>, tembakau daun gelap yang padat dan dikenal dengan rasa yang kuat dan bersih. Karena itu master kami selalu memulai dengan satu pertanyaan: <i>seberapa kuat yang kamu suka?</i> Racikan ringan dilembutkan dengan daun yang lebih fruity; racikan kuat mempertahankan lebih banyak daun gelap."
     ],
     [
      "quote",
      "Hookah-nya luar biasa, dan mereka langsung bertanya seberapa kuat yang saya mau. Itu saja sudah nilai plus.",
      "Natalia K., ulasan Google"
     ],
     [
      "h",
      "Hookah dan koktail, sekaligus"
     ],
     [
      "img",
      "j-combo",
      "Hookah & Cocktail Combo: satu bowl dan satu minuman, sekali pesan.",
      "poster"
     ],
     [
      "p",
      "Kebanyakan tamu menikmati bowl dengan minuman dingin. Tanyakan <b>Hookah & Cocktail Combo</b> ke bar, dan simpan kartu loyalitasmu: <b>setiap hookah keenam gratis dari kami</b>."
     ],
     [
      "h",
      "Sampai jam berapa bisa di sini"
     ],
     [
      "p",
      "Kami buka pukul 15.00 dan tamu terakhir pulang pukul 03.00, setiap hari. Sore hari suasananya tenang dan cocok untuk kerja dengan laptop; setelah pukul 22.00 musiknya makin keras dan meja-meja besar mulai penuh."
     ],
     [
      "tip",
      "Datang berempat atau lebih di hari Jumat atau Sabtu? Pesan meja lewat WhatsApp supaya sofa besar sudah menunggu."
     ],
     [
      "faq",
      [
       [
        "Berapa harga hookah di Kuta?",
        "Tergantung tempat dan tembakaunya. Minta menu terbaru lewat WhatsApp; satu malam di tempat kami biasanya mulai Rp250.000 per orang, sudah dengan minuman."
       ],
       [
        "Bisa pilih seberapa kuat?",
        "Bisa. Master akan bertanya sebelum meracik dan bisa membuatnya lebih ringan atau lebih kuat selama sesi."
       ],
       [
        "Bisa bayar pakai kartu?",
        "Bisa, kartu dan pembayaran NFC, juga tunai."
       ],
       [
        "Ada Wi-Fi?",
        "Wi-Fi gratis di seluruh lounge."
       ]
      ]
     ],
     [
      "cta",
      "Mejamu di Jl. Pantai Kuta",
      "Kabari kami jam berapa dan berapa orang yang datang. Bowl-nya akan kami siapkan."
     ]
    ]
   },
   "kuta-night": {
    "img": "j-night",
    "card": "j-night-card",
    "meta": "Rute · 4 menit baca",
    "title": "Kuta di malam hari: dari sunset sampai jam 3 pagi",
    "desc": "Rencana malam sederhana di Kuta: pantai saat golden hour, makan malam, bowl santai, dan kalau mau, klub.",
    "lead": "Kuta adalah bagian Bali yang tidak pernah benar-benar tidur. Ini satu cara mudah menikmati malam di sana tanpa perjalanan jauh.",
    "body": [
     [
      "facts",
      [
       [
        "Sunset",
        "≈ 18.00 – 18.30"
       ],
       [
        "Jalan kaki ke pantai",
        "Jl. Pantai Kuta"
       ],
       [
        "Transportasi",
        "Grab, Gojek, jalan kaki"
       ],
       [
        "Kami tutup",
        "03.00"
       ]
      ]
     ],
     [
      "h",
      "17.30 · Golden hour di Pantai Kuta"
     ],
     [
      "p",
      "Kuta menghadap ke barat, jadi matahari tenggelam langsung ke laut. Lepas sepatu, cari tempat di pasir, dan tonton para peselancar mengejar ombak terakhir. Di Bali matahari terbenam sekitar pukul enam sepanjang tahun, jadi tidak perlu terburu-buru."
     ],
     [
      "h",
      "19.00 · Makan malam"
     ],
     [
      "p",
      "Susuri Jl. Pantai Kuta dan temukan apa saja, dari food court mal sampai warung lokal. Coba nasi campur, sate lilit, atau kelapa muda. Harga di warung hanya sebagian kecil dari harga restoran turis."
     ],
     [
      "h",
      "21.00 · Bowl santai"
     ],
     [
      "p",
      "Di sinilah kami berperan. Bean bag di teras, meja rendah di dalam, bowl Darkside diracik sesuai kekuatanmu. Koktail cocok untuk menemaninya: tanyakan <b>paket koktail 3+1</b>, beli tiga dan yang keempat gratis."
     ],
     [
      "img",
      "j-cocktails",
      "Tropical Cocktail Collective: beli tiga, yang keempat gratis.",
      "poster"
     ],
     [
      "h",
      "00.00 · Lebih ramai, atau tetap di sini"
     ],
     [
      "p",
      "Kalau mau berdansa, klub-klub di Jl. Legian cuma sebentar naik kendaraan. Kalau tidak, tetaplah di sini: kami buka sampai jam tiga, playlist-nya makin enak setelah tengah malam, dan sofanya tetap nyaman."
     ],
     [
      "h",
      "Untuk pasangan"
     ],
     [
      "p",
      "Ganti klub dengan jalan-jalan larut malam di pantai, lalu minta sofa sudut ke kami. Satu bowl, dua selang, tidak ada yang terburu-buru."
     ],
     [
      "img",
      "j-door",
      "Pintu yang menyala di Jl. Pantai Kuta. Buka setiap hari sampai 03.00.",
      "wide"
     ],
     [
      "tip",
      "Lalu lintas di Jl. Pantai Kuta padat setelah sunset. Kalau datang dari Seminyak atau Canggu, berangkatlah sedikit lebih awal atau naik ojek Gojek atau Grab."
     ],
     [
      "faq",
      [
       [
        "Apakah Kuta seru di malam hari?",
        "Ya, kalau kamu suka pantai, jajanan kaki lima, dan tempat yang buka sampai larut, semuanya berdekatan. Setiap titik di rute ini hanya beberapa menit satu sama lain."
       ],
       [
        "Apa yang buka sampai larut di Kuta?",
        "Bar dan klub di Jl. Legian, ditambah lounge seperti kami sampai pukul 03.00."
       ],
       [
        "Aman jalan kaki di malam hari?",
        "Jalan-jalan utama ramai dan terang. Jaga ponsel dan tasmu, seperti di kawasan hiburan malam mana pun."
       ]
      ]
     ],
     [
      "cta",
      "Jadikan kami tujuanmu jam 21.00",
      "Kirim jamnya lewat WhatsApp dan kami siapkan meja untukmu."
     ]
    ]
   },
   "hookah-shisha-tea": {
    "img": "j-tea",
    "card": "j-tea-card",
    "meta": "Penjelasan · 5 menit baca",
    "title": "Hookah, shisha, nargile: apa bedanya?",
    "desc": "Satu pipa, banyak nama. Apa sebenarnya isi bowl, bagaimana cara memanaskannya, dan kenapa kami menyajikan teh di sampingnya.",
    "lead": "Hookah, shisha, nargile, hubbly-bubbly. Kamu bisa memesan yang mana saja di tempat kami dan mendapatkan hal yang sama. Namanya saja yang menempuh jalan berbeda.",
    "body": [
     [
      "h",
      "Satu pipa, banyak nama"
     ],
     [
      "list",
      [
       "<b>Hookah</b> berasal dari India, dari kata Hindi <i>huqqa</i>. Ini sebutan yang paling sering dipakai penutur bahasa Inggris.",
       "<b>Shisha</b> berasal dari kata Persia untuk kaca, <i>shisheh</i>. Sebutan ini dipakai di dunia Arab, Inggris, dan Asia Tenggara, termasuk Bali.",
       "<b>Nargile</b> berasal dari <i>nargil</i>, kelapa, karena wadah air pertama dibuat dari batok kelapa. Ini sebutannya di Turki dan Levant."
      ]
     ],
     [
      "p",
      "Jadi perbedaan antara hookah dan shisha adalah soal geografi, bukan pipanya."
     ],
     [
      "h",
      "Apa isi bowl"
     ],
     [
      "p",
      "Daun tembakau beraroma yang dicampur gliserin dan molase atau madu. Kami memakai <b>Darkside</b>, dibuat dari daun yang lebih gelap dan kuat dibanding shisha manis klasik, sehingga rasanya bertahan lama dan tetap bersih."
     ],
     [
      "p",
      "Bowl dipanaskan dengan <b>arang alami dari batok kelapa</b>, bukan tablet yang cepat menyala. Indonesia adalah salah satu produsen terbesar di dunia, jadi arang kami berasal dari dekat sini."
     ],
     [
      "h",
      "Apakah shisha mengandung nikotin?"
     ],
     [
      "p",
      "Ya. Tembakau shisha mengandung nikotin, dan air tidak menyaringnya. Sesi yang panjang juga berarti banyak asap: Organisasi Kesehatan Dunia mencatat bahwa satu jam hookah bisa berarti menghirup asap jauh lebih banyak daripada satu batang rokok. Kami hanya melayani tamu berusia di atas 18 tahun, dan kami selalu senang membuat bowl-mu lebih ringan."
     ],
     [
      "h",
      "Kenapa kami menyajikan teh"
     ],
     [
      "img",
      "j-cloud",
      "Tea & Cloud Harmony Set: satu bowl dan satu teko teh Tiongkok.",
      "poster"
     ],
     [
      "p",
      "Teh panas dan hookah adalah pasangan tertua, dari kedai teh di Istanbul sampai ruang teh di Tiongkok. Teh hangat menjaga mulut tidak kering dan menyegarkan rasa di antara isapan."
     ],
     [
      "p",
      "<b>Tea & Cloud Harmony Set</b> kami menyandingkan bowl dengan teko teh Tiongkok: oolong Da Hong Pao panggang, pu-erh yang earthy, atau jasmine pearls yang mekar di dalam air. Tanyakan ke master teh mana yang cocok dengan racikanmu."
     ],
     [
      "tip",
      "Racikan gelap dan kuat cocok dengan oolong panggang atau pu-erh. Racikan buah yang ringan cocok dengan teh melati atau teh hijau."
     ],
     [
      "faq",
      [
       [
        "Apakah hookah sama dengan shisha?",
        "Ya. Pipa airnya sama; namanya berasal dari bahasa yang berbeda."
       ],
       [
        "Apakah shisha lebih aman daripada rokok?",
        "Tidak. Shisha mengandung nikotin dan menghasilkan banyak asap. Kalau kamu merokok, bowl yang lebih ringan dan sesi yang lebih singkat lebih baik untukmu."
       ],
       [
        "Seperti apa rasa shisha?",
        "Seperti rasa yang kamu pilih, dari mangga dan beri sampai mint dan teh, di atas dasar tembakau yang lembut."
       ]
      ]
     ],
     [
      "cta",
      "Coba bowl dengan teh",
      "Minta Tea & Cloud Harmony Set saat memesan."
     ]
    ]
   }
  }
 },
 "fr": {
  "journal.intro": "Des réponses franches aux questions que nos hôtes posent à Google avant de venir : les prix, où sortir le soir et ce qu'il y a vraiment dans le foyer.",
  "article.toc": "Dans cet article",
  "article.faq": "Réponses rapides",
  "article.min": "min de lecture",
  "art": {
   "hookah-kuta": {
    "img": "j-hookah",
    "card": "j-hookah-card",
    "meta": "Guide · 5 min de lecture",
    "title": "Chicha à Kuta en 2026 : prix, horaires et ce que vous obtenez",
    "desc": "Combien coûte une chicha à Bali, jusqu'à quelle heure les lounges restent ouverts et comment commander l'intensité qui vous plaît.",
    "lead": "La plupart des gens cherchent cela une heure avant de vouloir s'asseoir. Voici donc d'abord la version courte, puis les détails.",
    "body": [
     [
      "facts",
      [
       [
        "Ouvert",
        "Tous les jours, 15 h – 3 h"
       ],
       [
        "Addition moyenne",
        "dès 250 000 IDR / personne"
       ],
       [
        "Adresse",
        "Jl. Pantai Kuta, Kuta"
       ],
       [
        "Note",
        "★ {kr} · {kn} avis Google"
       ]
      ]
     ],
     [
      "h",
      "Combien coûte une chicha à Bali"
     ],
     [
      "p",
      "Sur l'île, les prix dépendent de l'endroit où vous vous asseyez. Les bars de plage et les cafés de rue sont les moins chers, les lounges haut de gamme avec un tabac corsé et un maître chicha dédié coûtent plus cher, et la livraison en villa se situe entre les deux. Avant d'aller où que ce soit, demandez ce qui est compris : le foyer, le changement des charbons, un embout neuf et la durée prévue de la session."
     ],
     [
      "p",
      "Chez nous, une soirée revient généralement à <b>250 000 IDR par personne et plus</b>, boissons comprises. Écrivez-nous sur WhatsApp et l'équipe vous enverra la carte actuelle avec les prix."
     ],
     [
      "h",
      "Qu'y a-t-il dans le foyer"
     ],
     [
      "p",
      "Nous utilisons <b>Darkside</b>, un tabac dense à feuille sombre, connu pour sa saveur puissante et nette. C'est pourquoi votre maître chicha commence toujours par une question : <i>quelle intensité aimez-vous ?</i> Les mélanges légers sont adoucis avec une feuille plus fruitée ; les plus forts gardent davantage de feuille sombre."
     ],
     [
      "quote",
      "La chicha est excellente, et on m'a tout de suite demandé quelle intensité je voulais. Rien que pour ça, c'est un plus.",
      "Natalia K., avis Google"
     ],
     [
      "h",
      "Chicha et cocktail, ensemble"
     ],
     [
      "img",
      "j-combo",
      "Hookah & Cocktail Combo : une chicha et un verre, en une seule commande.",
      "poster"
     ],
     [
      "p",
      "La plupart de nos hôtes accompagnent leur chicha d'une boisson fraîche. Demandez au bar le <b>Hookah & Cocktail Combo</b>, et gardez votre carte de fidélité : <b>chaque sixième chicha est offerte</b>."
     ],
     [
      "h",
      "Jusqu'à quelle heure rester"
     ],
     [
      "p",
      "Nous ouvrons à 15 h et les derniers clients partent à 3 h, tous les jours. En début de soirée, c'est calme et idéal pour travailler sur son ordinateur ; après 22 h, la musique monte et les grandes tables se remplissent."
     ],
     [
      "tip",
      "Vous venez à quatre ou plus un vendredi ou un samedi ? Réservez votre table sur WhatsApp pour qu'un grand canapé vous attende."
     ],
     [
      "faq",
      [
       [
        "Combien coûte une chicha à Kuta ?",
        "Cela dépend du lieu et du tabac. Demandez la carte actuelle sur WhatsApp ; chez nous, une soirée revient généralement à partir de 250 000 IDR par personne, boissons comprises."
       ],
       [
        "Puis-je choisir l'intensité ?",
        "Oui. Le maître chicha vous demande avant de préparer le foyer et peut l'alléger ou le renforcer pendant la session."
       ],
       [
        "Acceptez-vous la carte bancaire ?",
        "Oui, la carte et le paiement sans contact, ainsi que les espèces."
       ],
       [
        "Y a-t-il du Wi-Fi ?",
        "Wi-Fi gratuit dans tout le lounge."
       ]
      ]
     ],
     [
      "cta",
      "Votre table sur Jl. Pantai Kuta",
      "Dites-nous l'heure et combien vous serez. Nous préparerons la chicha."
     ]
    ]
   },
   "kuta-night": {
    "img": "j-night",
    "card": "j-night-card",
    "meta": "Itinéraire · 4 min de lecture",
    "title": "Kuta la nuit : du coucher du soleil à 3 h du matin",
    "desc": "Un plan de soirée simple à Kuta : la plage à l'heure dorée, le dîner, une chicha tranquille et, si l'envie vous prend, les clubs.",
    "lead": "Kuta est la partie de Bali qui ne dort jamais vraiment. Voici une façon simple d'y passer la nuit sans un seul long trajet.",
    "body": [
     [
      "facts",
      [
       [
        "Coucher du soleil",
        "≈ 18 h – 18 h 30"
       ],
       [
        "À pied jusqu'à la plage",
        "Jl. Pantai Kuta"
       ],
       [
        "Se déplacer",
        "Grab, Gojek, à pied"
       ],
       [
        "Fermeture",
        "3 h"
       ]
      ]
     ],
     [
      "h",
      "17 h 30 · L'heure dorée sur Kuta Beach"
     ],
     [
      "p",
      "Kuta est orientée à l'ouest : le soleil se couche directement dans l'océan. Enlevez vos chaussures, trouvez une place sur le sable et regardez les surfeurs attraper les dernières vagues. À Bali, le soleil se couche vers 18 h toute l'année, inutile de se presser."
     ],
     [
      "h",
      "19 h · Le dîner"
     ],
     [
      "p",
      "Longez Jl. Pantai Kuta : vous trouverez de tout, de l'aire de restauration d'un centre commercial au warung local. Goûtez le nasi campur, le sate lilit ou une noix de coco fraîche. Dans un warung, les prix ne représentent qu'une fraction de ceux d'un restaurant touristique."
     ],
     [
      "h",
      "21 h · Une chicha tranquille"
     ],
     [
      "p",
      "C'est là que nous entrons en scène. Des poufs sur la terrasse, des tables basses à l'intérieur, un foyer Darkside préparé selon l'intensité de votre choix. Les cocktails l'accompagnent bien : demandez la <b>formule cocktails 3+1</b>, trois achetés, le quatrième offert."
     ],
     [
      "img",
      "j-cocktails",
      "Tropical Cocktail Collective : trois achetés, le quatrième offert.",
      "poster"
     ],
     [
      "h",
      "Minuit · Plus fort, ou on reste"
     ],
     [
      "p",
      "Si vous voulez danser, les clubs de Jl. Legian sont à quelques minutes. Sinon, restez : nous sommes ouverts jusqu'à 3 h, la playlist s'améliore après minuit et les canapés ne perdent rien de leur confort."
     ],
     [
      "h",
      "Pour les couples"
     ],
     [
      "p",
      "Remplacez les clubs par une balade tardive sur la plage et demandez-nous un canapé d'angle. Une chicha, deux tuyaux, personne de pressé."
     ],
     [
      "img",
      "j-door",
      "La porte allumée de Jl. Pantai Kuta. Ouvert tous les jours jusqu'à 3 h.",
      "wide"
     ],
     [
      "tip",
      "La circulation est lente sur Jl. Pantai Kuta après le coucher du soleil. Si vous venez de Seminyak ou de Canggu, partez un peu plus tôt ou prenez un moto-taxi Gojek ou Grab."
     ],
     [
      "faq",
      [
       [
        "Kuta vaut-elle le détour la nuit ?",
        "Oui, si vous aimez les plages, la cuisine de rue et les lieux ouverts tard, tous proches les uns des autres. Chaque étape de cet itinéraire est à quelques minutes de la suivante."
       ],
       [
        "Qu'est-ce qui est ouvert tard à Kuta ?",
        "Les bars et clubs de Jl. Legian, et des lounges comme le nôtre jusqu'à 3 h."
       ],
       [
        "Peut-on marcher la nuit en sécurité ?",
        "Les rues principales sont animées et éclairées. Gardez téléphone et sac près de vous, comme dans n'importe quel quartier de sortie."
       ]
      ]
     ],
     [
      "cta",
      "Faites de nous votre étape de 21 h",
      "Envoyez l'heure sur WhatsApp et nous vous garderons une table."
     ]
    ]
   },
   "hookah-shisha-tea": {
    "img": "j-tea",
    "card": "j-tea-card",
    "meta": "Décryptage · 5 min de lecture",
    "title": "Hookah, chicha, narguilé : quelle différence ?",
    "desc": "Une pipe, plusieurs noms. Ce qu'il y a vraiment dans le foyer, comment il est chauffé et pourquoi nous servons du thé à côté.",
    "lead": "Hookah, chicha, shisha, narguilé, hubbly-bubbly. Vous pouvez commander n'importe lequel chez nous et recevoir la même chose. Les noms ont simplement voyagé par des routes différentes.",
    "body": [
     [
      "h",
      "Une pipe, plusieurs noms"
     ],
     [
      "list",
      [
       "<b>Hookah</b> vient d'Inde, du mot hindi <i>huqqa</i>. C'est le terme le plus utilisé par les anglophones.",
       "<b>Chicha</b> (ou <i>shisha</i>) vient du mot persan pour « verre », <i>shisheh</i>. On l'emploie dans le monde arabe, au Royaume-Uni, en France et en Asie du Sud-Est, y compris à Bali.",
       "<b>Narguilé</b> vient de <i>nargil</i>, « noix de coco », car les premières bases à eau étaient faites de coques de noix de coco. C'est le mot utilisé en Turquie et au Levant."
      ]
     ],
     [
      "p",
      "La différence entre un hookah et une chicha est donc une question de géographie, pas de pipe."
     ],
     [
      "h",
      "Qu'y a-t-il dans le foyer"
     ],
     [
      "p",
      "Des feuilles de tabac aromatisées mélangées à de la glycérine et à de la mélasse ou du miel. Nous utilisons <b>Darkside</b>, issu d'une feuille plus sombre et plus forte que la chicha sucrée classique : la saveur dure plus longtemps et reste nette."
     ],
     [
      "p",
      "Le foyer est chauffé avec des <b>charbons naturels en coque de noix de coco</b>, pas avec des pastilles à allumage rapide. L'Indonésie en est l'un des plus grands producteurs au monde, les nôtres viennent donc de tout près."
     ],
     [
      "h",
      "La chicha contient-elle de la nicotine ?"
     ],
     [
      "p",
      "Oui. Le tabac à chicha contient de la nicotine, et l'eau ne la filtre pas. Une longue session signifie aussi beaucoup de fumée : l'Organisation mondiale de la santé souligne qu'une heure de chicha peut faire inhaler bien plus de fumée qu'une seule cigarette. Nous ne servons que les personnes de plus de 18 ans, et nous sommes toujours ravis d'alléger votre foyer."
     ],
     [
      "h",
      "Pourquoi nous servons du thé"
     ],
     [
      "img",
      "j-cloud",
      "Tea & Cloud Harmony Set : une chicha et une théière de thé chinois.",
      "poster"
     ],
     [
      "p",
      "Le thé chaud et la chicha forment le plus vieux duo qui soit, des maisons de thé d'Istanbul aux salons de thé chinois. Le thé chaud évite que la bouche ne se dessèche et rafraîchit le palais entre deux bouffées."
     ],
     [
      "p",
      "Notre <b>Tea & Cloud Harmony Set</b> associe une chicha à une théière de thé chinois : oolong Da Hong Pao torréfié, pu-erh aux notes terreuses ou perles de jasmin qui s'ouvrent dans l'eau. Demandez au maître chicha quel thé s'accorde avec votre mélange."
     ],
     [
      "tip",
      "Les mélanges sombres et forts vont bien avec un oolong torréfié ou un pu-erh. Les mélanges fruités et légers, avec un thé au jasmin ou un thé vert."
     ],
     [
      "faq",
      [
       [
        "Hookah et chicha, c'est la même chose ?",
        "Oui. C'est la même pipe à eau ; les noms viennent de langues différentes."
       ],
       [
        "La chicha est-elle moins dangereuse que la cigarette ?",
        "Non. Elle contient de la nicotine et produit beaucoup de fumée. Si vous fumez, un foyer plus léger et des sessions plus courtes vous ménagent davantage."
       ],
       [
        "Quel goût a la chicha ?",
        "Celui de la saveur que vous choisissez, de la mangue et des fruits rouges à la menthe et au thé, sur une base de tabac douce."
       ]
      ]
     ],
     [
      "cta",
      "Essayez une chicha avec du thé",
      "Demandez le Tea & Cloud Harmony Set en réservant."
     ]
    ]
   }
  }
 }
};
for (const l in A) window.I18N[l] = Object.assign(window.I18N[l] || {}, A[l]);
})();

/* Hindi: the cards are translated, the articles open in English */
if(window.I18N.hi){const E=window.I18N.en.art,H={"hookah-kuta": {"meta": "गाइड · English", "title": "कुटा में हुक्का, 2026: कीमतें, समय और क्या मिलता है", "desc": "बाली में हुक्का कितने का है, लाउंज कब तक खुले रहते हैं और अपनी पसंद की स्ट्रेंथ कैसे ऑर्डर करें।"}, "kuta-night": {"meta": "रास्ता · English", "title": "रात में कुटा: सूर्यास्त से सुबह 3 बजे तक", "desc": "कुटा की शाम का आसान प्लान: सूर्यास्त पर समुद्र तट, खाना, आराम से हुक्का और, मन हो तो, क्लब।"}, "hookah-shisha-tea": {"meta": "जानकारी · English", "title": "हुक्का, शीशा, नरगिले: क्या फ़र्क है?", "desc": "एक पाइप, कई नाम। चिलम में असल में क्या होता है, उसे कैसे गरम करते हैं और साथ में चाय क्यों।"}};window.I18N.hi.art=Object.fromEntries(Object.keys(E).map(k=>[k,{...E[k],...H[k]}]))}
