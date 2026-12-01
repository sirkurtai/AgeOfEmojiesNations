from PIL import Image; import numpy as np, pickle
from scipy import ndimage
from common import *
A=np.array(Image.open('states.png').convert('RGB')).astype(int)
fg=np.load('fg_states.npy')
NAMES=['builder','swordsman','archer','spearman','cavalry','scout','lumberjack','miner','farmer','priest','catapult','ram']
lab2,n2=ndimage.label(ndimage.binary_dilation(fg,iterations=2))
objs=ndimage.find_objects(lab2); sz2=ndimage.sum(fg,lab2,range(1,n2+1))
boxes=[(o[1].start,o[0].start,o[1].stop,o[0].stop) for i,o in enumerate(objs) if sz2[i]>150 and o[1].stop-o[1].start<200 and o[0].stop-o[0].start<200]
RY=[45,115,185,252,318,385,452,512,575,636,700,762,825]
out={}
for r,n in enumerate(NAMES):
    bs=[b for b in boxes if RY[r]<=(b[1]+b[3])/2<RY[r+1]]
    grp={'idle':[b for b in bs if (b[0]+b[2])/2<600],'walk':[b for b in bs if 600<=(b[0]+b[2])/2<1050],'death':[b for b in bs if (b[0]+b[2])/2>=1050]}
    out[n]={}
    XR={'idle':(165,600),'walk':(602,1049),'death':(1051,1532)}
    def dense(b):
        sub=fg[b[1]:b[3],b[0]:b[2]]; rgb=A[b[1]:b[3],b[0]:b[2]]; sat=(rgb.max(2)-rgb.min(2))[sub]
        return sub.mean()>0.22 and (sat>40).mean()>0.25
    for k in grp: grp[k]=[b for b in grp[k] if dense(b)]
    for k,v in grp.items():
        v.sort(key=lambda b:b[0])
        if len(v)>8:
            v=sorted(v,key=lambda b:-(b[2]-b[0])*(b[3]-b[1]))[:8]; v.sort(key=lambda b:b[0])
        if len(v)<8:   # birbirine değen geniş görseller: aralığı 8 eşit parçaya böl
            x0,x1=XR[k]; w=(x1-x0)/8; v=[]
            for i in range(8):
                a,b_=int(x0+i*w),int(x0+(i+1)*w); sub=fg[RY[r]:RY[r+1],a:b_]; ys,xs=np.where(sub)
                if len(ys): v.append((a+xs.min(),RY[r]+ys.min(),a+xs.max()+1,RY[r]+ys.max()+1))
            fgc=fg.copy()
            out[n][k]=[]
            for i,bx in enumerate(v):
                a,b_=int(x0+i*w),int(x0+(i+1)*w); m=np.zeros_like(fg); m[:,a:b_]=fg[:,a:b_]
                out[n][k].append(rgba_from(A,m,bx))
            continue
        out[n][k]=[rgba_from(A,fg,b) for b in v]
    print(n,{k:len(v) for k,v in out[n].items()})
for nm,(y0,y1) in (('gallop',(845,925)),('rolling',(930,1015))):
    x0,x1=165,1058; w=(x1-x0)/9; fr=[]
    for i in range(8):
        a,b_=int(x0+i*w),int(x0+(i+1)*w); m=np.zeros_like(fg); m[y0:y1,a:b_]=fg[y0:y1,a:b_]; ys,xs=np.where(m)
        if len(ys): fr.append(rgba_from(A,m,(xs.min(),ys.min(),xs.max()+1,ys.max()+1)))
    out[nm]=fr; print(nm,len(fr))
pickle.dump(out,open('states.pkl','wb'))
