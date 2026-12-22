#!/usr/bin/env python3
"""Picture of the Signature Mix card on the main page: our printed Mixbook cover (mixbook/p/01.webp) as a standing book in smoke."""
import cv2, numpy as np
from pathlib import Path
R = Path(__file__).resolve().parent.parent
W, H = 750, 840
bg = cv2.resize(cv2.imread(str(R / "home/img/hk-express.webp")), (W, H))
bg = cv2.GaussianBlur(cv2.resize(bg[60:460, 60:690], (W, H)), (0, 0), 14)
bg = cv2.convertScaleAbs(bg, alpha=1.15)
cover = cv2.imread(str(R / "mixbook/p/01.webp")); h, w = cover.shape[:2]
# front cover: spine side a little nearer; page block on the right
q = np.float32([[158, 44], [588, 72], [588, 690], [158, 742]])
def warp(img, dst):
    hh, ww = img.shape[:2]
    m = cv2.getPerspectiveTransform(np.float32([[0, 0], [ww, 0], [ww, hh], [0, hh]]), np.float32(dst))
    return cv2.warpPerspective(img, m, (W, H), flags=cv2.INTER_AREA)
def put(dst, img, quad, op=1.0):
    mask = np.zeros((H, W), np.uint8); cv2.fillConvexPoly(mask, np.int32(np.round(np.float32(quad) * 16)), 255, cv2.LINE_AA, 4)
    a = (mask.astype(np.float32) / 255 * op)[..., None]
    return (dst * (1 - a) + img * a).astype(np.uint8)
glow = np.zeros_like(bg); cv2.fillConvexPoly(glow, np.int32(q[[0, 1, 2, 3]] + [[-14, -10], [30, -10], [30, 10], [-14, 10]]), (255, 90, 200))
glow[:, W // 2:] = np.where(glow[:, W // 2:].any(2, keepdims=True), (238, 211, 34), 0)
bg = cv2.addWeighted(bg, 1, cv2.GaussianBlur(glow, (0, 0), 34), .75, 0)
pages = np.full((600, 40, 3), 225, np.uint8); pages[:, ::4] = 170
pq = [[588, 72], [614, 84], [614, 678], [588, 690]]
bg = put(bg, warp(pages, pq), pq)
c = warp(cover, q)
out = put(bg, c, q)
cv2.polylines(out, [np.int32(q * 16)], True, (150, 140, 150), 1, cv2.LINE_AA, 4)
cv2.line(out, (170, 46), (170, 740), (70, 64, 70), 2, cv2.LINE_AA)  # fold by the spine
cv2.imwrite(str(R / "home/img/hk-signature.webp"), out, [cv2.IMWRITE_WEBP_QUALITY, 84])
cv2.imwrite(str(R / "home/img/hk-signature-m.webp"), cv2.resize(out, (375, 420), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 82])
# the book alone on a transparent ground, for the reader (always shown whole)
al = np.zeros((H, W), np.uint8)
for poly in (pq, q): cv2.fillConvexPoly(al, np.int32(np.round(np.float32(poly) * 16)), 255, cv2.LINE_AA, 4)
cv2.imwrite(str(R / "home/img/hk-signature-book.webp"), cv2.merge([out, al])[36:750, 150:622], [cv2.IMWRITE_WEBP_QUALITY, 86])
