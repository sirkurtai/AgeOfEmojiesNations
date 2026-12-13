# Geliştirme düğmesi simgeleri -> tek atlas assets/sprites/ui/icons.webp (16 sütunlu ızgara, hücre 160px, sırası UIC listesinde)
# Kullanım: python3 tools/sprites/ui_icons.py ad=dosya ...  (ad sırası koddaki UIC ile aynı olmalı)
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
C=160; COLS=16; items=[a.split('=',1) for a in sys.argv[1:]]
A=Image.new('RGBA',(C*min(COLS,len(items)),C*((len(items)+COLS-1)//COLS)))   # ızgara: 16 sütun
for i,(n,f) in enumerate(items):
    im=np.array(Image.open(f).convert('RGB'))
    wh=im.min(2)>238; lab,_=nd.label(wh); b=set(lab[0])|set(lab[-1])|set(lab[:,0])|set(lab[:,-1]); b.discard(0)
    m=~np.isin(lab,list(b))
    if n.startswith('i_'):   # çerçevesiz simge: içteki büyük beyaz boşluklar da saydam (dişli deliği gibi), küçük parlamalar kalır
        big=max(1500,int(wh.size*0.01)); sz=nd.sum(wh,lab,range(1,lab.max()+1))
        m&=~np.isin(lab,[j+1 for j,z in enumerate(sz) if z>big])
    m=nd.binary_opening(m,iterations=2)
    ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    a=(nd.gaussian_filter(m.astype(float),0.8)*255).astype(np.uint8)
    t=Image.fromarray(np.dstack([im,a])).crop((x0,y0,x1,y1)); s=max(t.size); sq=Image.new('RGBA',(s,s)); sq.paste(t,((s-t.width)//2,(s-t.height)//2))
    A.paste(sq.resize((C,C),Image.LANCZOS),((i%COLS)*C,(i//COLS)*C)); print(i,n,t.size)
A.save('assets/sprites/ui/icons.webp',quality=90)
