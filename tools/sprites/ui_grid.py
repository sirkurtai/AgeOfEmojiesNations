# Çerçevesiz simge ızgarası: python3 tools/sprites/ui_grid.py <resim> <sütun> <satır> ad1 ad2 ...
# İçerik alanı eşit hücrelere bölünür (çok parçalı simgeler de tek simge kalır); her hücrede içerik kutusu kesilir.
import sys, numpy as np
from PIL import Image
f, C, R, keys = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
im = np.array(Image.open(f).convert('RGB')); nw = im.min(2) < 236
ys, xs = np.nonzero(nw); Y0, Y1, X0, X1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
assert len(keys) == C*R, 'ad sayısı hücre sayısına eşit olmalı'
for i, k in enumerate(keys):
    r, c = divmod(i, C)
    y0 = Y0+(Y1-Y0)*r//R; y1 = Y0+(Y1-Y0)*(r+1)//R; x0 = X0+(X1-X0)*c//C; x1 = X0+(X1-X0)*(c+1)//C
    cy, cx = np.nonzero(nw[y0:y1, x0:x1]); a, b, d, e = cy.min(), cy.max()+1, cx.min(), cx.max()+1
    t = Image.fromarray(im[y0+max(0,a-6):y0+b+6, x0+max(0,d-6):x0+e+6]); t.thumbnail((400, 400)); t.save(f'assets/ui_src/{k}.webp', quality=92)
    print(k, e-d, b-a)
