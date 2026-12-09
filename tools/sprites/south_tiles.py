"""Düz (kare) görünüm için kaynak tesisi görsellerini oyuna koyar.
Kullanım: python3 tools/sprites/south_tiles.py <18 dosya yolu, istemdeki sırayla>
Sıra: tarla 1-5, değirmen, fidanlık 1-5, oduncu, taş madeni 1-5, taş ocağı.
Her görselin beyaz kenarı silinir, içerik kare olarak 512x512'ye oturtulur
ve assets/sprites/ottoman/south/ altına yazılır (farm_0..4, mill, nursery_0..4, lumber, mine_0..4, quarry).
Tarla/fidanlık/maden karesi ayak izine tam gerilir; binalar karede kalır, köşedeki beyaz saydam olur."""
import sys, pathlib, numpy as np
from PIL import Image
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from slice import fg_mask
R=pathlib.Path(__file__).resolve().parents[2]; OUT=R/'assets/sprites/ottoman/south'
NAMES=[f'farm_{i}' for i in range(5)]+['mill']+[f'nursery_{i}' for i in range(5)]+['lumber']+[f'mine_{i}' for i in range(5)]+['quarry']
def tile(path,name,plot):
    im=Image.open(path).convert('RGB'); fg,_=fg_mask(im)
    ys,xs=np.where(fg); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    a=np.dstack([np.asarray(im),np.where(fg,255,0).astype(np.uint8)])
    if plot: a[...,3]=255                       # zemin karesi: tamamı opak
    c=Image.fromarray(a,'RGBA').crop((x0,y0,x1,y1)).resize((512,512),Image.LANCZOS)
    c.save(OUT/f'{name}.webp',quality=90,method=6); return (x1-x0,y1-y0)
if __name__=='__main__':
    P=sys.argv[1:]; assert len(P)==18, f'18 görsel gerekli, {len(P)} geldi'
    OUT.mkdir(parents=True,exist_ok=True)
    for p,n in zip(P,NAMES):
        wh=tile(p,n,not n in('mill','lumber','quarry')); r=wh[1]/wh[0]
        print(n.ljust(10),'içerik',wh,'oran %.2f'%r,'  <-- kare değil, kontrol et' if abs(r-1)>0.12 else '')
