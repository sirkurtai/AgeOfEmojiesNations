from PIL import Image; import numpy as np, json, os
from scipy import ndimage
A=np.array(Image.open('ref.png')).astype(float)
al=A[...,3]
RB=[5,92,180,262,342,430,506,584,660,734,808,892,992]
CB=[210,375,540,705,870,1035,1200,1365,1532]
NAMES=['builder','swordsman','archer','spearman','cavalry','scout','lumberjack','miner','farmer','priest','catapult','ram']
cells={}
for r,n in enumerate(NAMES):
    fr=[]
    for c in range(8):
        y0,y1,x0,x1=RB[r]+2,RB[r+1]-2,CB[c]+2,CB[c+1]-2
        a=al[y0:y1,x0:x1]; rgb=A[y0:y1,x0:x1,:3]
        alpha=np.clip((a-150)/(235-150),0,1)
        core=a>225
        lab,nn=ndimage.label(ndimage.binary_dilation(alpha>0.35,iterations=1))
        if nn:
            sz=ndimage.sum(core,lab,range(1,nn+1)); big=np.argmax(sz)+1
            keep=np.zeros(nn+1,bool); h,w=a.shape
            for k in range(1,nn+1):
                ys,xs=np.where(lab==k)
                if k==big: keep[k]=True; continue
                # numaralar: hücrenin sağ alt köşesi, küçük
                if ys.min()>h-30 and xs.min()>w-45 and len(ys)<400: continue
                if sz[k-1]<12: continue
                keep[k]=True
            alpha=alpha*keep[lab]
        fr.append(np.dstack([rgb,alpha*255]).astype(np.uint8))
    cells[n]=fr
np.save('cells.npy',np.array([cells[n] for n in NAMES],dtype=object),allow_pickle=True)
# önizleme
H=max(f.shape[0] for n in NAMES for f in cells[n]); W=165
prev=Image.new('RGBA',(8*W,12*H),(80,140,70,255))
for r,n in enumerate(NAMES):
    for c,f in enumerate(cells[n]):
        prev.alpha_composite(Image.fromarray(f,'RGBA'),(c*W,r*H))
prev.save('prev_cut.png')
