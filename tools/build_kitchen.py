#!/usr/bin/env python3
"""Build the Seminyak kitchen menu page in 7 languages.

Source: content/kitchen/seminyak.json (dishes, prices, English descriptions, photos)
        content/kitchen/i18n/<lang>.json (translations of UI, group and subgroup titles, notes and descriptions)
Output: menu/<venue>/index.html and <lang>/menu/<venue>/index.html for venue in seminyak, kuta (same menu), sitemap entries.
Photos: menu/seminyak/img/*.webp (cut from the kitchen's PDF on 05.12.2026, to be replaced by our own photos).
Dish names stay in English in every language (that is how guests order them).

Run from the repository root:  python3 tools/build_kitchen.py         (fails on any missing translation)
                                python3 tools/build_kitchen.py --draft (English fallback for missing ones)
"""
import json
import urllib.parse, re, sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_journal import ROOT, SITE, LANGS, esc, head, nav, footer, cta_html, sitemap_block

SRC = ROOT / "content" / "kitchen"
IMG = "/menu/seminyak/img/"
FORBIDDEN = [r"\btax", r"service charge", r"\bvip\b", r"royal\s*bharat", r"8191\s*159\s*3122", r"0819\s*1159"]

UI_KEYS = ["title", "desc", "h1", "lead", "veg", "photos_note", "sections"]

CSS = """
.km-nav{position:sticky;top:0;z-index:5;display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;
 margin:0 -16px 6px;padding:10px 16px;background:rgba(12,9,18,.94);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.km-nav::-webkit-scrollbar{display:none}
.km-nav a{flex:0 0 auto;padding:7px 14px;border:1px solid var(--line);border-radius:999px;color:var(--text);text-decoration:none;font-size:14px;line-height:1.3;white-space:nowrap}
.km-nav a:hover{border-color:var(--violet)}
.km-g{scroll-margin-top:70px;margin:38px 0 0}
.km-g>h2{font-size:21px;text-transform:uppercase;letter-spacing:.1em;margin:0;padding-bottom:12px;border-bottom:1px solid var(--line)}
.km-strip{display:flex;gap:10px;overflow-x:auto;scrollbar-width:none;margin:16px 0 4px}
.km-strip::-webkit-scrollbar{display:none}
.km-strip img{height:128px;width:auto;border-radius:12px;flex:0 0 auto;background:var(--panel)}
.km-s>h3{display:flex;align-items:center;flex-wrap:wrap;gap:8px;font-size:13px;font-weight:600;text-transform:uppercase;letter-spacing:.12em;color:var(--muted);margin:24px 0 2px}
.km-veg{display:inline-flex;align-items:center;gap:6px;font-size:11px;letter-spacing:.1em;color:#8fdcb2;border:1px solid #2c5a43;border-radius:999px;padding:1px 9px}
.km-veg::before{content:"";width:6px;height:6px;border-radius:50%;background:#3ecf8e}
.km-note{color:var(--muted);font-size:14px;margin:4px 0 4px}
.km-i{display:grid;grid-template-columns:1fr auto;column-gap:14px;padding:13px 0;border-bottom:1px solid var(--line)}
.km-i.ph{grid-template-columns:88px 1fr auto;grid-template-rows:auto 1fr}
.km-i img{grid-row:1/3;width:88px;height:88px;object-fit:cover;border-radius:12px;background:var(--panel)}
.km-n{font-weight:700;line-height:1.35}
.km-p{font-weight:700;white-space:nowrap;text-align:end;line-height:1.35}
.km-d{grid-column:1/-1;color:var(--muted);font-size:15px;line-height:1.5;margin-top:3px}
.km-i.ph .km-d{grid-column:2/-1;align-self:start}
.km-foot{color:var(--muted);font-size:14px;margin:22px 0 0}
.km-poster{display:block;width:100%;max-width:420px;height:auto;border-radius:16px;margin:18px 0 6px}
.km-book{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0 4px}
.km-book a{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:10px 20px;border-radius:999px;border:1px solid var(--line);color:var(--text);text-decoration:none;font-weight:700;font-size:15px}
.km-book a.hot{background:#25d366;border-color:#25d366;color:#08210f}
.km-switch{display:inline-block;padding:9px 16px;border:1px solid var(--line);border-radius:999px;color:var(--text);text-decoration:none;font-size:15px}
"""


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


def build_page(lang, data, tr, missing, venue="seminyak"):
    T = make_t(lang, tr, missing)
    ui = {k: T("ui", k, tr["en"]["ui"][k]) for k in UI_KEYS + ["to_kuta", "to_sem"]}
    if venue != "seminyak":
        for k in UI_VENUE_KEYS:
            ui[k] = tr[lang].get(f"ui_{venue}", {}).get(k) or tr["en"][f"ui_{venue}"][k]
    pv = lambda l: path(l, venue)
    other = "kuta" if venue == "seminyak" else "seminyak"
    switch = f'<p><a class="km-switch" href="{path(lang, other)}">{esc(ui["to_kuta" if other == "kuta" else "to_sem"])}</a></p>'
    sizes = data["photo_size"]

    def img(name, cls=""):
        w, h = sizes.get(name, (480, 360))
        return f'<img src="{IMG}{name}" width="{w}" height="{h}" alt="" loading="lazy" decoding="async"{cls}>'

    chips, body = [], []
    for g in data["groups"]:
        gt = T("groups", g["id"], g["title"])
        chips.append(f'<a href="#{g["id"]}">{esc(gt)}</a>')
        parts = [f'<section class="km-g" id="{g["id"]}"><h2>{esc(gt)}</h2>']
        if g.get("poster"):
            pp = "/photos/" + g["poster"] + "-" + lang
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
                parts.append(f'<div class="{cls}">{alt_img}<div class="km-n"><bdi>{esc(nm)}</bdi></div>'
                             f'<div class="km-p" dir="ltr">{esc(it["price"])}</div>'
                             + (f'<div class="km-d">{esc(d)}</div>' if d else "") + "</div>")
            parts.append("</div>")
        parts.append("</section>")
        body.append("".join(parts))

    ld = {"@context": "https://schema.org", "@type": "Menu", "name": ui["title"], "inLanguage": lang,
          "url": SITE + pv(lang), "description": ui["desc"],
          "hasMenuSection": [{"@type": "MenuSection", "name": T("groups", g["id"], g["title"]),
                              "hasMenuItem": [{"@type": "MenuItem", "name": it["name"],
                                               "offers": {"@type": "Offer", "price": it["price"].split("/")[0].strip().replace("K", "000"),
                                                          "priceCurrency": "IDR"}}
                                              for s in g["subs"] for it in s["items"] if re.search(r"\d", it["price"])]}
                             for g in data["groups"] if g["id"] not in ("offers", "nye")]}
    extra = f"<style>{CSS}</style>" + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    h = head(lang, ui["title"], ui["desc"], pv(lang), pv, "website", "/photos/" + ("sem-bar-logo" if venue == "seminyak" else "kuta-hookah-bar") + ".webp", extra)
    page = (h + nav(lang, pv) +
            f'<h1>{esc(ui["h1"])}</h1><p class="lead">{esc(ui["lead"])}</p>' + switch +
            f'<nav class="km-nav" aria-label="{esc(ui["sections"])}">{"".join(chips)}</nav>'
            + "".join(body) +
            f'<p class="km-foot">{esc(ui["photos_note"])}</p>'
            + cta_html(lang, venue) + footer(lang))
    return page


def check(html, lang):
    text = re.sub(r"<[^>]+>", " ", html).lower()
    for pat in FORBIDDEN:
        if re.search(pat, text):
            sys.exit(f"{lang}: forbidden text matches {pat}")


def sitemap_update():
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    blocks = re.findall(r"  <url>.*?</url>", sm, flags=re.S)
    keep = [b for b in blocks if not re.search(r"/menu/(seminyak|kuta)/", re.search(r"<loc>(.*?)</loc>", b).group(1))]
    add = [sitemap_block(path(l, v), date.today().isoformat(), lambda x, v=v: path(x, v)) for v in VENUES for l in LANGS]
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
