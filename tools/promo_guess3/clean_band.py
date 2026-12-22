import numpy as np, sys
from PIL import Image, ImageFilter
G = sys.argv[1]
from pathlib import Path
src = Image.open(Path(__file__).resolve().parents[2] / "promo" / "guess-3-flavors-en.jpg")  # Alex's poster
band = src.crop((240, 752, 1840, 1342)).resize((1080, 398), Image.LANCZOS)
a = np.asarray(band).astype(np.float32).copy()
mask = np.zeros(a.shape[:2], np.uint8)
for x0, x1 in ((322, 354), (710, 742)):
    ref = np.median(a[100:112, x0:x1], axis=0)       # plain shaft just below the letters, per column
    a[0:100, x0:x1] = ref[None, :, :]
    mask[0:102, x0 - 2:x1 + 2] = 255
out = Image.fromarray(a.clip(0, 255).astype(np.uint8))
bl = out.filter(ImageFilter.GaussianBlur(1.2))
mk = Image.fromarray(mask).filter(ImageFilter.GaussianBlur(1.5))
out = Image.composite(bl, out, mk)
out.save(G + "/band.jpg", quality=95)
w = Image.new("RGB", (400, 400))
w.paste(out.crop((290, 0, 390, 200)).resize((200, 400)), (0, 0))
w.paste(out.crop((670, 0, 770, 200)).resize((200, 400)), (200, 0))
w.save(G + "/shafts2.jpg")
