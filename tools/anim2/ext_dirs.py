from PIL import Image; import numpy as np, pickle
from scipy import ndimage
from common import *
A=np.array(Image.open('dirs.png').convert('RGB')).astype(int)
mn=A.min(2); sat=A.max(2)-mn
bgc=(mn>=200)&(sat<=30)
lab,n=ndimage.label(bgc); sz=ndimage.sum(bgc,lab,range(1,n+1))
fg=~np.isin(lab,np.where(sz>1500)[0]+1)
fg[:, :148]=False; fg[:64,:]=False
fg=ndimage.binary_opening(fg,iterations=1)
lab2,n2=ndimage.label(ndimage.binary_dilation(fg,iterations=1))
objs=ndimage.find_objects(lab2); s2=ndimage.sum(fg,lab2,range(1,n2+1))
boxes=[(o[1].start,o[0].start,o[1].stop,o[0].stop) for i,o in enumerate(objs) if s2[i]>120 and o[1].stop-o[1].start<80 and o[0].stop-o[0].start<80]
NAMES=['builder','swordsman','archer','spearman','cavalry','scout','lumberjack','miner','farmer','priest','catapult','ram']
DIRS=['SW','S','SE','W','E','NW','N','NE']
BX=[148,333,518,707,878,1050,1213,1378,1536]
ys=sorted(set(int((b[1]+b[3])/2) for b in boxes))
# satırları kümele
cent=sorted([(b[1]+b[3])/2 for b in boxes]); rows=[]
for c in cent:
    if rows and c-rows[-1][-1]<25: rows[-1].append(c)
    else: rows.append([c])
RC=[np.mean(r) for r in rows if len(r)>10]; print(len(RC),[int(x) for x in RC])
out={}
for r,n in enumerate(NAMES):
    out[n]={}
    for d in range(8):
        bs=sorted([b for b in boxes if abs((b[1]+b[3])/2-RC[r])<28 and BX[d]<=(b[0]+b[2])/2<BX[d+1]],key=lambda b:b[0])
        if len(bs)==5: out[n][DIRS[d]]=[rgba_from(A,fg,b,pad=2) for b in bs]; continue
        # birbirine değen kareler: blok içindeki içeriği 5 eşit parçaya böl
        y0,y1=int(RC[r]-30),int(RC[r]+30)
        sub=fg[y0:y1,BX[d]:BX[d+1]]; xs=np.where(sub.any(0))[0]; x0=BX[d]+xs.min(); x1=BX[d]+xs.max()+1; w=(x1-x0)/5; fr=[]
        for i in range(5):
            a,b_=int(round(x0+i*w)),int(round(x0+(i+1)*w)); m=np.zeros_like(fg); m[y0:y1,a:b_]=fg[y0:y1,a:b_]; yy,xx=np.where(m)
            if len(yy): fr.append(rgba_from(A,m,(xx.min(),yy.min(),xx.max()+1,yy.max()+1),pad=1))
        out[n][DIRS[d]]=fr
    print(n,[len(out[n][k]) for k in DIRS])
pickle.dump(out,open('dirs.pkl','wb'))
prev=Image.new('RGBA',(40*44,12*44),(80,140,70,255))
for r,n in enumerate(NAMES):
    c=0
    for d in DIRS:
        for f in out[n][d]:
            im=Image.fromarray(f,'RGBA'); im.thumbnail((42,42)); prev.alpha_composite(im,(c*44,r*44)); c+=1
prev.save('prev_dirs.png')
