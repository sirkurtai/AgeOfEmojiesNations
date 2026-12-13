# ChatGPT'nin tek resimde verdiği simge ızgarasını keser: python3 tools/sprites/ui_sheet.py <resim> ad1 ad2 ...
# Simgeler soldan sağa, yukarıdan aşağı sırayla adlandırılır ve assets/ui_src/<ad>.webp olarak kaydedilir.
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
f, keys = sys.argv[1], sys.argv[2:]
im = np.array(Image.open(f).convert('RGB'))
m = im.min(2) < 235; m = nd.binary_closing(m, iterations=2); m = nd.binary_fill_holes(m)
lab, k = nd.label(m); sl = nd.find_objects(lab); sz = nd.sum(m, lab, range(1, k+1))
big = max(sz); bx = [s for s, z in zip(sl, sz) if z > big*0.35]
rows = []
for s in sorted(bx, key=lambda s: s[0].start):
    if rows and abs(rows[-1][0][0].start - s[0].start) < (s[0].stop-s[0].start)/2: rows[-1].append(s)
    else: rows.append([s])
bx = [s for r in rows for s in sorted(r, key=lambda s: s[1].start)]
if len(bx) != len(keys): sys.exit(f'HATA: {len(bx)} simge bulundu, {len(keys)} ad verildi')
for key, s in zip(keys, bx):
    y0, y1, x0, x1 = s[0].start, s[0].stop, s[1].start, s[1].stop
    c = Image.fromarray(im[max(0, y0-4):y1+4, max(0, x0-4):x1+4]); c.thumbnail((400, 400)); c.save(f'assets/ui_src/{key}.webp', quality=92)
    print(key, x1-x0, y1-y0)
