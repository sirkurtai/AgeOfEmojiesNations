# Mancınık sayfası (B7f): python3 tools/sprites/catapult_sheet.py <millet>
# Kaynak assets/unit_src/<millet>/catapult_1..7.png: 1 durma-1, 2 durma-2, 3 yürüme-1, 4 yürüme-2, 5 saldırı-1, 6 saldırı-2, 7 yıkılış
#  part 1: 6 satır x 4 sütun (G, GD, D; her yön 2 satır = 8 kare), part 2: 4 x 4 (KD, K), yıkılış: 2 x 4 (doğuya bakar)
#  Izgara eşit bölünür; hücre kenarındaki gri çizgiler silinir. GD satırları ChatGPT'de güneybatıya bakıyorsa FLIP_SE ile aynalanır.
# Çıktı assets/sprites/<millet>/extra/catapult.webp: CW x CH kareler, 16 satır x 8: durma 0-4, yürüme 5-9, saldırı 10-14 (K, KD, D, GD, G), yıkılış 15
import sys, os, numpy as np
sys.path.insert(0,os.path.dirname(__file__)); from matte import matte
from PIL import Image
from scipy import ndimage as nd
nat=sys.argv[1]; D=f'assets/unit_src/{nat}'
FLIP_SE = '--noflip' not in sys.argv
TMP_N = '--tmpn' in sys.argv
UN = next((a[7:] for a in sys.argv if a.startswith('--unit=')), 'catapult')   # 2.84: --unit=sahi (özel top)          # part 2 hatalıysa: K/KD saldırısı için G/GD satırlarını kullan
CW, CH, FOOT, T = 240, 200, 194, 133   # T: yan görünüm (bayrak dahil) boyu; topçu ≈ köylü boyu
def grid(f, lines, cols=4, pad=0.025):
    im=np.array(Image.open(f).convert('RGB')); H,W=im.shape[:2]; out=[]
    for r in range(lines):
        row=[]
        for c in range(cols):
            y0,y1=int(H*r/lines),int(H*(r+1)/lines); x0,x1=int(W*c/cols),int(W*(c+1)/cols)
            t=im[y0:y1,x0:x1].copy(); p=max(4,int(min(t.shape[:2])*pad))
            t[:p]=255; t[-p:]=255; t[:,:p]=255; t[:,-p:]=255           # ızgara çizgisi
            rgba,m=matte(t)
            mn=t.min(2).astype(int); sp=t.max(2).astype(int)-mn       # A-çatının içi gibi kapalı beyaz boşluklar
            lb,n=nd.label((mn>243)&(sp<8)&m)
            if n:
                ar=nd.sum(np.ones_like(mn),lb,range(1,n+1)); big=np.isin(lb,1+np.nonzero(ar>=120)[0])
                big=nd.binary_dilation(big,iterations=1)&(mn>230); rgba[big,3]=0; m=m&~big
            ys,xs=np.nonzero(m)
            if len(ys):                                                 # yerdeki açık gri gölge (alt %22)
                yb=ys.min()+int((ys.max()-ys.min())*0.78); sh=(mn>190)&(sp<16)&m; sh[:yb]=False
                sh=nd.binary_dilation(sh,iterations=1)&(mn>175)&(sp<20); rgba[sh,3]=0; m=m&~sh
                m=nd.binary_opening(m,iterations=1)|(m&(rgba[...,3]>200)); ys,xs=np.nonzero(m)
            if len(ys)==0: row.append(None); continue
            y0b,y1b,x0b,x1b=ys.min(),ys.max()+1,xs.min(),xs.max()+1
            low=m[y0b+int((y1b-y0b)*0.7):y1b]; lx=np.nonzero(low.any(0))[0]
            cx=(lx.min()+lx.max())/2-x0b if len(lx) else (x1b-x0b)/2
            row.append([rgba[y0b:y1b,x0b:x1b], y1b-y0b, cx])
        out.append(row)
    return out
def dirs(rows):   # her yön 2 satır x 4 = 8 kare
    return [rows[2*k]+rows[2*k+1] for k in range(len(rows)//2)]
def flip(fr): return [[np.ascontiguousarray(t[:,::-1]), h, t.shape[1]-cx] for t,h,cx in fr]
med=lambda fr: float(np.median([h for _,h,_ in fr]))
A={}
for name,(a,b) in {'idle':(1,2),'walk':(3,4),'attack':(5,6)}.items():
    p1=dirs(grid(f'{D}/{UN}_{a}.png',6)); p2=dirs(grid(f'{D}/{UN}_{b}.png',4))
    S,SE,E=p1; NE,N=p2
    if FLIP_SE: SE=flip(SE)
    k1=T/med(E); k2=k1*med(S)/med(N)          # part 2 kendi çözünürlüğünde: K satırı = G satırı boyu
    rows=[(N,k2),(NE,k2),(E,k1),(SE,k1),(S,k1)]
    if TMP_N and name=='attack': rows[0]=(S,k1); rows[1]=(SE,k1)
    KF=next((float(a[7:]) for a in sys.argv if a.startswith('--katk=')),None)   # part 1 başka ölçekteyse (transpose): yürüyüş ölçeği / KF
    if ('--katk' in sys.argv or KF) and name=='attack': rows=[(fr,A['walk'][i][1]/(KF if KF and i>=2 else 1)) for i,(fr,k) in enumerate(rows)]   # kaynak ölçeği aynıysa atış ölçeğini yürüyüşten al
    A[name]=rows
dth=grid(f'{D}/{UN}_7.png',2); dth=dth[0]+dth[1]
kd=T/dth[0][1]
O=Image.new('RGBA',(CW*8,CH*16))
def put(rr,c,t,cx,k):
    p=Image.fromarray(t); p=p.resize((max(1,round(p.width*k)),max(1,round(p.height*k))),Image.LANCZOS)
    cell=Image.new('RGBA',(CW,CH)); cell.alpha_composite(p,(max(0,min(CW-p.width,int(CW/2-cx*k))),max(0,FOOT-p.height))); O.alpha_composite(cell,(c*CW,rr*CH))
for si,name in enumerate(['idle','walk','attack']):
    for r,(fr,k) in enumerate(A[name]):
        for c,(t,h,cx) in enumerate(fr): put(si*5+r,c,t,cx,k)
for c,(t,h,cx) in enumerate(dth): put(15,c,t,cx,kd)
os.makedirs(f'assets/sprites/{nat}/extra',exist_ok=True); O.save(f'assets/sprites/{nat}/extra/{UN}.webp',quality=92)
print('tamam',nat,'ölçek',{n:[round(k,3) for _,k in A[n]] for n in A},'ölüm',round(kd,3))
