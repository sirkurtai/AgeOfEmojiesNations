"""Tarla/fidanlık görsellerinde bitkileri (başak, fidan, ağaç) dikine K kat uzatır (1.96).
Toprak yerinde kalır; her bitki kendi tabanından yukarı uzar, en üst sıradakiler karenin üstüne taşar.
Çıktı: genişlik 512, yükseklik 512 + taşma (üstü saydam). Kullanım:
  python3 tools/sprites/tall_plots.py <kaynak.png> <çıktı.webp> [K=1.2]"""
import sys, numpy as np, cv2
from PIL import Image
from scipy import ndimage
def tall(src,dst,K=1.2):
    a=np.asarray(Image.open(src).convert('RGB')).astype(np.float32); H,W,_=a.shape
    r,g,b=a[...,0],a[...,1],a[...,2]
    plant=(g>0.66*r)|((r>200)&(g>150))            # yeşil/sarı bitkiler, açık renkli başak ve çuvallar; kırmızımsı toprak ve çakıl değil
    plant=ndimage.binary_opening(plant,iterations=1); plant=ndimage.binary_dilation(plant,iterations=2)
    # üst üste değen bitkileri (sütun halinde birleşenleri) sıra aralarından kes: yatay izdüşümün dip noktaları
    pr=ndimage.uniform_filter1d(plant.sum(1).astype(float),41); cut=plant.copy()
    for y in range(H//16,H-H//16):
        seg=pr[max(0,y-H//14):y+H//14]
        if pr[y]==seg.min() and pr[y]<0.8*pr.max(): cut[max(0,y-1):y+2]=False
    lab,n=ndimage.label(cut)
    soil=cv2.inpaint(a.astype(np.uint8),(plant*255).astype(np.uint8),9,cv2.INPAINT_TELEA)
    objs=[o for o in ndimage.find_objects(lab)]
    top=0
    for sl in objs:
        h=sl[0].stop-sl[0].start; top=max(top,int(round(h*(K-1)))-sl[0].start)
    top=max(0,top); C=np.zeros((H+top,W,4),np.uint8); C[top:,:,:3]=soil; C[top:,:,3]=255
    out=Image.fromarray(C,'RGBA')
    full=np.dstack([a.astype(np.uint8),(plant*255).astype(np.uint8)])
    for i,sl in sorted(enumerate(objs),key=lambda t:t[1][0].stop):
        y0,y1,x0,x1=sl[0].start,sl[0].stop,sl[1].start,sl[1].stop
        piece=full[y0:y1,x0:x1].copy(); piece[...,3]=np.where(lab[y0:y1,x0:x1]==i+1,piece[...,3],0)
        if (y1-y0)*(x1-x0)<60: continue
        nh=int(round((y1-y0)*K)); P=Image.fromarray(piece,'RGBA').resize((x1-x0,nh),Image.LANCZOS)
        out.alpha_composite(P,(x0,top+y1-nh))
    out=out.resize((512,round((H+top)*512/W)),Image.LANCZOS); out.save(dst,quality=90,method=6); return out.size
if __name__=='__main__':
    print(tall(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 1.2))
