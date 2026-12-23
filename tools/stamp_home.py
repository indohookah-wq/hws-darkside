#!/usr/bin/env python3
"""Renew the ?v= of home/live.*, home/flow.* and menu/fx.js and mixbook/covers.js in the 7 main pages. Run after changing any file in home/, menu/fx.js or mixbook/covers.js."""
import hashlib, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent
h = lambda *p: hashlib.md5(b"".join(x.read_bytes() for x in p)).hexdigest()[:8]
v, fx = h(*sorted([*(R / "home").glob("live*"), *(R / "home").glob("flow*")])), h(R / "menu/fx.js")
cv = h(R / "mixbook/covers.js")
for l in ("", "id/", "ru/", "fr/", "zh/", "ja/", "ar/"):
    p = R / l / "index.html"; s = p.read_text(encoding="utf-8")
    s = re.sub(r"(/home/(?:live|flow)\.(?:css|js)\?v=)\w+", rf"\g<1>{v}", s)
    s = re.sub(r'data-v="\w+"', f'data-v="{v}"', s)
    s = re.sub(r"(/menu/fx\.js\?v=)\w+", rf"\g<1>{fx}", s)
    s = re.sub(r"(/mixbook/covers\.js\?v=)\w+", rf"\g<1>{cv}", s)
    p.write_text(s, encoding="utf-8")
print("home", v, "fx", fx)
