from PIL import Image; import numpy as np, json, os
from scipy import ndimage
cells=np.load('cells.npy',allow_pickle=True)
NAMES=['builder','swordsman','archer','spearman','cavalry','scout','lumberjack','miner','farmer','priest','catapult','ram']
FH=128; MAXW=200
OUT='/home/claude/ageofemojiesnations/assets/sprites'
def clean(f):
    f=f.copy(); h,w=f.shape[:2]
    rgb=f[...,:3].astype(int); sat=rgb.max(2)-rgb.min(2)
    reg=np.zeros((h,w),bool); reg[h-18:,118:142]=True
    dig=reg&(sat<30)&((rgb.min(2)>150)|(rgb.max(2)<75)); dig=ndimage.binary_dilation(dig,iterations=1)&reg
    # rakam kalıntısı: bölgede yarı saydam gri pikseller ve onlara bağlı küçük parçalar
    f[...,3]=np.where(dig,0,f[...,3])
    a=f[...,3]>30; lab,n=ndimage.label(a)
    if n>1:
        sz=ndimage.sum(a,lab,range(1,n+1)); big=np.argmax(sz)+1
        for k in range(1,n+1):
            if k!=big and sz[k-1]<60:
                ys,xs=np.where(lab==k)
                if ys.min()>h-26 and xs.min()>105: f[...,3]=np.where(lab==k,0,f[...,3])
    return f
def mainmask(f):
    a=f[...,3]>100
    lab,n=ndimage.label(a)
    if not n: return a
    sz=ndimage.sum(a,lab,range(1,n+1)); return lab==(np.argmax(sz)+1)
stats={}
for ci,n in enumerate(NAMES):
    frs=[clean(f) for f in cells[ci]]
    H_=max(f.shape[0] for f in frs); W_=max(f.shape[1] for f in frs)
    frs=[np.pad(f,((0,H_-f.shape[0]),(0,W_-f.shape[1]),(0,0))) for f in frs]
    # zemin noktası: ana gövdenin en alt satırı ve alt bandın ortalama x'i
    feet=[]
    for f in frs:
        m=mainmask(f); ys,xs=np.where(m); yb=ys.max()
        band=ys>yb-10; feet.append((xs[band].mean(),yb))
    feet=np.array(feet)
    vehicle=n in ('cavalry','catapult','ram')
    mx=np.median(feet[:,0]); my=np.median(feet[:,1])
    shifted=[]
    for f,(fx,fy) in zip(frs,feet):
        dx=0 if vehicle else int(round(mx-fx)); dy=int(round(my-fy))
        if abs(dx)>14: dx=0
        g=np.zeros_like(f); h,w=f.shape[:2]
        ys0,ys1=max(0,dy),min(h,h+dy); xs0,xs1=max(0,dx),min(w,w+dx)
        g[ys0:ys1,xs0:xs1]=f[ys0-dy:ys1-dy,xs0-dx:xs1-dx]
        shifted.append(g)
    st=np.stack(shifted); al=st[...,3].max(0)>20
    ys,xs=np.where(al); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    # ölçek: yükseklik FH-8'e sığsın, genişlik MAXW'ı aşmasın
    sc=min((FH-6)/(y1-y0),(MAXW-6)/(x1-x0))
    ax=mx if not vehicle else (x0+x1)/2
    # çerçeve: zemin noktası yatayda ortada olacak şekilde simetrik genişlik
    half=max(ax-x0,x1-ax)
    fw=int(np.ceil(2*half*sc))+6; fw+=fw%2
    frames=[]
    for g in shifted:
        im=Image.fromarray(g,'RGBA').crop((int(ax-half)-2,y0-2,int(ax+half)+2,y1+2))
        im=im.resize((fw,FH),Image.LANCZOS) if False else im.resize((int(round(im.size[0]*sc)),int(round(im.size[1]*sc))),Image.LANCZOS)
        fr=Image.new('RGBA',(fw,FH)); fr.alpha_composite(im,((fw-im.size[0])//2,FH-im.size[1]-2)); frames.append(fr)
    anchorX=fw//2; anchorY=FH-2-int(round((y1+2-my)*sc))
    # bekleme karesinin boyu (oyundaki durağan görselle aynı boya ölçeklemek için)
    a0=np.array(frames[0])[...,3]>100; yy=np.where(a0.any(1))[0]; refH=int(yy.max()-yy.min()+1)
    stats[n]=dict(frames=frames,fw=fw,anchorX=anchorX,anchorY=anchorY,refHeight=refH)
    # benzer kare tespiti
    arr=[np.array(f).astype(float) for f in frames]
    dup=[(i,i+1,round(float(np.abs(arr[i]-arr[(i+1)%8]).mean()),2)) for i in range(8)]
    stats[n]['diffs']=dup
    print(n,'fw',fw,'anchor',anchorX,anchorY,'refH',refH,'feet jitter x',round(float(feet[:,0].std()),1),'y',round(float(feet[:,1].std()),1),'diffs',[d[2] for d in dup])
import pickle; pickle.dump(stats,open('stats.pkl','wb'))
prev=Image.new('RGBA',(8*210,12*134),(80,140,70,255))
from PIL import ImageDraw
d=ImageDraw.Draw(prev)
for r,n in enumerate(NAMES):
    for c,f in enumerate(stats[n]['frames']):
        prev.alpha_composite(f,(c*210,r*134))
        ax,ay=stats[n]['anchorX'],stats[n]['anchorY']; d.line([(c*210+ax-6,r*134+ay),(c*210+ax+6,r*134+ay)],fill=(255,0,0,255))
prev.save('prev_norm.png')
