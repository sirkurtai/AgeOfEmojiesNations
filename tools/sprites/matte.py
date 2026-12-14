# Beyaz arka planlı ChatGPT karesinden temiz RGBA: python modülü (unit_sheet.py, cavalry_sheet.py kullanır)
# 1) Kenara bağlı beyaz alan silinir.
# 2) İçerde kalan beyaz boşluklar (at bacakları, dizgin ile boyun arası) silinir: düz, çok parlak, gölgesiz bölgeler.
#    Beyaz at / beyaz kumaş gölgeli olduğu için kalır (ortalama < 248 ya da dalgalı).
# 3) Kenar beyaz halesi temizlenir: dış kenardaki 2 piksellik şeritte renk beyazdan ayrılır (color-to-alpha).
import numpy as np
from scipy import ndimage as nd
def matte(t):
    t = t.astype(np.float32)
    mn = t.min(2); mx = t.max(2)
    wh = mn > 238
    lab, n = nd.label(wh)
    edge = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1]); edge.discard(0)
    bg = np.isin(lab, list(edge))
    # içteki boşluklar
    flat = (mn > 244) & (mx - mn < 8)
    lab2, n2 = nd.label(flat & ~bg)
    if n2:
        ids = np.arange(1, n2 + 1)
        area = nd.sum(np.ones_like(mn), lab2, ids)
        mean = nd.mean(mn, lab2, ids)
        sd = nd.standard_deviation(mn, lab2, ids)
        hole = ids[(area >= 25) & (mean >= 248) & (sd < 2.5)]
        if len(hole):
            h = np.isin(lab2, hole)
            h = nd.binary_dilation(h, iterations=1) & (mn > 232)   # boşluğun yumuşak kenarı
            bg |= h
    m = ~bg
    m = nd.binary_opening(m, iterations=1)
    lab3, k = nd.label(m)
    if k > 1:
        sz = nd.sum(m, lab3, range(1, k + 1)); m = np.isin(lab3, [i + 1 for i, z in enumerate(sz) if z > sz.max() * 0.03])
    a = nd.gaussian_filter(m.astype(np.float32), 0.6)
    # kenar şeridinde beyaz renk temizliği
    band = m & ~nd.binary_erosion(m, iterations=2)
    w = np.clip((255 - mn) / 70.0, 0.25, 1.0)          # beyaza yakın kenar pikseli: daha saydam
    a = np.where(band, a * w, a)
    rgb = t.copy()
    aa = np.clip(a, 0.05, 1)[..., None]
    dec = 255 - (255 - t) / np.maximum(w, 0.25)[..., None]   # beyazdan arındırılmış renk
    rgb = np.where(band[..., None], np.clip(dec, 0, 255), rgb)
    return np.dstack([rgb, a * 255]).astype(np.uint8), m
