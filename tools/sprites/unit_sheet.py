# ChatGPT'nin 8x5 birim sayfalarını referans (Osmanlı) sayfaya hizalar:
#   python3 tools/sprites/unit_sheet.py <çıktı.webp> <ref.webp> <fw> <fh> <refRow0>:<resim> [<refRow0>:<resim> ...]
# Her resim 8 sütun x 5 satır. Satır başına tek ölçek (referansın boyuna göre), her kare referans karenin ayak noktası ve yatay merkezine oturur.
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
out, ref, fw, fh = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
R = np.array(Image.open(ref).convert('RGBA'))
jobs = [(a.split(':')+['5'])[:3] for a in sys.argv[5:]]   # satır0:resim[:satır sayısı, varsayılan 5]
rows = max(int(r)+int(n) for r, _, n in jobs)
O = Image.new('RGBA', (fw*8, fh*rows))
def bbox(a):
    ys, xs = np.nonzero(a); return (ys.min(), ys.max()+1, xs.min(), xs.max()+1) if len(ys) else None
for r0, f, nr in jobs:
    r0 = int(r0); nr = int(nr); im = np.array(Image.open(f).convert('RGB')); H, W = im.shape[:2]
    ink = im.min(2) < 238
    def bands(prof, n, L):   # içerik bantlarını bul; n tanesi çıkmazsa eşit böl
        on = prof > 0; segs = []; i = 0
        while i < L:
            if on[i]:
                j = i
                while j < L and on[j]: j += 1
                segs.append([i, j]); i = j
            else: i += 1
        while len(segs) > n:   # en yakın iki bandı birleştir
            k = min(range(len(segs)-1), key=lambda k: segs[k+1][0]-segs[k][1]); segs[k][1] = segs[k+1][1]; del segs[k+1]
        if len(segs) != n: return [(int(L*k/n), int(L*(k+1)/n)) for k in range(n)]
        cuts = [0] + [(segs[k][1]+segs[k+1][0])//2 for k in range(n-1)] + [L]
        return [(cuts[k], cuts[k+1]) for k in range(n)]
    RB = bands(nd.binary_opening(ink.sum(1) > 2, iterations=2), nr, H)
    for row in range(nr):
        cells = []
        y0b, y1b = RB[row]; CB = bands(ink[y0b:y1b].sum(0) > 1, 8, W)
        for c in range(8):
            t = im[y0b:y1b, CB[c][0]:CB[c][1]]
            wh = t.min(2) > 238; lab, _ = nd.label(wh); b = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1]); b.discard(0)
            m = ~np.isin(lab, list(b)); m = nd.binary_opening(m, iterations=1)
            lab2, k = nd.label(m)
            if k > 1: sz = nd.sum(m, lab2, range(1, k+1)); m = np.isin(lab2, [i+1 for i, z in enumerate(sz) if z > sz.max()*0.03])
            a = (nd.gaussian_filter(m.astype(float), 0.6)*255).astype(np.uint8)
            cells.append((np.dstack([t, a]), bbox(m)))
        rr = r0 + row
        refs = [bbox(R[rr*fh:(rr+1)*fh, c*fw:(c+1)*fw, 3] > 40) for c in range(8)]
        s = np.median([(rb[1]-rb[0])/(cb[1]-cb[0]) for (_, cb), rb in zip(cells, refs)])
        for c, ((t, cb), rb) in enumerate(zip(cells, refs)):
            y0, y1, x0, x1 = cb; p = Image.fromarray(t[y0:y1, x0:x1]); p = p.resize((max(1, round(p.width*s)), max(1, round(p.height*s))), Image.LANCZOS)
            cx = (rb[2]+rb[3])/2; foot = rb[1]
            O.alpha_composite(p, (int(c*fw + cx - p.width/2), int(rr*fh + foot - p.height)))
    print(f, 'tamam')
O.save(out, lossless=False, quality=90)
