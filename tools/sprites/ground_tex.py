# 2x2 doku ızgarasını keser, dikişsiz yapar, 512px kaydeder:
#   python3 tools/sprites/ground_tex.py <resim> ad1 ad2 ad3 ad4   (sol üst, sağ üst, sol alt, sağ alt)
# Dikişsiz: yarım kaydırılmış kopya kenarlarda harmanlanır (kenarlar karşı kenara devam eder).
import sys, numpy as np
from PIL import Image
f, names = sys.argv[1], sys.argv[2:]
im = np.array(Image.open(f).convert('RGB')).astype(np.float32)
nw = im.min(2) < 240
rows = np.nonzero(nw.mean(1) > 0.5)[0]; cols = np.nonzero(nw.mean(0) > 0.5)[0]
def runs(a):
    out = []; s = a[0]; p = a[0]
    for v in a[1:]:
        if v != p+1: out.append((s, p+1)); s = v
        p = v
    out.append((s, p+1)); return [r for r in out if r[1]-r[0] > 100]
R, C = runs(rows), runs(cols); assert len(R) == 2 and len(C) == 2, (R, C)
for i, n in enumerate(names):
    (y0, y1), (x0, x1) = R[i//2], C[i%2]
    t = im[y0+4:y1-4, x0+4:x1-4]; h, w = t.shape[:2]; s = min(h, w); t = t[:s, :s]
    r = np.roll(np.roll(t, s//2, 0), s//2, 1)
    d = np.minimum.reduce([np.arange(s)[:, None]+0*np.arange(s), s-1-np.arange(s)[:, None]+0*np.arange(s), np.arange(s)[None, :]+0*np.arange(s)[:, None], s-1-np.arange(s)[None, :]+0*np.arange(s)[:, None]])
    wgt = np.clip(d/(s*0.22), 0, 1)[..., None]
    o = t*wgt + r*(1-wgt)
    Image.fromarray(o.clip(0, 255).astype(np.uint8)).resize((512, 512), Image.LANCZOS).save(f'assets/sprites/ottoman/south/{n}.webp', quality=88)
    print(n, s)
