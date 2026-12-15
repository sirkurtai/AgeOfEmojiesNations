# Kaynak sayfa düzeltme (2.85): python3 tools/sprites/sheet_prep.py <giriş> <çıkış> [mirror=3,4,5,6] [transpose]
#  mirror: part 1 (6 satır x 4) sayfasında verilen satırları kare kare aynalar (yanlış yöne bakan GD/D satırları)
#  transpose: ChatGPT 8 satır x 3 sütun (G, GD, D sütunları) çizdiyse 6x4 düzene çevirir (ızgara çizgisi aranır)
import sys, numpy as np
from PIL import Image, ImageOps
src,dst=sys.argv[1],sys.argv[2]; args=sys.argv[3:]
im=Image.open(src).convert('RGB')
if 'transpose' in args:
    a=np.array(im).astype(int); H,W=a.shape[:2]; g=(a.min(2)<240)&(a.max(2)-a.min(2)<12)
    def lines(prof,L):
        v=[i for i in range(L) if prof[i]>0.6]; out=[]
        for t in v:
            if out and t-out[-1][-1]<=2: out[-1].append(t)
            else: out.append([t])
        b=sorted(set([0]+[int(np.mean(o)) for o in out]+[L])); return [(b[i],b[i+1]) for i in range(len(b)-1) if b[i+1]-b[i]>50]
    rows=lines(g.mean(1),H); cols=lines(g.mean(0),W)
    if len(rows)!=8 or len(cols)!=3: rows=[(H*i//8,H*(i+1)//8) for i in range(8)]; cols=[(W*i//3,W*(i+1)//3) for i in range(3)]
    O=Image.new('RGB',(1024,1536),'white'); su=min(1,min(250/(x1-x0) for x0,x1 in cols),min(250/(y1-y0) for y0,y1 in rows))   # tek ölçek: oranlar korunur
    for k in range(3):
        for f in range(8):
            (y0,y1),(x0,x1)=rows[f],cols[k]; c=np.array(im.crop((x0,y0,x1,y1))); c[:6]=255;c[-6:]=255;c[:,:6]=255;c[:,-6:]=255
            c=Image.fromarray(c); c=c.resize((int(c.width*su),int(c.height*su)))
            O.paste(c,((f%4)*256+(256-c.width)//2,(2*k+f//4)*256+256-c.height-6))
    im=O
for a in args:
    if a.startswith('mirror='):
        W,H=im.size
        for r in [int(x)-1 for x in a[7:].split(',')]:
            for c in range(4):
                b=(W*c//4,H*r//6,W*(c+1)//4,H*(r+1)//6); im.paste(ImageOps.mirror(im.crop(b)),b[:2])
im.save(dst); print('tamam',dst)
