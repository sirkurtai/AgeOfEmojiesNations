# Atlı sayfası: python3 tools/sprites/cavalry_sheet.py <millet> [birim=cavalry]
# Kaynak assets/unit_src/<millet>/<birim>_1..4.png (1 durma, 2 yürüme, 3 saldırı: 5x8; 4 ölüm: 1x8)
# Çıktı assets/sprites/<millet>/extra/<birim>.webp: CW x CH kareler, satırlar: durma 0-4, yürüme 5-9, saldırı 10-14, ölüm 15
# Mızrak boyu değiştiği için ölçek satır satır değil, sayfa başına sabittir: yürüme sayfasının yan satırındaki
# at+süvari boyu T piksele (köylünün 1.6 katı) getirilir; toynaklar aynı çizgiye, yatay merkez atın alt yarısına oturur.
import sys, os, numpy as np
sys.path.insert(0,os.path.dirname(__file__)); from matte import matte
from PIL import Image
from scipy import ndimage as nd
nat=sys.argv[1]; u=sys.argv[2] if len(sys.argv)>2 else 'cavalry'; D=f'assets/unit_src/{nat}'
CW, CH, FOOT, T = 220, 200, 194, 122
def bands(prof, n, L):
    on=prof>0; segs=[]; i=0
    while i<L:
        if on[i]:
            j=i
            while j<L and on[j]: j+=1
            segs.append([i,j]); i=j
        else: i+=1
    while len(segs)>n:
        k=min(range(len(segs)-1), key=lambda k: segs[k+1][0]-segs[k][1]); segs[k][1]=segs[k+1][1]; del segs[k+1]
    if len(segs)!=n:   # kareler birbirine değiyor: her eşit bölme noktasının yakınındaki en boş sütundan kes
        pr=nd.uniform_filter1d(prof.astype(float),9); cuts=[0]
        for k in range(1,n):
            c=int(L*k/n); w=int(L/(2.5*n)); lo,hi=max(cuts[-1]+5,c-w),min(L-1,c+w)
            cuts.append(lo+int(np.argmin(pr[lo:hi])))
        cuts.append(L); return [(cuts[k],cuts[k+1]) for k in range(n)]
    cuts=[0]+[(segs[k][1]+segs[k+1][0])//2 for k in range(n-1)]+[L]
    return [(cuts[k], cuts[k+1]) for k in range(n)]
def cut(f, nr):
    im=np.array(Image.open(f).convert('RGB')); H,W=im.shape[:2]; ink=im.min(2)<238; rows=[]
    for (y0,y1) in bands(nd.binary_opening(ink.sum(1)>2, iterations=2), nr, H):
        cells=[]
        for (x0,x1) in bands(ink[y0:y1].sum(0)*(ink[y0:y1].sum(0)>1), 8, W):
            t=im[y0:y1,x0:x1]; rgba,m=matte(t)   # 2.63: iç beyaz boşluk + kenar halesi
            ys,xs=np.nonzero(m)
            y0b,y1b,x0b,x1b=ys.min(),ys.max()+1,xs.min(),xs.max()+1
            low=m[y0b+int((y1b-y0b)*0.6):y1b]; lx=np.nonzero(low.any(0))[0]   # alt %40: at gövdesi ve bacaklar
            cx=(lx.min()+lx.max())/2-x0b if len(lx) else (x1b-x0b)/2
            rc=m[y0b:y1b].sum(1); eh=int((rc>rc.max()*0.22).sum())   # mızraksız etkin boy: ince satırlar (mızrak, sorguç) sayılmaz
            cells.append((rgba[y0b:y1b,x0b:x1b], eh, cx))
        rows.append(cells)
    return rows
S=[cut(f'{D}/{u}_{i}.png',5) for i in (1,2,3)]+[cut(f'{D}/{u}_4.png',1)]
side=lambda rows,r: np.median([h for _,h,_ in rows[r]])
s=T/side(S[1],2)                                   # yürüme, yan satır (etkin boy)
ks=[s*side(S[1],2)/side(S[i],2) for i in range(3)]  # her sayfa kendi çözünürlüğünde: yan satırın etkin boyu eşitlenir
sd=s*side(S[1],2)/S[3][0][0][1]                    # ölüm 1. kare = yan satır etkin boyu
O=Image.new('RGBA',(CW*8,CH*16))
for si,rows in enumerate(S):
    k=sd if si==3 else ks[si]
    for r,cells in enumerate(rows):
        rr=si*5+r
        for c,(t,h,cx) in enumerate(cells):
            p=Image.fromarray(t); p=p.resize((max(1,round(p.width*k)),max(1,round(p.height*k))),Image.LANCZOS)
            x=int(c*CW+CW/2-cx*k); y=int(rr*CH+FOOT-p.height)
            cell=Image.new('RGBA',(CW,CH)); cell.alpha_composite(p,(x-c*CW,y-rr*CH)); O.alpha_composite(cell,(c*CW,rr*CH))
os.makedirs(f'assets/sprites/{nat}/extra',exist_ok=True); O.save(f'assets/sprites/{nat}/extra/{u}.webp',quality=92)
print('tamam',nat,u,'ölçek',[round(k,3) for k in ks],'ölüm',round(sd,3))
