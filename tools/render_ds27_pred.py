#!/usr/bin/env python3
"""Render the 2027 prediction card pictures (run once, outputs are committed):
  mixbook/ds27/card-front.webp       front of the card, 630 x 880
  mixbook/ds27/pred/<lang>-<n>.jpg   share picture, front + back side by side, 1200 x 630

Needs Playwright with Chromium. Run from the repository root:  python3 -I tools/render_ds27_pred.py
"""
import asyncio
import base64
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from ds27_pred import CARD_CSS, GOLD, PRED, back_html  # noqa: E402

from PIL import Image  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

ART = ROOT / "mixbook" / "ds27" / "01-z.webp"  # the book's cover, the card front uses its picture
OUT = ROOT / "mixbook" / "ds27"


def art_uri():
    im = Image.open(ART).convert("RGB").crop((0, 560, 1341, 1700))  # picture without the cover texts
    b = io.BytesIO()
    im.save(b, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


FRONT_CSS = f"""
.pcf{{position:relative;width:63em;height:88em;overflow:hidden;color:#fff;border-radius:2.6em;background:#05060c;font-family:Montserrat,Arial,sans-serif;text-align:center}}
.pcf .art{{position:absolute;left:0;top:0;width:63em;height:59em;background-position:0% 30%;background-size:cover}}
.pcf .tf{{position:absolute;left:0;right:0;top:0;height:13em;background:linear-gradient(180deg,rgba(5,6,12,.75),rgba(5,6,12,0))}}
.pcf .bf{{position:absolute;left:0;right:0;top:37em;height:24em;background:linear-gradient(180deg,rgba(5,6,12,0),#05060c 92%)}}
.pcf .h{{position:absolute;top:1.62em;left:0;right:0;font-weight:600;font-size:1.98em;letter-spacing:.42em;padding-left:.42em}}
.pcf .y{{position:absolute;top:54.2em;left:0;width:63em;height:13em}}
.pcf .y svg{{display:block;width:100%;height:100%}}
.pcf .c{{position:absolute;top:29.73em;left:0;right:0;font-weight:700;font-size:2.26em;letter-spacing:.38em;padding-left:.38em}}
.pcf .m{{position:absolute;top:27.63em;left:0;right:0;font-family:"Archivo Black",Montserrat,sans-serif;font-size:2.7em;letter-spacing:.04em}}
.pcf .m i{{font:italic 400 1.18em Lora,Georgia,serif;margin:0 .2em;color:{GOLD}}}
.pcf .m small{{display:block;font:600 .51em Montserrat,sans-serif;letter-spacing:.55em;padding-left:.55em;margin-top:.5em;color:#cfc7b8}}
"""


def front_html(art):
    return (f'<div class="pcf"><div class="art" style="background-image:url({art})"></div><div class="tf"></div><div class="bf"></div>'
            '<div class="h">HAPPY NEW YEAR</div>'
            '<div class="y"><svg viewBox="0 0 630 130"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" stop-color="#fff3cf"/><stop offset=".55" stop-color="#d8b36a"/><stop offset="1" stop-color="#a8823e"/>'
            '</linearGradient></defs><text x="315" y="112" text-anchor="middle" font-family="Archivo Black" font-size="140" '
            'letter-spacing="3" fill="url(#g)">2027</text></svg></div>'
            '<div class="c">PREDICTION CARD</div><div class="m"><span class="hx" style="font-size:1.35em">HWS &amp; Darkside</span><small>KUTA · SEMINYAK · BALI</small></div></div>')


PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Lora;src:url(file:///usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf);font-style:italic;font-weight:400 700}
*{margin:0;padding:0;box-sizing:border-box}body{background:#000}
%s
#one{font-size:10px;width:630px;height:880px}
#share{width:1200px;height:630px;position:relative;overflow:hidden;
  background:radial-gradient(ellipse at 50%% 45%%,#2a2416 0,#0d0c10 45%%,#050507 100%%)}
#share .sn{position:absolute;color:rgba(255,255,255,.08);font-family:"DejaVu Sans"}
#share .a,#share .b{position:absolute;top:39px;font-size:6.2px;box-shadow:0 18px 50px rgba(0,0,0,.7);border-radius:16px}
#share .a{left:192px;transform:rotate(-4deg)}
#share .b{left:618px;transform:rotate(3deg)}
</style></head><body>%s</body></html>"""


def logo_css():
    """brand/logo.css with the lettering inside, because set_content() pages have no site root."""
    css = (ROOT / "brand" / "logo.css").read_text(encoding="utf-8")
    for f in ("hws-x-darkside-indonesia.svg", "hws-x-darkside.svg"):
        uri = "data:image/svg+xml;base64," + base64.b64encode((ROOT / "brand" / f).read_bytes()).decode()
        css = css.replace(f"/brand/{f}", uri)
    return css


async def main():
    art = art_uri()
    logo = logo_css()
    flakes = "".join(f'<span class="sn" style="left:{x}px;top:{y}px;font-size:{s}px">❄</span>'
                     for x, y, s in [(60, 70, 40), (1100, 90, 52), (1040, 500, 34), (110, 480, 46), (560, 20, 22), (590, 590, 26)])
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page()
        await pg.set_content(PAGE % (logo + FRONT_CSS + CARD_CSS, f'<div id="one">{front_html(art)}</div>'))
        await pg.wait_for_timeout(500)
        png = await pg.locator("#one").screenshot(omit_background=True)
        Image.open(io.BytesIO(png)).save(OUT / "card-front.webp", quality=88, method=6)
        (OUT / "pred").mkdir(exist_ok=True)
        await pg.set_viewport_size({"width": 1200, "height": 630})
        for lang in PRED:
            for n in range(1, 17):
                body = f'<div id="share">{flakes}<div class="a">{front_html(art)}</div><div class="b">{back_html(lang, n)}</div></div>'
                await pg.set_content(PAGE % (logo + FRONT_CSS + CARD_CSS, body))
                await pg.wait_for_timeout(120)
                png = await pg.locator("#share").screenshot()
                Image.open(io.BytesIO(png)).convert("RGB").save(OUT / "pred" / f"{lang}-{n}.jpg", quality=84, optimize=True)
        await b.close()
    print("OK: card-front.webp + %d share pictures" % (len(PRED) * 16))


asyncio.run(main())
