# Sur parçaları v3: kullanıcının ChatGPT ile ürettiği tam set (A: tüm milletler, B: Osmanlı 2. seviye).
# Kare tuval 166x320: karo x 28..156, y 182..310 (128 px/karo). Çapraz parça tuvali 136x400: karo x 4..132, karo altı y=300.
# Dikey sur yürüyüş yolu, duvar yüksekliği (EL) kadar yukarıda çizilir; böylece kulelerin önüne/arkasına doğru bağlanır.
from PIL import Image
import numpy as np, os
D=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(D,'src'); W=os.path.join(D,'..','..','walls')
CW,CH,TY=166,320,182; X0=28; CX=92; BOT=TY+126
def L(n): return Image.open(os.path.join(S,n+'.png')).convert('RGBA')
def arr(im): return np.array(im)
def trim(im):
    bb=im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox(); return im.crop(bb)
def period(p,lo,hi):
    p=np.asarray(p,float); p=p-np.convolve(p,np.ones(31)/31,'same'); best=None
    for k in range(lo,hi):
        c=(p[:-k]*p[k:]).mean()
        if best is None or c>best[0]: best=(c,k)
    return best[1]
def topprof(a):
    al=a[...,3]>60; H=al.shape[0]; return np.array([np.where(al[:,x])[0].min() if al[:,x].any() else H for x in range(al.shape[1])])
def botprof(a):
    al=a[...,3]>60; return np.array([np.where(al[:,x])[0].max() if al[:,x].any() else -1 for x in range(al.shape[1])])
def shear(a,k):            # sütunları y += k*x kaydır
    H,Wd=a.shape[:2]; sh=np.round(k*np.arange(Wd)).astype(int); sh-=sh.min()
    out=np.zeros((H+sh.max(),Wd,4),np.uint8)
    for x in range(Wd): out[sh[x]:sh[x]+H,x]=a[:,x]
    return out
def slope(a):
    b=botprof(a); Wd=len(b); xs=np.arange(int(Wd*.2),int(Wd*.8)); ys=b[xs]; ok=ys>=0
    return np.polyfit(xs[ok],ys[ok],1)[0]
def hcrop(im,center=None):     # yatay parçadan 3 mazgal aralığı genişliğinde, ortalanmış kesit
    a=arr(im); t=topprof(a); Wd=a.shape[1]; p=period(t[int(Wd*.08):int(Wd*.92)],60,240)
    w=3*p; c=Wd//2 if center is None else center; return im.crop((c-w//2,0,c-w//2+w,im.height)),p
def build(tag,out,cfg):
    os.makedirs(out,exist_ok=True)
    # 1) yatay duvar birimi
    U,p=hcrop(L(tag+'1_0')); s=128/U.width; U=U.resize((128,round(U.height*s)),Image.LANCZOS); BH=U.height
    EL=round(BH*cfg['el'])                                         # yürüyüş yolunun yüksekliği
    T=trim(L(tag+'1_1')); T=T.resize((cfg['tw'],round(T.height*cfg['tw']/T.width)),Image.LANCZOS)
    # 2) dikey yürüyüş yolu (tekrarlanan dilim, 1 karo boyu)
    Vi=L(tag+'2_0'); va=arr(Vi); Hh=va.shape[0]
    col=va[:,:,3][:, :va.shape[1]//4].mean(1)                      # sol mazgal sırası profili
    q=period(col[int(Hh*.1):int(Hh*.7)],40,200)
    vw=cfg['vw']; sv=vw/Vi.width; n=max(1,round(128/(q*sv)))
    y0=int(Hh*cfg['vy0']); Vu=Vi.crop((0,y0,Vi.width,y0+n*q)).resize((vw,128),Image.LANCZOS)
    def V(c,y_from,y_to):          # karo satır aralığında (tuval y) yürüyüş yolu
        tile=Image.new('RGBA',(vw,128)); tile.alpha_composite(Vu)
        top=TY-EL
        for y in range(y_from,y_to):
            pass
        piece=Vu.crop((0,y_from-top,vw,y_to-top)); c.alpha_composite(piece,(CX-vw//2,y_from))
    vt=TY-EL; vm=TY-EL+64; vb=TY-EL+128
    D=cfg.get('hd',0)
    if D:                                  # yatay sur kalınlığı: arkaya yürüyüş yolu bandı (dikey yolun döndürülmüşü)
        band=Vu.rotate(90,expand=True).resize((128,D),Image.LANCZOS)
        U2=Image.new('RGBA',(128,BH+D-cfg['hov'])); U2.alpha_composite(band,(0,0)); U2.alpha_composite(U,(0,D-cfg['hov'])); U=U2; BH=U.height
    def piece(m,tower=True):
        c=Image.new('RGBA',(CW,CH)); E,Wm,Sb,N=m&1,m>>1&1,m>>2&1,m>>3&1
        if N: V(c,vt,vm if not Sb else vb)
        if Sb and not N: V(c,vm,vb)
        if Wm: c.alpha_composite(U.crop((0,0,66,BH)),(X0-2,BOT-BH))
        if E: c.alpha_composite(U.crop((62,0,128,BH)),(CX-2,BOT-BH))
        if tower: c.alpha_composite(T,(CX-T.width//2,BOT-T.height+2))
        return c
    for m in range(16):
        straight=m in (0b0011,0b1100)
        piece(m,not straight).save(os.path.join(out,'wall_'+format(m,'04b')+'.png'),optimize=True)
        if m in (1,2,4,8): piece(m,False).save(os.path.join(out,'wall_'+format(m,'04b')+'_nt.png'),optimize=True)
    t=Image.new('RGBA',(CW,CH)); t.alpha_composite(T,(CX-T.width//2,BOT-T.height+2)); t.save(os.path.join(out,'tower.png'),optimize=True)
    # 3) yatay kapı: 3 mazgal aralığı, kapı ortada, sur ölçeğinde
    for j,st in enumerate(('closed','open')):
        G,pg=hcrop(L(f'{tag}3_{j}')); G=G.resize((128,round(G.height*128/G.width)),Image.LANCZOS)
        c=Image.new('RGBA',(CW,CH)); c.alpha_composite(G,(X0,BOT-G.height)); c.save(os.path.join(out,f'gate_horizontal_{st}.png'),optimize=True)
    # 4) dikey kapı: yürüyüş yolu + kapı kulesi (alt kenar karonun altında)
    for j,st in enumerate(('closed','open')):
        Gi=trim(L(f'{tag}4_{j}')); gs=vw*cfg['gvw']/Gi.width; G=Gi.resize((round(Gi.width*gs),round(Gi.height*gs)),Image.LANCZOS)
        c=Image.new('RGBA',(CW,CH)); V(c,vt,vb)
        top=BOT-G.height; cut=max(0,vt-top); G=G.crop((0,cut,G.width,G.height))
        c.alpha_composite(G,(CX-G.width//2,BOT-G.height)); c.save(os.path.join(out,f'gate_vertical_{st}.png'),optimize=True)
    # 5) çapraz parçalar: eğim tam 45° (ekranda 1 karo sağa = 1 karo yukarı), sur yüksekliğinde
    for j,(name,target) in enumerate((('dg1',-1.0),('dg2',1.0))):
        a=arr(L(f'{tag}2_{j+1}')); k0=slope(a)
        # önce yatayla aynı yüksekliğe ölçekle (dikey kalınlık), sonra eğimi -1/+1 yap
        b=shear(a,-k0)                                             # düzle
        al=b[...,3]>60; ys=np.where(al.any(1))[0]; hh=ys.max()-ys.min()
        sc=BH*cfg['dgh']/hh; im=Image.fromarray(b).resize((round(b.shape[1]*sc),round(b.shape[0]*sc)),Image.LANCZOS); b=arr(im)
        t=topprof(b); Wd=b.shape[1]; pp=period(t[int(Wd*.1):int(Wd*.9)],15,90)
        n=max(1,round(128/pp)); w=n*pp; cx0=Wd//2
        ov=max(8,pp//3); b=b[:,cx0-w//2:cx0-w//2+w+ov].astype(float)
        for i in range(ov):                 # uçları üst üste karıştır: şerit kendi kendine dikişsiz eklenir
            t=(i+.5)/ov; b[:,i]=b[:,i]*t+b[:,w+i]*(1-t)
        b=b[:,:w].astype(np.uint8); b=np.array(Image.fromarray(b).resize((128,b.shape[0]),Image.LANCZOS))
        al=b[...,3]>60; cols=[np.where(al[:,x])[0] for x in range(40,88)]; th=np.median([c.max()-c.min() for c in cols if len(c)])
        b=np.array(Image.fromarray(b).resize((128,round(b.shape[0]*BH*cfg['dgh']/th)),Image.LANCZOS))   # dikey kalınlık = yatay sur yüksekliği
        b=shear(b,target)
        al=b[...,3]>40; ys=np.where(al.any(1))[0]; b=b[ys.min():ys.max()+1]
        bp=botprof(b); ybase=bp[64]                                # karo ortasındaki taban
        c=Image.new('RGBA',(136,400)); c.alpha_composite(Image.fromarray(b),(4,300-ybase)); c.save(os.path.join(out,name+'.png'),optimize=True)
    print(tag,'p',p,'BH',BH,'EL',EL,'tower',T.size,'Vq',q,'n',n)
build('A',W,{'hd':34,'hov':30,'el':0.78,'tw':118,'vw':96,'vy0':0.10,'gvw':1.0,'dgh':1.0})
build('B',os.path.join(W,'ottoman2'),{'hd':52,'hov':14,'el':0.78,'tw':118,'vw':96,'vy0':0.10,'gvw':1.0,'dgh':1.0})
