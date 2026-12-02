# Osmanlı 2. seviye sur parçaları: kullanıcının verdiği resimden ayıklanan yatay duvar ve kule parçalarıyla 16 bağlantı maskesi.
# Parça tuvali oyundaki walls/*.png ile aynı: 166x240, karo = x 28..156, y 102..230 (128 px/karo).
from PIL import Image
import os
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','..','walls','ottoman2')
H=Image.open(os.path.join(D,'horiz.png')).convert('RGBA'); P=Image.open(os.path.join(D,'pillar.png')).convert('RGBA')
# 1) tekrarlanan duvar birimi: kemerli bölüm (x 105..265); kenardaki sancak parçası düz duvarla örtülür
u=H.crop((105,0,265,H.height)).copy()
patch=H.crop((225,62,240,H.height)); u.paste(patch,(145,62)); u.paste(patch,(150,62))
BW,BH=128,round(H.height*0.8); unit=u.resize((BW,BH),Image.LANCZOS)
BOT=228
tower=P.resize((round(P.width*0.8),round(P.height*0.8)),Image.LANCZOS)
pa=np.array(P); hh=pa.shape[0]
for y in range(0,66):
    for x in range(pa.shape[1]):
        r,g,b,a=pa[y,x]
        if a and ((int(b)>int(r)+10) or y<34 or (y<64 and 22<x<96 and r>140 and g>100 and b<120 and int(r)-int(b)>70)): pa[y,x]=(168,146,112,255) if (y>=40 and 18<x<100) else (0,0,0,0)
col=Image.fromarray(pa).crop((0,30,P.width,P.height)).resize((round(P.width*0.8),160),Image.LANCZOS)
col.save(os.path.join(D,'_col_preview.png')) if False else None
CX=92
# düz dikey sur: 1. seviyenin kesintisiz sur geometrisi, 2. seviyenin taş rengi + altın şeritle
V=np.array(Image.open(os.path.join(D,'..','..','walls','wall_1100.png')).convert('RGBA')).astype(float)
L1=V[V[...,3]>200][:,:3].mean(0); hb=np.array(H).astype(float); L2=hb[hb[...,3]>200][:,:3].mean(0)
V[...,:3]=np.clip(V[...,:3]*(L2/L1),0,255)
Vi=Image.fromarray(V.astype(np.uint8)); bx=Vi.getbbox(); sw=round((bx[2]-bx[0])*1.2)
Vs=Vi.crop((bx[0],0,bx[2],240)).resize((sw,240),Image.LANCZOS)
VERT=Image.new('RGBA',(166,240),(0,0,0,0)); x0=CX-round((CX-bx[0])*1.2); VERT.alpha_composite(Vs,(x0,0))
va=np.array(VERT); top=[y for y in range(240) if va[y,:,3].max()>0][0]
GOLD=(214,162,52,255)
for y in range(top+8,top+138):            # yürüyüş yolunun iki kenarında altın şerit
    for xx in (x0+round(16*1.2)-1, x0+round(16*1.2), x0+sw-round(26*1.2), x0+sw-round(26*1.2)+1):
        if 0<=xx<166 and va[y,xx,3]>0: va[y,xx]=GOLD
VERT=Image.fromarray(va)
for m in range(16):
    c=Image.new('RGBA',(166,240),(0,0,0,0))
    E,W,S,N=m&1,m>>1&1,m>>2&1,m>>3&1
    if W: c.alpha_composite(unit.crop((0,0,BW//2+2,BH)),(28-2,BOT-BH))
    if E: c.alpha_composite(unit.crop((BW//2-2,0,BW,BH)),(CX-2,BOT-BH))
    if m==0b1100: c.alpha_composite(VERT)   # düz dikey sur: kesintisiz duvar (burç yok)
    elif m!=0b0011: c.alpha_composite(tower,(CX-tower.width//2,BOT-tower.height+2))
    c.save(os.path.join(OUT,'wall_'+format(m,'04b')+'.png'),optimize=True)
print('ok')
