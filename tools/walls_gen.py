# Otomatik bağlantılı sur parçaları: 16 duvar + 4 kapı. Hepsi aynı 3B geometriyle (eğik izdüşüm) çizilir,
# dokular dünya koordinatına hizalıdır; böylece yan yana gelen parçalar dikişsiz birleşir.
from PIL import Image; import numpy as np, os
K=0.22                 # yükseklik başına sola kayma (doğu yüzleri görünür)
W=128; SS=3; R=W*SS    # son çözünürlük ve süper örnekleme
OX,OY,CW,CH=-0.22,-0.80,1.30,1.88   # tuval: x∈[-0.22,1.08], y∈[-0.80,1.08] (karo birimi)
E=0.02                 # bağlantı yönünde komşuya taşma (dikiş kalmasın)
HW=0.50; T0,T1=0.28,0.72          # duvar yüksekliği ve kalınlığı
P0,P1,HP=0.20,0.80,0.68            # kule (köşe/uç) ayak izi ve yüksekliği
MH,MD,MW,MP=0.09,0.085,0.11,0.20   # mazgal yükseklik, derinlik, genişlik, aralık
sh=Image.open(os.path.join(os.path.dirname(__file__),'walls_shield.png')); sh=np.array(sh.crop((0,5,sh.size[0],sh.size[1]))).astype(float)/255
def hsh(i,j): return (((np.asarray(i)*73856093)^(np.asarray(j)*19349663)^0x5bd1e995)%1000)/1000.0
BR=np.array([218,194,160])/255; MO=np.array([160,136,108])/255; TOP=np.array([233,216,188])/255; PL=np.array([196,192,184])/255
WOOD=np.array([150,92,44])/255; IRON=np.array([70,70,74])/255
def brick(u,v,shade):
    bw,bh=0.2,0.085
    col=np.zeros(u.shape+(3,))
    r=np.floor(v/bh).astype(int); off=(r%2)*0.1
    c=np.floor((u+off)/bw).astype(int); fu=(u+off)-c*bw; fv=v-r*bh
    jit=0.92+0.14*hsh(np.mod(c,5),r)
    base=BR[None,:]*jit[...,None]
    base=np.where((fv>bh-0.016)[...,None],base*1.07,base)
    base=np.where((fv<0.016)[...,None],base*0.9,base)
    mort=(fu<0.011)|(fv<0.010)
    col=np.where(mort[...,None],MO[None,:],base)
    # taban: büyük gri taşlar
    pb=v<0.075
    pc=np.floor((u+0.0)/0.25).astype(int); pf=u-pc*0.25
    pcol=PL[None,:]*(0.94+0.1*hsh(np.mod(pc,4),99))[...,None]
    pcol=np.where(((pf<0.012)|(np.abs(v-0.075)<0.008))[...,None],MO[None,:]*1.05,pcol)
    col=np.where(pb[...,None],pcol,col)
    return np.clip(col*shade,0,1)
def slab(x,y,shade):
    c=np.floor(x/0.2).astype(int); r=np.floor(y/0.2).astype(int)
    fx=x-c*0.2; fy=y-r*0.2
    jit=0.95+0.08*hsh(np.mod(c,5),np.mod(r,5)+50)
    col=TOP[None,:]*jit[...,None]
    col=np.where(((fx<0.01)|(fy<0.01))[...,None],TOP*0.86,col)
    return np.clip(col*shade,0,1)
def wood(u,v,shade):
    pl=np.floor(u/0.045).astype(int); fu=u-pl*0.045
    col=WOOD[None,:]*(0.9+0.2*hsh(np.mod(pl,7),3))[...,None]
    col=np.where((fu<0.006)[...,None],WOOD*0.6,col)
    return np.clip(col*shade,0,1)
def iron(u,v,shade): return np.clip(np.broadcast_to(IRON*1.3*shade,u.shape+(3,)).copy(),0,1)
TEX={'stone':brick,'wood':wood,'iron':iron}
class Canvas:
    def __init__(s):
        n=(int(CH*R),int(CW*R)); s.rgb=np.zeros(n+(3,)); s.a=np.zeros(n)
        yy,xx=np.mgrid[0:n[0],0:n[1]]; s.sx=(xx+0.5)/R+OX; s.sy=(yy+0.5)/R+OY
    def put(s,m,col,alpha=None):
        if alpha is None: s.rgb[m]=col[m] if col.ndim==3 else col; s.a[m]=1
        else:
            A=alpha[m][...,None]; c=col[m] if col.ndim==3 else col
            s.rgb[m]=s.rgb[m]*(1-A)+c*A; s.a[m]=np.maximum(s.a[m],alpha[m])
    # Kutu: x0..x1, y0..y1, yükseklik h. faces: hangi yüzler çizilsin. tex: 'stone' ya da 'wood'
    def box(s,x0,x1,y0,y1,h,east=True,front=True,top=True,decal=None,arch=None,tex='stone',z0=0,edge=None):
        edge=edge or {}
        sx,sy=s.sx,s.sy
        if east:
            z=(x1-sx)/K; y=sy+z
            m=(z>=z0)&(z<=h)&(y>=y0)&(y<=y1)
            col=TEX[tex](y,z,0.74)
            col=s.outline(col,y,z,y0,y1,z0,h,edge.get('e',(True,True,True,True)))
            s.put(m,col)
        if front:
            z=y1-sy; x=sx+K*z
            m=(z>=z0)&(z<=h)&(x>=x0)&(x<=x1)
            col=TEX[tex](x,z,1.0)
            col=s.outline(col,x,z,x0,x1,z0,h,edge.get('f',(True,True,True,True)))
            if arch: col,m=arch(x,z,col,m)
            if decal:
                for (img,cx,cz,hh) in decal:
                    ih,iw=img.shape[:2]; ww=hh*iw/ih
                    u=(x-(cx-ww/2))/ww; v=1-(z-(cz-hh/2))/hh
                    dm=m&(u>=0)&(u<1)&(v>=0)&(v<1)
                    iu=np.clip((u*iw).astype(int),0,iw-1); iv=np.clip((v*ih).astype(int),0,ih-1)
                    px=img[iv,iu]; al=px[...,3]*dm
                    col=col*(1-al[...,None])+px[...,:3]*al[...,None]
            s.put(m,col)
        if top:
            x=sx+K*h; y=sy+h
            m=(x>=x0)&(x<=x1)&(y>=y0)&(y<=y1)
            col=slab(x,y,1.06) if tex=='stone' else TEX[tex](x,y,1.15)
            col=s.outline(col,x,y,x0,x1,y0,y1,edge.get('t',(True,True,True,True)))
            s.put(m,col)
    def outline(s,col,u,v,u0,u1,v0,v1,sides):
        d=0.010; f=np.ones(u.shape)
        L,Rr,B,Tt=sides
        if L and u0>-0.001: f=np.where(u-u0<d,0.62,f)
        if Rr and u1<1.001: f=np.where(u1-u<d,0.62,f)
        if B: f=np.where(v-v0<d,0.62,f)
        if Tt: f=np.where(v1-v<d,0.62,f)
        return col*f[...,None]
    def merlons_x(s,x0,x1,yb,yf,h):     # yatay duvarın arka ve ön kenarı boyunca
        for y_ in (yb,yf-MD):
            i=int(np.floor((x0-0.045)/MP))
            while True:
                mx=0.045+MP*i
                if mx>x1-0.001: break
                if mx>=x0-1e-6 and mx+MW<=x1+1e-6: s.box(mx,mx+MW,y_,y_+MD,h+MH,z0=h)
                i+=1
    def merlons_y(s,y0,y1,xl,xr,h):     # dikey duvarın batı ve doğu kenarı boyunca (arkadan öne)
        i=int(np.floor((y0-0.045)/MP)); ys=[]
        while True:
            my=0.045+MP*i
            if my>y1-0.001: break
            if my>=y0-1e-6 and my+MW<=y1+1e-6: ys.append(my)
            i+=1
        for my in ys:
            for x_ in (xl,xr-MD): s.box(x_,x_+MD,my,my+MW,h+MH,z0=h)
    def tower(s,x0,x1,y0,y1,h,banner=True):
        s.box(x0,x1,y0,y1,h,decal=[(sh,(x0+x1)/2,h*0.56,min(0.30,h*0.44))] if banner else None)
        w=x1-x0; d=y1-y0; m=0.1
        # dört kenarda mazgallar (arkadan öne)
        for fx in (0,0.5,1):
            mx=x0+fx*(w-m)
            s.box(mx,mx+m,y0,y0+MD,h+MH,z0=h)
        for fy in (0.5,):
            my=y0+fy*(d-m)
            s.box(x0,x0+MD,my,my+m,h+MH,z0=h); s.box(x1-MD,x1,my,my+m,h+MH,z0=h)
        for fx in (0,0.5,1):
            mx=x0+fx*(w-m)
            s.box(mx,mx+m,y1-MD,y1,h+MH,z0=h)
    def save(s,path):
        im=Image.fromarray(np.dstack([np.clip(s.rgb*255,0,255),s.a*255]).astype(np.uint8),'RGBA')
        im=im.resize((int(CW*W),int(CH*W)),Image.LANCZOS); im.save(path,optimize=True); return im
def hwall(c,x0,x1,banner=False):
    c.box(x0,x1,T0,T1,HW,east=x1<0.99,decal=[(sh,(x0+x1)/2,0.27,0.30)] if banner else None,edge={'f':(x0>0,x1<1,True,True),'t':(x0>0,x1<1,True,True)})
    c.merlons_x(x0,x1,T0,T1,HW)
def vwall(c,y0,y1):
    c.box(T0,T1,y0,y1,HW,front=y1<0.99,edge={'e':(y0>0,y1<1,True,True),'t':(True,True,y0>0,y1<1)})
    c.merlons_y(y0,y1,T0,T1,HW)
def wall(mask):
    c=Canvas(); e_,w_,s_,n_=mask&1,mask&2,mask&4,mask&8
    if mask==3: hwall(c,-E,1+E,banner=True)
    elif mask==12: vwall(c,-E,1+E)
    else:
        if n_: vwall(c,-E,P0)
        if w_: hwall(c,-E,P0)
        if e_: hwall(c,P1,1+E)
        c.tower(P0,P1,P0,P1,HP)
        if s_: vwall(c,P1,1+E)
    return c
def gate_h(open_):
    c=Canvas()
    hwall(c,-E,0.24); hwall(c,0.76,1+E)
    def arch(x,z,col,m):
        cx,hw_,zr=0.5,0.17,0.25
        inside=(np.abs(x-cx)<hw_)&((z<zr)|((x-cx)**2+(z-zr)**2<hw_**2))
        ring=(np.abs(x-cx)<hw_+0.035)&((z<zr)|((x-cx)**2+(z-zr)**2<(hw_+0.035)**2))&~inside
        col=np.where(ring[...,None],np.clip(col*1.12,0,1),col)
        if open_:
            dk=np.array([40,32,28])/255*(0.7+0.6*np.clip(z/0.4,0,1))[...,None]
            light=inside&(z<0.05)
            col=np.where(inside[...,None],dk,col); col=np.where(light[...,None],np.array([88,120,60])/255,col)
            # kanatlar açık: kemerin iki yanında ince tahta
            leaf=inside&(np.abs(np.abs(x-cx)-hw_+0.02)<0.02)&(z<zr+0.08)
            col=np.where(leaf[...,None],wood(x,z,0.8),col)
        else:
            wd=wood(x,z,1.0)
            band=(np.abs(z-0.07)<0.012)|(np.abs(z-0.24)<0.012)
            wd=np.where(band[...,None],IRON,wd)
            seam=np.abs(x-cx)<0.006
            wd=np.where(seam[...,None],WOOD*0.45,wd)
            ring_=(np.abs(np.hypot(np.abs(x-cx)-0.045,z-0.15)-0.018)<0.006)
            wd=np.where(ring_[...,None],np.array([200,160,60])/255,wd)
            col=np.where(inside[...,None],wd,col)
        return col,m
    c.box(0.24,0.76,0.25,0.75,0.56,arch=arch,east=False)
    c.merlons_x(0.25,0.75,0.25,0.75,0.56)
    for x0 in (0.0,0.74):
        c.tower(x0,x0+0.26,0.20,0.80,HP+0.04,banner=True)
    return c
def gate_v(open_):
    # Kuzey-güney surundaki kapı: kuzeyde kule, güneyde ayak, aradaki geçitte doğu-batı yolu ve kapı kanatları
    c=Canvas()
    sx,sy=c.sx,c.sy
    pm=(sy>0.30)&(sy<0.70)&(sx>0.03)&(sx<0.97)
    cob=slab(sx*1.6,sy*1.6,0.80); c.put(pm,cob,alpha=np.where(pm,0.8,0))
    vwall(c,-E,0.02)
    c.tower(0.16,0.84,0.0,0.24,HP,banner=True)
    if open_:
        c.box(0.50,0.80,0.25,0.29,0.40,tex='wood')
        c.box(0.50,0.80,0.75,0.79,0.40,tex='wood')
    else:
        c.box(0.36,0.64,0.24,0.80,0.46,tex='wood')
        for yb in (0.33,0.50,0.67): c.box(0.355,0.645,yb,yb+0.035,0.47,front=False,east=True,tex='iron')
    c.box(0.24,0.76,0.80,1.0,0.54,decal=[(sh,0.5,0.30,0.26)])
    c.merlons_x(0.24,0.76,0.80,1.0,0.54)
    vwall(c,0.98,1+E)
    return c
OUT=os.path.join(os.path.dirname(__file__),'..','walls'); os.makedirs(OUT,exist_ok=True)
for mk in range(16): wall(mk).save(f'{OUT}/wall_{mk:04b}.png')
gate_h(True).save(OUT+'/gate_horizontal_open.png'); gate_h(False).save(OUT+'/gate_horizontal_closed.png')
gate_v(True).save(OUT+'/gate_vertical_open.png'); gate_v(False).save(OUT+'/gate_vertical_closed.png')
print('ok')
