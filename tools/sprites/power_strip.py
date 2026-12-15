# Güç efekti şeridi (C3): python3 tools/sprites/power_strip.py <millet>
# Kaynak assets/unit_src/<millet>/power.png: 1536x1024, 2 satır x 4 kare (8 kare). Kareler yerinden oynatılmadan kesilir (hareket korunur).
# Beyaz arka plan "beyazdan ayrıştırma" ile saydam yapılır (yumuşak duman/parıltı korunur).
# Çıktı assets/sprites/<millet>/extra/power.webp: 8 kare yan yana, her kare FW x FH
import sys, os, numpy as np
from PIL import Image
nat=sys.argv[1]; FW,FH=288,384
im=np.array(Image.open(f'assets/unit_src/{nat}/power.png').convert('RGB')).astype(np.float32); H,W=im.shape[:2]
m=(im.min(2)<246)                                   # çerçeve çizgisi varsa ızgarayı ona göre al
ry=np.nonzero(m.mean(1)>0.6)[0]; cx=np.nonzero(m.mean(0)>0.6)[0]
if len(ry)>=2 and len(cx)>=2: im=im[ry.min():ry.max()+1, cx.min():cx.max()+1]; H,W=im.shape[:2]
O=Image.new('RGBA',(FW*8,FH))
for k in range(8):
    r,c=divmod(k,4); t=im[H*r//2:H*(r+1)//2, W*c//4:W*(c+1)//4].copy(); h,w=t.shape[:2]; p=max(3,int(min(h,w)*0.012))
    t[:p]=255; t[-p:]=255; t[:,:p]=255; t[:,-p:]=255
    a=np.clip(((255-t)/255).max(2)*1.15,0,1); a[a<0.04]=0
    rgb=np.clip((t-255*(1-a[...,None]))/np.maximum(a[...,None],1e-3),0,255)
    fr=Image.fromarray(np.dstack([rgb,a*255]).astype(np.uint8)).resize((FW,FH),Image.LANCZOS); O.paste(fr,(k*FW,0))
os.makedirs(f'assets/sprites/{nat}/extra',exist_ok=True); O.save(f'assets/sprites/{nat}/extra/power.webp',quality=90); print('tamam',nat)
