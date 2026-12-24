#!/usr/bin/env python3
"""Build the table-plan booking pages: /book/<venue>/ and /<lang>/book/<venue>/ for Kuta and Seminyak.

Source per venue: tools/booking/<venue>.tpl.html (floor plan drawn by Gemini: Kuta 12.12.2026, Seminyak 20.12.2026,
made multilingual) and content/booking/<venue>.json (texts in 7 languages, tables, WhatsApp numbers).
The page speaks the guest's language; the WhatsApp message to the team is English
(Indonesian on the Indonesian page). Run: python3 tools/build_booking.py
"""
import re
import html, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ["en", "id", "ru", "fr", "zh", "ja", "ar", "hi"]
LANG_LABEL = {"en": "EN", "id": "ID", "ru": "RU", "fr": "FR", "zh": "中文", "ja": "日本語", "ar": "عربي", "hi": "हिन्दी"}
HREFLANG = {"zh": "zh-Hans"}
SITE = "https://hws-darkside.com"
MAX_GUESTS = 30  # big groups: the team moves sofas and tables together (CLAUDE.md)
TIMES = ["15:00", "16:00", "17:00", "18:00", "19:00", "20:00", "21:00", "22:00", "23:00", "00:00", "01:00", "02:00"]

# English / Indonesian words for the message to the team
MSG = {
    "en": {"hi": "Hi! I'd like to book a table at HWS & Darkside {v}.", "table": "Table", "hall": "Hall", "terrace": "Terrace",
           "date": "Date", "time": "Time", "guests": "Guests", "name": "Name", "phone": "Phone", "note": "Wishes", "loc": "en-GB",
           "join": "more than this table seats: please join tables"},
    "id": {"hi": "Halo! Saya mau pesan meja di HWS & Darkside {v}.", "table": "Meja", "hall": "Ruangan", "terrace": "Teras",
           "date": "Tanggal", "time": "Jam", "guests": "Tamu", "name": "Nama", "phone": "Telepon", "note": "Permintaan", "loc": "id-ID",
           "join": "lebih dari kapasitas meja ini: mohon gabungkan meja"},
}

SCRIPT = r"""
const D = __DATA__;
const T = D.tables;
let selected = null, zone = 'indoor';
const $ = id => document.getElementById(id);
const BALI_TODAY = (() => { try { return new Intl.DateTimeFormat('en-CA', {timeZone: 'Asia/Makassar'}).format(new Date()); } catch (e) { return new Date().toISOString().slice(0, 10); } })();
function switchZone(z) {
  zone = z === 'outdoor' ? 'outdoor' : 'indoor';
  $('svg-indoor').classList.toggle('hidden', zone !== 'indoor');
  $('svg-outdoor').classList.toggle('hidden', zone !== 'outdoor');
  $('tab-indoor').classList.toggle('active', zone === 'indoor');
  $('tab-outdoor').classList.toggle('active', zone === 'outdoor');
  renderChips();
  if (!selected || T[selected].zone !== zone) selectTable(Object.keys(T).find(k => T[k].zone === zone), true);
}
function goZone(z) {
  switchZone(z);
  const tabs = document.querySelector('.tabs');
  if (tabs && tabs.getBoundingClientRect().top < 0) tabs.scrollIntoView({behavior: 'smooth', block: 'start'});
}
function renderChips() {
  const bar = $('chips-bar'); bar.innerHTML = '';
  Object.keys(T).filter(k => T[k].zone === zone).forEach(k => {
    const b = document.createElement('button'); b.type = 'button';
    b.className = 'chip' + (k === selected ? ' active' : '');
    b.textContent = k + ' · ' + T[k].title; b.onclick = () => selectTable(k);
    bar.appendChild(b);
  });
}
function selectTable(id) {
  if (!T[id]) return;
  const t = T[id]; selected = id;
  if (window.hwsTrack) hwsTrack('table_select', {venue: D.venue, table: id});
  if (t.zone !== zone) { zone = t.zone; switchZone(zone); }
  document.querySelectorAll('.table-group').forEach(el => el.classList.toggle('selected', el.id === 'node-' + id));
  $('sel-zone-badge').textContent = t.zone === 'indoor' ? D.s.zoneIn : D.s.zoneOut;
  $('sel-title').textContent = D.s.tableWord + ' ' + id + ' · ' + t.title;
  $('sel-desc').textContent = t.desc;
  $('sel-cap-num').textContent = t.cap; $('sel-cap-sub').textContent = t.sub;
  const g = $('guest-count'), prev = parseInt(g.value, 10) || 2; g.innerHTML = '';
  for (let i = t.min; i <= D.maxg; i++) { const o = document.createElement('option'); o.value = o.textContent = String(i); g.appendChild(o); }
  g.value = String(Math.min(Math.max(prev, t.min), D.maxg));
  renderChips(); updatePreview();
}
function fmtDate(d) { if (!d) return '-'; try { return new Date(d + 'T12:00:00Z').toLocaleDateString(D.m.loc, {weekday: 'short', day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC'}); } catch (e) { return d; } }
function buildMessage() {
  const t = T[selected], m = D.m, v = id => $(id).value.trim().slice(0, 140);
  const lines = [m.hi,
    m.table + ': ' + selected + ' · ' + (t.zone === 'indoor' ? m.hall : m.terrace) + ' · ' + t.team,
    m.date + ': ' + fmtDate($('book-date').value), m.time + ': ' + $('book-time').value,
    m.guests + ': ' + $('guest-count').value + (tooMany() ? ' (' + m.join + ')' : '')];
  if (v('guest-name')) lines.push(m.name + ': ' + v('guest-name'));
  if (v('guest-phone')) lines.push(m.phone + ': ' + v('guest-phone'));
  if (v('guest-note')) lines.push(m.note + ': ' + v('guest-note'));
  return lines.join('\n');
}
function tooMany() { return selected && (parseInt($('guest-count').value, 10) || 0) > T[selected].max; }
function updatePreview() {
  if (!selected) return;
  const h = $('guest-more'), over = tooMany();
  h.hidden = !over; if (over) h.textContent = D.s.more.replace('{n}', T[selected].max);
  $('wa-preview').textContent = buildMessage();
}
function sendWhatsApp() {
  let num = D.wa;
  if ($('book-date').value === '2026-12-31') num = D.nye; /* New Year's Eve bookings go to the New Year booking number; remove this line after 1 January 2027 */
  const url = 'https://wa.me/' + num + '?text=' + encodeURIComponent(buildMessage());
  if (window.hwsTrack) hwsTrack('booking_whatsapp', {venue: D.venue, method: 'table_plan', table: selected, guests: $('guest-count').value});
  const w = window.open(url, '_blank'); if (w) { try { w.opener = null; } catch (_) {} } else location.href = url;
}
document.querySelectorAll('.zone-link').forEach(g => g.addEventListener('keydown', e => {
  if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); goZone(g.id === 'go-hall' ? 'indoor' : 'outdoor'); } }));
document.querySelectorAll('.table-group').forEach(g => { g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button');
  g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); selectTable(g.id.replace('node-', '')); } }); });
const di = $('book-date'); di.min = BALI_TODAY; di.value = BALI_TODAY;
$('book-time').value = '20:00';
const want = (location.hash || '').replace('#', '').toUpperCase();
selected = null; switchZone(T[want] ? T[want].zone : 'indoor'); selectTable(T[want] ? want : D.def, true);
"""


def url(lang, path):
    return ("" if lang == "en" else "/" + lang) + path


VENUES = ("kuta", "seminyak")


def main():
    paths = []
    for venue in VENUES:
        build(venue)
        paths.append(f"/book/{venue}/")
    sitemap(paths)


def waw(t):
    """An escaped button text with the word WhatsApp in its own span: it is green and beats (brand/logo.css, .waw)."""
    return "<span>" + re.sub(r"(WhatsApp|واتساب)", r'<b class="waw">\1</b>', t) + "</span>"


def build(venue):
    data = json.load(open(os.path.join(ROOT, f"content/booking/{venue}.json"), encoding="utf-8"))
    tpl = open(os.path.join(ROOT, f"tools/booking/{venue}.tpl.html"), encoding="utf-8").read()
    S = data["strings"]
    path = f"/book/{venue}/"
    for lang in LANGS:
        s = {k: v[lang] for k, v in S.items()}
        team = "id" if lang == "id" else "en"
        tables = {}
        for tid, t in data["tables"].items():
            tables[tid] = {"zone": t["zone"], "min": t["min"], "max": t["max"], "title": t["title"][lang], "desc": t["desc"][lang],
                           "cap": S[t["cap"]][lang], "sub": S[t["sub"]][lang], "team": t["title"][team]}
        m = dict(MSG[team], hi=MSG[team]["hi"].format(v=data["venue"]))
        js_data = {"tables": tables, "s": {k: s[k] for k in ("zoneIn", "zoneOut", "tableWord", "more")}, "m": m, "venue": venue,
                   "wa": data["whatsapp"], "nye": data["nye_whatsapp"], "def": data["default_table"], "maxg": MAX_GUESTS}
        script = SCRIPT.replace("__DATA__", json.dumps(js_data, ensure_ascii=False).replace("</", "<\\/"))
        langs = "".join(f'<a href="{url(l, path)}"{" class=\"on\"" if l == lang else ""} hreflang="{HREFLANG.get(l, l)}" lang="{l}">{LANG_LABEL[l]}</a>' for l in LANGS)
        hreflang = "\n".join(f'  <link rel="alternate" hreflang="{HREFLANG.get(l, l)}" href="{SITE}{url(l, path)}">' for l in LANGS)
        hreflang += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}{path}">'
        times = "".join(f'<option value="{t}">{t}</option>' for t in TIMES)
        fill = {k: html.escape(v, quote=True) for k, v in s.items()}
        fill.update({"lang": lang, "dir": "rtl" if lang == "ar" else "ltr", "canonical": SITE + url(lang, path), "hreflang": hreflang,
                     "langs": langs, "home": url(lang, "/"), "menuUrl": url(lang, f"/menu/{venue}/"), "kutaUrl": url(lang, "/book/kuta/"), "semUrl": url(lang, "/book/seminyak/"),
                     "times": times, "script": script})
        fill["btn"] = waw(fill["btn"])
        out = tpl
        for k, v in fill.items():
            out = out.replace("{{" + k + "}}", v)
        left = [p for p in out.split("{{")[1:]]
        if left:
            sys.exit(f"{venue} {lang}: unfilled placeholders: " + ", ".join(p.split('}}')[0] for p in left[:5]))
        d = os.path.join(ROOT, url(lang, path).lstrip("/"))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
    print(f"OK: booking plan, {data['venue']}, {len(data['tables'])} tables x {len(LANGS)} languages")


def sitemap(paths):
    """Replace the /book/ entries of sitemap.xml, keep everything else."""
    import datetime, re
    p = os.path.join(ROOT, "sitemap.xml")
    sm = open(p, encoding="utf-8").read()
    sm = re.sub(r"\s*<url><loc>[^<]*/book/[^<]*</loc>.*?</url>", "", sm, flags=re.S)
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    block = ""
    for path in paths:
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{HREFLANG.get(l, l)}" href="{SITE}{url(l, path)}"/>' for l in LANGS)
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{path}"/>'
        block += "".join(f"\n  <url><loc>{SITE}{url(l, path)}</loc><lastmod>{today}</lastmod>{alts}\n  </url>" for l in LANGS)
    sm = sm.replace("\n</urlset>", block + "\n</urlset>")
    open(p, "w", encoding="utf-8").write(sm)


if __name__ == "__main__":
    main()
