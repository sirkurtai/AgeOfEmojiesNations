from PIL import Image; import numpy as np
from scipy import ndimage
FH=128
def rgba_from(A,fg,box,pad=3):
    x0,y0,x1,y1=box; x0=max(0,x0-pad); y0=max(0,y0-pad); x1=min(A.shape[1],x1+pad); y1=min(A.shape[0],y1+pad)
    m0=fg[y0:y1,x0:x1]
    lab,n=ndimage.label(m0)
    if n>1:
        sz=ndimage.sum(m0,lab,range(1,n+1)); keep=np.zeros(n+1,bool); keep[1:]=sz>=max(25,sz.max()*0.04)
        # ince yatay/dikey çizgiler (ızgara) at
        for k,o in enumerate(ndimage.find_objects(lab),1):
            h_=o[0].stop-o[0].start; w_=o[1].stop-o[1].start
            if keep[k] and (h_<=4 or w_<=4) and sz[k-1]<sz.max()*0.5: keep[k]=False
        m0=keep[lab]
    m=m0.astype(float)
    m=ndimage.gaussian_filter(m,0.6); m=np.clip((m-0.15)/0.7,0,1)
    return np.dstack([A[y0:y1,x0:x1,:3],(m*255)]).astype(np.uint8)
def mainmask(f):
    a=f[...,3]>100; lab,n=ndimage.label(a)
    if not n: return a
    sz=ndimage.sum(a,lab,range(1,n+1)); return lab==(np.argmax(sz)+1)
def strip(frames,align='feet',refframe=0,maxw=220,fade=None):
    # ortak tuvale koy: ayak noktasını hizala
    H=max(f.shape[0] for f in frames); W=max(f.shape[1] for f in frames)
    C=[]; feet=[]
    for f in frames:
        g=np.zeros((H+20,W+40,4),np.uint8); oy=H+10-f.shape[0]; ox=20+(W-f.shape[1])//2
        g[oy:oy+f.shape[0],ox:ox+f.shape[1]]=f; C.append(g)
        m=mainmask(g); ys,xs=np.where(m)
        if len(ys)==0: feet.append((g.shape[1]/2,g.shape[0]-10)); continue
        yb=ys.max(); band=ys>yb-6; feet.append((xs[band].mean(),yb))
    feet=np.array(feet); mx=np.median(feet[:,0]); my=np.median(feet[:,1])
    out=[]
    for g,(fx,fy) in zip(C,feet):
        dx=int(round(mx-fx)) if align=='feet' else 0; dy=int(round(my-fy))
        if abs(dx)>12: dx=0
        if abs(dy)>12: dy=0
        out.append(np.roll(np.roll(g,dy,0),dx,1))
    st=np.stack(out); al=st[...,3].max(0)>20; ys,xs=np.where(al)
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    sc=min((FH-6)/(y1-y0),(maxw-6)/(x1-x0))
    half=max(mx-x0,x1-mx); fw=int(np.ceil(2*half*sc))+6; fw+=fw%2
    res=[]
    for k,g in enumerate(out):
        im=Image.fromarray(g,'RGBA').crop((int(mx-half)-1,y0-1,int(mx+half)+1,y1+1))
        im=im.resize((max(1,int(round(im.size[0]*sc))),max(1,int(round(im.size[1]*sc)))),Image.LANCZOS)
        fr=Image.new('RGBA',(fw,FH)); fr.alpha_composite(im,((fw-im.size[0])//2,FH-im.size[1]-2))
        if fade and k>=fade[0]:
            a=np.array(fr); a[...,3]=(a[...,3]*max(0.0,1-(k-fade[0]+1)/(fade[1]+1))).astype(np.uint8); fr=Image.fromarray(a)
        res.append(fr)
    ax=fw//2; ay=FH-2-int(round((y1+1-my)*sc))
    a0=np.array(res[refframe])[...,3]>100; yy=np.where(a0.any(1))[0]; refH=int(yy.max()-yy.min()+1) if len(yy) else FH
    return res,fw,ax,ay,refH
