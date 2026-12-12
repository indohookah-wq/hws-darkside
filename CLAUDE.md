# hws-darkside.com: working notes for Claude

Static site of HWS & Darkside Lounge Bar, two shisha lounges in Bali (Kuta and Seminyak).
Hosted on GitHub Pages from `main`, root folder. Every push to `main` goes live in about a minute.
The owner (Alex) reads Russian on a tablet. Reply to him briefly in Russian and give a Russian translation of any English text you show him.

## Layout
- `index.html` (English) and `id/ ru/ fr/ zh/ ja/ ar/index.html`: the main page. The language copies differ only in `window.FORCE_LANG`, title, description, canonical and og tags. If you change the main page, apply the same change to all 7 files.
- `i18n.js`: all main-page texts (`window.I18N`), added as blocks at the end of the file. `articles.js`: the 3 in-page journal cards on the main page.
- `faq/` and `<lang>/faq/`: static FAQ pages.
- `journal/`, `<lang>/journal/`: static journal. **Generated, do not edit by hand.** Source: `content/journal/<slug>.json`. Build: `python3 tools/build_journal.py` (it also rewrites `sitemap.xml`; non-journal entries are kept). `--check` only validates.
- `photos/`: images (`.webp`). `f/`, `p/`: frames of the hero video. `menu/`: menu page for table QR codes.
- `mixbook/`, `<lang>/mixbook/`: Mixbook flip-book (shisha mix catalog by Darkside Indonesia with HWS covers). **Generated** by `python3 tools/build_mixbook.py`; page images in `mixbook/p/NN.webp` (1000 px) and `NN-z.webp` (1654 px, zoom). All 16 pages come from our printed version (HWS lion cover, hookah back cover). Link a page with `/mixbook/#p=5`.
- `mixbook/new-year/`, `<lang>/mixbook/new-year/`: New Year Mixbook (12 pages: lion cover "NEW YEAR EDITION 2027", mixes 50–59 photos + cards, info page, back cover). Built by the same script; images in `mixbook/ny/`, mix list in `NY_MIXES`. Print PDF was made outside the repo (A4, 300 dpi).
- `menu/seminyak/`, `menu/kuta/` and `<lang>/menu/<venue>/`: the lounge menu with prices, the same for both lounges (Alex, 09.12.2026; the kitchen works in Seminyak since 08.12.2026): offers first (section `offers`, item keys `offer:*`; their names are translated in `names` of the i18n files), then hookahs (same as the main page), bar (cocktails, beer, coffee, tea, fresh juices, water and soft drinks, bar snacks; taken from the Kuta Google menu on 05.12.2026, prices are the same in both lounges; every alcoholic cocktail is 125K and every alcohol-free one 60K, Alex 10.12.2026, except Lemon Juice in the alcohol-free cocktails at 50K and the Neon Berry Crush 1 L pitcher (alcohol-free, 120K); Virgin Blue Lagoon (60K) added 10.12.2026; extra milk is 30 ml; Bali Coffee 35K and Iced Strawberry Coffee 50K added 10.12.2026; San Mig Light 330 ml (60K) added 11.12.2026 right after Bintang Crystal in the beer list; Japanese Iced Tea was removed; Electronic Hookah is 300K, Alex 10.12.2026; volumes always in ml (330 ml cans and bottles; coffee: espresso 30 ml, double espresso 60 ml, all other coffee drinks and matcha 150 ml), bar snacks (peanuts, cashews, chips) 70 g, Red Bull 330 ml; Hawaiian pizza is chicken only at 110K, the seafood option was dropped, Alex 10.12.2026), then the kitchen's food and desserts (European dishes first). **Generated** by `python3 tools/build_kitchen.py` from `content/kitchen/seminyak.json` and `content/kitchen/i18n/<lang>.json` (dish names stay English; descriptions translated). Photos in `menu/seminyak/img/` (used by both pages): `g-*.webp` are Alex's photos from the Seminyak Google menu (09.12.2026, 133 px) and from his Drive folder «Фото для меню» (176 px; named copies of all its photos are in «Фото для меню — с названиями», 09.12.2026); the other files were cut from the kitchen's PDF and stay until Alex has his own. `menu/index.html` itself stays the redirect for the old table QR codes (Moka GoStore). `qr/seminyak/` is the target of the menu QR on the Seminyak table tents (09.12.2026): it opens `/<lang>/menu/seminyak/` in the guest's phone language (English otherwise). Keep it; never point it elsewhere without Alex. `qr/kuta/` does the same for the Kuta table tents (10.12.2026, opens `/<lang>/menu/kuta/`); the old Kuta tents point straight to Moka GoStore. Linked from the main navigation («Menu», `data-kmk`, opens the Kuta page), the Seminyak block (`sem.kitchen`) and the hookah menu section (`kuta.menu`) of the main page; each menu page links to the other.
- Booking (Alex, 12.12.2026): on phones the bottom bar has two buttons, «Book Kuta» and «Book Seminyak» (`data-bk`); each opens a short form (`#bks`: guests, time, date, optional name and phone) that opens that lounge's WhatsApp with the request. The Seminyak booking buttons in the page open the same form. The form is in the guest's language, but the message to the team is always English (Indonesian on the Indonesian page), built by `form.msg` in `i18n.js`; the main form in «Visit» uses the same builder. `i18n.js` is loaded as `/i18n.js?v=...`: bump `v` in all 7 main pages when you change it.
- `CNAME` (hws-darkside.com) and `.nojekyll` must stay in the root.

## Photos for articles (`photos/`, use the name without `.webp`)
Pick photos of the venue the article is about. `-m` is the smaller version for `card`. The hero is cropped to 16:9 from the centre, so portrait photos marked "inline" work better as `img` blocks.
- Kuta: `exterior` (facade at blue hour, HOOKAH / WELCOME / SHISHA signs, bean bags; `j-door` is a 16:9 version), `hall` (main hall, grey sofas, live-edge tables), `arch` (brick arch, two hookahs under a backlit portrait, inline), `kuta-art-wall` (big backlit paintings, sofas with pink and blue cushions, live-edge tables; hero ok), `kuta-hall-long` (long view of the hall towards the street windows; hero ok), `kuta-hookah-bar` (hookah counter with brick walls and paintings; hero ok).
- Kuta in December (Christmas decor, use only in December–early January): `kuta-xmas-door` (entrance with a snowy arch, two nutcrackers, WELCOME sign, "3PM–3AM" on the door; hero ok), `kuta-xmas-entrance` (wooden path to the decorated entrance, Santa, bean bags; a guest sits on the right, so inline only, never hero).
- `kuta-hall-guests`: guests' faces are visible. Do not use until Alex confirms.
- Seminyak: `sem-courtyard` (Santorini courtyard at night, neon bar stools; hero ok; `sem-night` is a landscape take of the same view), `sem-sign` (lit lion sign on the street, inline), `sem-fountain` (statue fountain in fog), `sem-bar` (round neon bar with stools, inline), `sem-bar-logo` (bar front with the HWS x Darkside Indonesia logo; hero ok), `sem-bar-rack` (round rack with glasses over the bar, hookahs on the counter, inline), `sem-terrace` (covered terrace with stools along the neon bar, dark, inline), `sem-hall` (hall with grey sofas and arches), `sem-hall-screen` (hall with sofas and the projector screen, dark, inline). `sem-bachata-night` (couples dancing bachata in the hall on a Tuesday night, a frame from Alex's video; faces small; for bachata and party topics).
- Seminyak light show (photos from Sept 2026): `sem-show-hws` (two dancers on the bar with LED "HWS" props; hero ok), `sem-show-fans` (LED fans, inline), `sem-show-blue` (blue LED fans, inline), `sem-show-pose` (two dancers in neon wigs at the logo, inline). Use them for parties, music and light shows. Captions must not name the dancers or promise a show on a given date.
- Not venue photos: `j-hookah` (hookah and a glass on black), `j-tea` (tea set), `j-night` (sunset over jungle and sea, generic Bali). Promo graphics with text (`j-cloud`, `j-combo`, `j-cocktails`): only for an article about that exact offer.

## Article format (`content/journal/<slug>.json`)
```json
{
 "slug": "kuta-rainy-evening",          // = file name, lowercase latin, hyphens
 "date": "2026-12-04",                  // YYYY-MM-DD, Bali date
 "venue": "kuta",                       // kuta | seminyak | both (sets the booking buttons)
 "image": "hall",                       // optional, a file in photos/ without .webp
 "card": "hall-m",                      // optional, thumbnail for the list
 "minutes": 4,                          // optional reading time
 "i18n": {
  "en": {"title": "...", "description": "...", "lead": "...", "body": [ ... ]},
  "id": {...}, "ru": {...}, "fr": {...}, "zh": {...}, "ja": {...}, "ar": {...}
 }
}
```
All 7 languages are required. Title up to ~60 characters, description 120–160 characters.
Body blocks: `["h", text]`, `["p", html]`, `["list", [html, ...]]`, `["tip", html]`, `["quote", text, who]`, `["facts", [[label, value], ...]]`, `["img", photo, caption, "wide"]`, `["faq", [[q, a], ...]]`, `["cta", title, text]`. Allowed inline HTML: `<b> <i> <a href>`.
Rating tokens work in text: `{kr} {kn}` Kuta, `{sr} {sn}` Seminyak, `{tr} {tn}` both (filled live from the Google rating sheet).
A booking box with WhatsApp and Google Maps buttons is added automatically at the end (or where a `cta` block stands).

## Content rules (the build refuses articles that break the first five)
1. Never mention VIP tables or VIP booking.
2. Never mention the boarding-pass bonus (it was cancelled).
3. Never mention taxes or service charge.
4. No swearing, no calls to drink or get drunk. Alcohol can be named as a menu item, never pushed.
5. Only WhatsApp numbers: Kuta +62 823-1475-0131 (`wa.me/6282314750131`), Seminyak +62 823-1475-0132 (`wa.me/6282314750132`).
6. Only real facts. Use what is on this site (main page texts in `i18n.js`, FAQ pages, existing articles, menu) and the facts below. Never invent prices, dishes, events, opening dates, awards or reviews. Quotes only from real Google reviews already on the site, with the name as shown there.
7. No keyword stuffing: write for a guest, mention the place name naturally, 1–3 times. Use 2–4 real search phrases per language from `content/journal/KEYWORDS.md` (see the rules there).
8. Opening hours are always 15:00–03:00, every day. Kuta address: Jl. Pantai Kuta (do not invent a house number). Seminyak: Jl. Camplung Tanduk.
9. Instagram: Kuta @hookahwelcomeshisha, Seminyak @hws_seminyak.
10. Do not name staff, partners or promoters.

## Announcements (Alex, 10.12.2026)
Every announcement (a card or block on the site, a Google or Instagram post, an offer, an event) always comes with pictures. Before publishing, show Alex a preview with the exact pictures; he approves the pictures first. Scheduled journal articles keep their own rules below.

## Facts you may use (besides the site)
- Tobacco: Darkside. The shisha master asks how strong you like it.
- Every Tuesday there is a bachata party at the Seminyak lounge, 21:00–01:00 (Alex, 10.12.2026); the kitchen and the bar are open all night. Entry price and line-up: not known, do not state. A permanent card for it sits in the Seminyak block of the main page (picture `sem-bachata-night`, chosen by Alex 10.12.2026) (`tue.*` texts in `i18n.js`, links to WhatsApp, the Seminyak menu and the journal article `bachata-tuesday-seminyak`).
- Seminyak has its own kitchen. Its menu page is `/menu/seminyak/` (link to it if useful). Every dish on the menu is available now and may be named in articles, posts and announcements (Alex, 10.12.2026; this replaces the rule of 05.12.2026 to write just "kitchen"). Name only dishes that are on the menu, with menu prices. Never name the kitchen partners or their brand, phone or Instagram.
- Live Google rating is on the site (use the tokens, never type the numbers).
- Kuta: free parking, a PS5 for guests, a short walk from Kuta Beach. Seminyak: a big hall, guests can put on their own music.
- Amenities (Alex, 10.12.2026; shown per lounge in «Good to know» on the main page): both lounges have free Wi-Fi, food, cocktails and beer, hookah, table bookings, payment by cash, card or QR, wheelchair access and free parking. Kuta: terrace with neon lights and tropical plants, a PlayStation 5 for guests, a neon art hall. Seminyak: terrace with a fountain, a big screen for sports broadcasts and movie nights (watch for announcements; never promise a match or film on a date), a dance floor, a neon bar. No delivery or takeaway is listed.
- Big groups are welcome at both lounges: the team moves sofas and tables so the whole group sits together.
- Every sixth hookah is free for regulars (stamp card).
- Tea & Cloud Harmony Set (400K): premium Chinese tea plus a hookah of the guest’s choice: electronic, Signature Mix or Premium, same price (Alex, 10.12.2026).
- Offers, the same in Kuta and Seminyak (Alex, 09.12.2026): any hookah + a signature cocktail for 100K instead of 125K; Electric Happy Hour, Tuesday to Friday, order 15:00–19:00: 250K (electronic hookah, one 50-minute session + one coffee, soft drink or water) and 450K (two 50-minute bowls + two such drinks); cocktail set 3+1 for 333K.
- New Year's Eve, 31 December 2026: both lounges are open and take table bookings on WhatsApp. Seats are limited: Kuta has few tables; Seminyak has more room, but tables there should still be booked in advance. Seminyak will host a New Year party: program, entry, prices, line-up and end time are not known yet, do not state them (Alex will give details). Booking for 31.12 (Alex, 10.12.2026): the team sends photos and video so the guest picks the spot, the number of guests and the time; the booking is paid in full in advance, by transfer or in cash at the lounge; the table is set and ready by arrival. Instead of a set a guest can pay a deposit and order from the menu that night; anything above the deposit is a separate bill. A guest can also build their own table from the menu on this site, send the order on WhatsApp and pay; the team sets that table for their time. Kuta: once the tables are booked out, guests without a booking cannot get in. Seminyak: even when all tables are booked, the big bar area inside and outside has bar stools for guests without a table. New Year table sets (for 2, 4 and 8) are being prepared: prices approved 10.12: in announcements always show the final amounts, 1 250K for 2, 2 400K for 4, 4 590K for 8, 575K per extra guest (never mention tax); dishes may be named. Kitchen's answers (12.12): sets and prices final, no dish changes; up to 60–70 sets per lounge; set orders until 29.12, free cancellation until 28.12 (the kitchen buys produce from 29.12); vegetarian or allergy versions made on request; own table or deposit: food minimum 300K; extra guest above eight gets one dish of their choice. Kuta food that night is cooked in the kitchen next door and brought to the tables (Alex, 12.12). Still open: food hours on 31.12, guest cancellation policy, Seminyak party entry. Published 12.12.2026 with Alex's go: posters `photos/nye-sets-<lang>.webp` (7 languages, built from menu photos), the `#nye` band on the main page (`nye.*` texts at the end of `i18n.js`, `data-nyeimg`/`data-nyewa`/`data-nyemenu`), and the `nye` group first in both menus (`content/kitchen/seminyak.json`). New Year bookings go to one booking number, +62 822-7407-5007 (`wa.me/6282274075007`, `tel:+6282274075007`; English and Indonesian), the only exception to rule 5 and only for New Year's Eve; the person behind it is not named. Remove the band, the menu group and the number after 1 January 2027.

## Publishing an article
1. Pick the topic: the first line in `content/journal/TOPICS.md` without a slug after it. Skip topics whose slug already exists, topics marked (on hold), and topics marked (not before YYYY-MM-DD) while the Bali date is earlier.
2. Read `content/journal/KEYWORDS.md`. Write English first (600–900 words: lead, 3–5 sections, a tip, 3 FAQ items) with 2–4 of its phrases, then translate into id, ru, fr, zh (Simplified), ja, ar so each reads as if written by a native speaker for tourists. Arabic and Japanese: natural, not literal.
3. Save `content/journal/<slug>.json`, run `python3 tools/build_journal.py`. Fix every error it prints.
4. Mark the topic in TOPICS.md: append ` → <slug> (<date>)` to its line.
5. Commit (`git -c user.name=indohookah-wq -c user.email=indohookah-wq@users.noreply.github.com commit`) and `git -c push.negotiate=true push origin main`.
6. Check the deploy: `gh api repos/indohookah-wq/hws-darkside/actions/runs --jq '.workflow_runs[0] | [.status,.conclusion]'` until `completed success`.
7. Tell Alex in Russian: title (with Russian translation), one-line summary, link `https://hws-darkside.com/ru/journal/<slug>/` and the English link.
