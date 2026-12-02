# Sur parçaları (kullanıcının verdiği sprite sheet'lerden): 1. seviye (tüm milletler) ve Osmanlı 2. seviye.
# Tuval 166x320 (karo x 28..156, y 182..310, 128 px/karo); yatay kapılar 384x320 (karo x 128..256).
from PIL import Image, ImageDraw
import numpy as np, os
D=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(D,'..','..','walls')
CW,CH,TY=166,320,182; CX=92; BOT=TY+126
def deshear(im):
    a=np.array(im); al=a[...,3]>40; H,Wd=al.shape; xs=[];ys=[]
    for x in range(int(Wd*.15),int(Wd*.85)):
        c=np.where(al[:,x])[0]
        if len(c): xs.append(x); ys.append(c.max())
    k,_=np.polyfit(xs,ys,1); sh=[int(round(-k*x)) for x in range(Wd)]; mn=min(sh); sh=[s-mn for s in sh]
    out=np.zeros((H+max(sh),Wd,4),np.uint8)
    for x in range(Wd): out[sh[x]:sh[x]+H,x]=a[:,x]
    ys_,xs_=np.where(out[...,3]>20); return out[ys_.min():ys_.max()+1, xs_.min():xs_.max()+1]
def period(prof,lo,hi):
    p=prof-prof.mean(); best=None
    for L in range(lo,hi):
        c=(p[:-L]*p[L:]).mean()
        if best is None or c>best[0]: best=(c,L)
    return best[1]
def trim(im):
    bb=im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox(); return im.crop(bb)
ARCH={'l1':(172,367,160),'ot':(262,448,140)}
def build(tag,out,motif,tower_w,gold,gscale=1.0):
    os.makedirs(out,exist_ok=True)
    F=deshear(Image.open(os.path.join(D,tag+'_wall.png')).convert('RGBA')); H,Wd=F.shape[:2]
    al=F[...,3]>40; top=np.array([np.where(al[:,x])[0].min() if al[:,x].any() else H for x in range(Wd)],float)
    mp=period(top[int(Wd*.1):int(Wd*.9)],40,120)                     # mazgal aralığı
    band=int(np.percentile(top,90))+4                                 # mazgal bandının altı
    n=max(1,round(motif/mp)); TW=n*mp                                 # karo genişliği = tam sayıda mazgal
    cx=Wd//2; x0=cx-TW//2
    unit=Image.fromarray(F[:,x0:x0+TW]); 
    # gövde: motifi (kalkan/kemer) ortalayan kesit, karo genişliğine yeniden örneklenir
    body=Image.fromarray(F[band:,cx-motif//2:cx-motif//2+motif]).resize((TW,H-band),Image.LANCZOS)
    unit.paste(body,(0,band))
    sc=128/TW; BW,BH=128,round(H*sc); U=unit.resize((BW,BH),Image.LANCZOS)
    T=trim(Image.open(os.path.join(D,tag+'_tower.png')).convert('RGBA')); T=T.resize((tower_w,round(T.height*tower_w/T.width)),Image.LANCZOS)
    # dikey sur: yürüyüş yolu (üstten), iki yanda mazgal; yatay surun üst hizasında
    mer=Image.fromarray(F[:band, :]); mb=np.array(mer)[...,3]>40
    cols=np.where(mb[: max(1,band//3)].any(0))[0]
    runs=np.split(cols,np.where(np.diff(cols)>1)[0]+1); r=runs[min(2,len(runs)-1)]
    M=trim(mer.crop((r[0],0,r[-1]+1,band))); M=M.resize((max(8,round(M.width*sc)),max(8,round(M.height*sc))),Image.LANCZOS)
    stone=tuple(int(v) for v in np.median(F[band+5:band+25,Wd//3:Wd//3*2][F[band+5:band+25,Wd//3:Wd//3*2][...,3]>200][:,:3],0))
    VWd=64; X0=CX-VWd//2; vt=BOT-BH-128; vb=BOT-BH+6
    V=Image.new('RGBA',(CW,CH)); d=ImageDraw.Draw(V)
    d.rectangle([X0,vt,X0+VWd-1,vb],fill=stone+(255,))
    dark=tuple(max(0,c-40) for c in stone)+(255,)
    for y in range(vt,vb,32): d.line([X0+M.width,y,X0+VWd-M.width,y],fill=dark,width=2)
    d.line([X0,vt,X0,vb],fill=dark,width=2); d.line([X0+VWd-1,vt,X0+VWd-1,vb],fill=dark,width=2)
    if gold:
        for x in (X0+M.width+1,X0+VWd-M.width-2): d.line([x,vt,x,vb],fill=(214,162,52,255),width=2)
    for y in range(vt-M.height//2,vb-M.height//2,max(M.height+6,30)):
        V.alpha_composite(M,(X0,y)); V.alpha_composite(M,(X0+VWd-M.width,y))
    for m in range(16):
        c=Image.new('RGBA',(CW,CH)); E,Wm,S,N=m&1,m>>1&1,m>>2&1,m>>3&1
        if N: c.alpha_composite(V)
        if Wm: c.alpha_composite(U.crop((0,0,BW//2+2,BH)),(28-2,BOT-BH))
        if E: c.alpha_composite(U.crop((BW//2-2,0,BW,BH)),(CX-2,BOT-BH))
        if m==0b1100: c.alpha_composite(V)
        elif m!=0b0011: c.alpha_composite(T,(CX-T.width//2,BOT-T.height+2))
        c.save(os.path.join(out,'wall_'+format(m,'04b')+'.png'),optimize=True)
    t=Image.new('RGBA',(CW,CH)); t.alpha_composite(T,(CX-T.width//2,BOT-T.height+2)); t.save(os.path.join(out,'tower.png'),optimize=True)
    # kapı: aynı sur parçasının ortasına kapı görselinin kemer+kapı kısmı yerleştirilir (surun devamı gibi)
    ax0,ax1,ay0=ARCH[tag]; bodyH=BH-round(band*sc)
    for st in ('open','closed'):
        G=deshear(Image.open(os.path.join(D,f'{tag}_gate_{st}.png')).convert('RGBA'))
        A=Image.fromarray(G[ay0:,ax0:ax1]); A=trim(A) if st=='closed' else A
        k=bodyH*0.9/A.height; A=A.resize((round(A.width*k),round(A.height*k)),Image.LANCZOS)
        al=np.array(A); fe=6
        for x in range(fe): al[:,x,3]=(al[:,x,3]*(x+1)/(fe+1)).astype(np.uint8); al[:,-1-x,3]=(al[:,-1-x,3]*(x+1)/(fe+1)).astype(np.uint8)
        A=Image.fromarray(al)
        c=Image.new('RGBA',(CW,CH)); c.alpha_composite(U,(28,BOT-BH))
        if st=='open':        # açık kapıda kemerin içi boş: alttaki sur gövdesini de oradan sil
            m=np.array(c); hole=np.array(A)[...,3]<10; yy=BOT-A.height; xx=CX-A.width//2
            sub=m[yy:yy+A.height, xx:xx+A.width]; core=np.zeros_like(hole); core[:, fe:-fe]=True
            sub[hole&core]=0; c=Image.fromarray(m)
        c.alpha_composite(A,(CX-A.width//2,BOT-A.height)); c.save(os.path.join(out,f'gate_horizontal_{st}.png'),optimize=True)
    print(tag,'mazgal',mp,'karo',TW,'duvar yük',BH,'kule',T.size)
build('l1',W,190,112,False)
build('ot',os.path.join(W,'ottoman2'),244,108,True,1.15)
# eski dikey kapılar (yalnız 1. seviye) yeni tuvale taşınır
for st in ('open','closed'):
    p=os.path.join(W,f'gate_vertical_{st}.png'); im=Image.open(p).convert('RGBA')
    if im.height==240: c=Image.new('RGBA',(CW,CH)); c.alpha_composite(im,(0,80)); c.save(p,optimize=True)
