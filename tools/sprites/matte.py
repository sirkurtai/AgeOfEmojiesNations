# Beyaz arka planlı ChatGPT karesinden temiz RGBA: python modülü (unit_sheet.py, cavalry_sheet.py, catapult_sheet.py kullanır)
# 2.77 sürümü:
# 1) Kenara bağlı beyaz alan silinir; karenin alt %30'unda kenara bağlı açık gri yer gölgesi de silinir.
# 2) İçte kalan arka plan boşlukları (bacak arası, ip/tekerlek arası) silinir: düz (sd<5), açık (ort>=238) ve çevresinde koyu
#    çizgi olan bölgeler. Miğfer/sarık parlaması çevresi açık gri olduğu ya da dalgalı olduğu için kalır.
# 3) Kenar halesi: dış şeritteki karışık pikseller beyazdan ayrıştırılır (iç renk tahmini ile alfa çözülür).
import numpy as np
from scipy import ndimage as nd
def matte(t):
    t = t.astype(np.float32); H, W = t.shape[:2]
    mn = t.min(2); mx = t.max(2); sp = mx - mn
    wh = (mn > 246) & (sp < 8)                          # 2.77: sıkı arka plan (sarık/beyaz kumaş kenarı yenmesin)
    lab, n = nd.label(wh)
    edge = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1]); edge.discard(0)
    bg = np.isin(lab, list(edge))
    # alt kısımdaki açık gri yer gölgesi (kenara bağlı)
    low = np.zeros_like(bg); low[int(H * 0.7):] = True
    sh = ((mn > 218) & (sp < 10) | (mn > 145) & (sp < 9)) & low
    lab_s, ns = nd.label(sh | bg)
    if ns:
        ids = np.unique(lab_s[bg]); ids = ids[ids > 0]
        bg |= np.isin(lab_s, ids) & sh
    # içteki boşluklar
    fy = np.nonzero((~bg).any(1))[0]; ftop, fbot = (fy.min(), fy.max()) if len(fy) else (0, H)
    cand = (mn > 232) & (sp < 12) & ~bg
    lab2, n2 = nd.label(cand)
    if n2:
        hole = np.zeros_like(bg)
        for i, sl in enumerate(nd.find_objects(lab2), 1):
            y0, y1 = max(0, sl[0].start - 4), min(H, sl[0].stop + 4); x0, x1 = max(0, sl[1].start - 4), min(W, sl[1].stop + 4)
            c = lab2[y0:y1, x0:x1] == i; a = int(c.sum())
            if a < 6: continue
            v = mn[y0:y1, x0:x1][c]; mean, sd = v.mean(), v.std()
            ring = nd.binary_dilation(c, iterations=3) & ~c & ~bg[y0:y1, x0:x1]
            if not ring.any(): continue
            p10 = np.percentile(mn[y0:y1, x0:x1][ring], 10)
            p50 = np.median(mn[y0:y1, x0:x1][ring]); sat = (sp[y0:y1, x0:x1][ring] > 110).mean()
            cy = (sl[0].start + sl[0].stop) / 2; lowp = (cy - ftop) / max(1, fbot - ftop) > 0.55
            if (lowp and sat < 0.15 and a >= 25 and mean >= 238 and sd < 5.0 and p10 < 150 and p50 < 215) or (mean >= 249 and sd < 2.5 and p10 < 120 and a >= 25 and sat < 0.15):
                hole[y0:y1, x0:x1] |= c
        if hole.any():
            hole = nd.binary_dilation(hole, iterations=1) & (mn > 226) & (sp < 14)
            bg |= hole
    m = ~bg
    m = nd.binary_opening(m, iterations=1)
    lab3, k = nd.label(m)
    if k > 1:
        sz = nd.sum(m, lab3, range(1, k + 1)); m = np.isin(lab3, [i + 1 for i, z in enumerate(sz) if z > sz.max() * 0.03])
    # kenar: iç renk tahmini ile beyazdan ayrıştırma
    inner = nd.binary_erosion(m, iterations=3)
    if inner.any():
        _, (iy, ix) = nd.distance_transform_edt(~inner, return_indices=True)
        cin = t[iy, ix]
    else:
        cin = t
    band = m & ~inner
    d = np.maximum(255.0 - cin, 1.0)
    alpha_u = np.clip(((255.0 - t) / d).max(2), 0, 1)
    bright_in = cin.min(2) > 200                        # beyaz/açık iç renk: ayrıştırma güvenilmez, eski yöntem
    w_old = np.clip((255 - mn) / 70.0, 0.25, 1.0)
    al = np.where(bright_in, w_old, alpha_u)
    a = nd.gaussian_filter(m.astype(np.float32), 0.6)
    a = np.where(band, np.minimum(a, al), a)
    rgb = t.copy()
    dec = np.where(bright_in[..., None], 255 - (255 - t) / np.maximum(w_old, 0.25)[..., None], cin)
    rgb = np.where(band[..., None], np.clip(dec, 0, 255), rgb)
    outer = m & ~nd.binary_erosion(m, iterations=1)
    near = outer & (mn > 236) & (sp < 12)                # dış halkadaki beyaza yakın pikseller: hale
    a = np.where(near, a * np.clip((250 - mn) / 14.0, 0, 1), a)
    a = np.where(a < 0.12, 0, a)
    return np.dstack([rgb, a * 255]).astype(np.uint8), m
