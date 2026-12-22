#!/usr/bin/env python3
"""Vector copies of the lockup on our Mixbook cover (HWS x DARKSIDE INDONESIA and the lion): brand/*.svg, white.
Source: mixbook/p/01-z.webp. Run: python3 tools/make_logo.py"""
from pathlib import Path
import cv2, numpy as np
R = Path(__file__).resolve().parents[1]
src = cv2.imread(str(R / "mixbook/p/01-z.webp"), cv2.IMREAD_GRAYSCALE)
UP = 6

def trace(img, name, thr=140, pad=6):
    ys, xs = np.where(img > thr)
    img = img[max(0, ys.min() - pad):ys.max() + pad, max(0, xs.min() - pad):xs.max() + pad]
    h, w = img.shape
    big = cv2.GaussianBlur(cv2.resize(img, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC), (0, 0), UP * .55)
    cs, _ = cv2.findContours((big > thr).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    d = []
    for c in cs:
        if cv2.contourArea(c) < 60 * UP: continue
        c = cv2.approxPolyDP(c, UP * .16, True)[:, 0] / UP
        d.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in c) + "Z")
    (R / "brand" / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><path fill="#fff" fill-rule="evenodd" d="{"".join(d)}"/></svg>\n')
    print(name, w, h, (R / "brand" / name).stat().st_size // 1024, "KB")

full = src[1690:1960, 190:1470].copy()
trace(full, "hws-x-darkside-indonesia.svg")
short = full.copy(); short[1862 - 1690:, 990 - 190:] = 0   # without the small INDONESIA line, for the header
trace(short, "hws-x-darkside.svg")
trace(src[700:1510, 470:1180].copy(), "lion.svg", thr=150)
