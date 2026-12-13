import numpy as np,cv2,os,sys
from PIL import Image
from scipy import ndimage as nd
W='/home/claude/ageofemojiesnations/walls/'
# emblem
e=np.array(Image.open('/mnt/user-data/uploads/cdaeaa26-image.png').convert('RGB')).astype(np.uint8)
wh=(e.min(2)>235)
lab,_=nd.label(wh); bord=set(lab[0])|set(lab[-1])|set(lab[:,0])|set(lab[:,-1]); bord.discard(0)
bgm=np.isin(lab,list(bord))
em=~bgm; em=nd.binary_opening(em,iterations=2)
ys,xs=np.nonzero(em); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
E=np.dstack([e,(em*255).astype(np.uint8)])[y0:y1,x0:x1]
E[...,3]=cv2.GaussianBlur(E[...,3],(3,3),0)
Image.fromarray(E).save('/tmp/wv/emblem.png'); print('emblem',E.shape)
def cov(m):
  ys,xs=np.nonzero(m); c=np.array([xs.mean(),ys.mean()]); C=np.cov(np.vstack([xs,ys])); return c,C
eA=E[...,3]>128; ec,eC=cov(eA); eL=np.linalg.cholesky(eC)
def shield_mask(a):
  r,g,b,al=[a[...,i].astype(int) for i in range(4)]
  blue=(b>r+50)&(b>g+20)&(al>0)
  gold=(r>140)&(g>90)&(b<95)&(r-b>90)&(al>0)
  near=nd.binary_dilation(blue,iterations=7)
  m=blue|(gold&near)
  m=nd.binary_closing(m,iterations=2); m=nd.binary_fill_holes(m)
  return m
full=None
def process(n):
  a=np.array(Image.open(W+n).convert('RGBA'))
  m=shield_mask(a)
  lab,k=nd.label(m); out=a.copy(); info=[]
  for i in range(1,k+1):
    c=lab==i
    if c.sum()<60: continue
    ys,xs=np.nonzero(c)
    alc=np.nonzero(a[...,3][ys.min():ys.max()+1].max(0)>0)[0]
    cut = ('_nt' in n) and (xs.min()<=alc.min()+1 or xs.max()>=alc.max()-1)
    if cut and full is not None:
      fc,fC,top=full
      cx = xs.min() if xs.min()<=alc.min()+1 else xs.max()
      # full shield centered at cut edge, same size as full ref
      L=np.linalg.cholesky(fC); cc=np.array([cx, fc[1]+(ys.mean()-fc[1]) ]) ; cc[1]=ys.min()+top
    else:
      cc,C=cov(c); L=np.linalg.cholesky(C)
    A=L@np.linalg.inv(eL)*1.06
    t=cc-A@ec
    M=np.hstack([A,t[:,None]]).astype(np.float32)
    s=4  # supersample
    Ms=M.copy(); Ms[:,:2]*=s; Ms[:,2]*=s
    big=cv2.warpAffine(E,Ms,(a.shape[1]*s,a.shape[0]*s),flags=cv2.INTER_AREA if False else cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    wp=cv2.resize(big,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA).astype(float)
    al=wp[...,3:]/255.0
    # clip to the wall piece's own alpha so cut shields stay cut
    al=al*(a[...,3:]>0)
    out[...,:3]=(out[...,:3]*(1-al)+wp[...,:3]*al).astype(np.uint8)
    left=(c & (al[...,0]<0.5)).sum()
    info.append((cut,int(c.sum()),int(left)))
  return out,info
# reference full shield
a=np.array(Image.open(W+'wall_0000.png').convert('RGBA')); m=shield_mask(a); c,C=cov(m); ys,xs=np.nonzero(m)
full=(c,C,c[1]-ys.min())
for n in sorted(os.listdir(W)):
  if not n.endswith('.png'): continue
  o,info=process(n); Image.fromarray(o).save('/tmp/wv/out/'+n); print(n,info)
