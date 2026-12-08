import sys, json, numpy as np
from PIL import Image
from collections import deque
from scipy import ndimage
def fg_mask(im):
    a=np.asarray(im.convert('RGB')).astype(int); H,W,_=a.shape
    d=np.sqrt(((255-a)**2).sum(2))
    bgc=d<26                      # beyaza yakın
    lab,n=ndimage.label(bgc)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(edge))
    fg=~bg
    fg=ndimage.binary_opening(fg,iterations=1)
    return fg,d
def bands(v,minlen,gap):
    on=v>0; out=[]; i=0; n=len(v)
    while i<n:
        if on[i]:
            j=i
            while j<n and (on[j] or (j+gap<n and on[j:j+gap].any())): j+=1
            if j-i>=minlen: out.append((i,j))
            i=j
        else: i+=1
    return out
def slice_sheet(path):
    im=Image.open(path).convert('RGB'); fg,d=fg_mask(im); H,W=fg.shape
    rows=bands(fg.sum(1)>3, H//14, 6)
    res=[]
    for (y0,y1) in rows:
        sub=fg[y0:y1]; cols=bands(sub.sum(0)>1, W//60, 8)
        frames=[]
        for (x0,x1) in cols:
            m=sub[:,x0:x1]; ys=np.where(m.any(1))[0]
            frames.append((x0,y0+ys[0],x1,y0+ys[-1]+1))
        res.append(frames)
    return im,fg,d,res
if __name__=='__main__':
    for p in sys.argv[1:]:
        im,fg,d,res=slice_sheet(p); print(p.split('/')[-1][:8],[len(r) for r in res])
