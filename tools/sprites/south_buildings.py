"""Düz görünüm bina görsellerini oyuna koyar (1.96): beyaz arka planı ve binanın içinde kalan beyaz boşlukları
(direkler, vinç, kule arası) siler, nesneye göre kırpar, genişliği 512 (3 karelik) / 384 (2 karelik) yapar.
Kullanım: python3 tools/sprites/south_buildings.py <millet> ad=dosya [ad=dosya ...]
  ad: tc house_0 house_1 house_2 mill lumber quarry barracks archery stable workshop tower temple kazan
Çıktı: assets/sprites/<millet>/south/<ad>.webp"""
import sys, pathlib, numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from slice import fg_mask
R=pathlib.Path(__file__).resolve().parents[2]
WIDE={'tc','barracks','archery','stable','workshop'}
def cut(path,name,out):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(int); fg,_=fg_mask(im)
    wh=(a.min(2)>232)&((a.max(2)-a.min(2))<16)&fg            # içeride kalmış beyaz boşluk
    lab,k=ndimage.label(wh); sz=ndimage.sum(wh,lab,range(1,k+1))
    hole=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>300]); hole=ndimage.binary_dilation(hole,iterations=2)&((a.min(2)>200))|hole
    fg=fg&~hole
    ys,xs=np.where(fg); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    c=Image.fromarray(np.dstack([a.astype(np.uint8),np.where(fg,255,0).astype(np.uint8)]),'RGBA').crop((x0,y0,x1,y1))
    W=512 if name in WIDE else 384; c=c.resize((W,round(c.height*W/c.width)),Image.LANCZOS)
    c.save(out/f'{name}.webp',quality=88,method=6); return c.size,int(hole.sum())
if __name__=='__main__':
    nat=sys.argv[1]; out=R/f'assets/sprites/{nat}/south'; out.mkdir(parents=True,exist_ok=True)
    for kv in sys.argv[2:]:
        n,p=kv.split('=',1); print(n.ljust(9),*cut(p,n,out))
