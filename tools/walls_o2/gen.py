# Osmanlı 2. seviye sur parçaları: kullanıcının verdiği resimden ayıklanan yatay duvar ve kule parçalarıyla 16 bağlantı maskesi.
# Tuval 166x320 (128 px/karo); karo = x 28..156, y 182..310. Oyunda WALL2_* sabitleriyle çizilir.
# Hepsi düz önden görünüm (eğik değil): kuleler, yatay gövde ve dikey sur aynı açıdan.
from PIL import Image, ImageDraw
import os
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(D,'..','..','walls','ottoman2')
H=Image.open(os.path.join(D,'horiz.png')).convert('RGBA'); P=Image.open(os.path.join(D,'pillar.png')).convert('RGBA')
CW,CH,TY=166,320,182; CX=92; BOT=TY+126
# 1) yatay gövde birimi: kemerli bölüm (x 105..265); kenardaki sancak parçası düz duvarla örtülür
u=H.crop((105,0,265,H.height)).copy()
patch=H.crop((225,62,240,H.height)); u.paste(patch,(145,62)); u.paste(patch,(150,62))
BW,BH=128,round(H.height*0.8); unit=u.resize((BW,BH),Image.LANCZOS)
tower=P.resize((round(P.width*0.8),round(P.height*0.8)),Image.LANCZOS)
# 2) düz dikey sur: üstten görünen yürüyüş yolu (iki yanda mazgal, altın şerit) + güney ucunda ön yüz
VW=72; X0=CX-VW//2
face=u.crop((0,0,42,u.height)).resize((VW,BH),Image.LANCZOS)
merl=H.crop((150,40,190,72)).resize((14,20),Image.LANCZOS)
def vert():
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(c)
    top=TY-182; bot=TY-54             # yürüyüş yolu yatay surun üst çizgisi hizasında: kuzeydeki yatay surun üstünden güneydekinin üstüne kesintisiz
    d.rectangle([X0,top,X0+VW-1,bot+2],fill=(198,178,140,255))
    for y in range(top,bot+2,32): d.line([X0+16,y,X0+VW-17,y],fill=(160,140,108,255),width=2)
    d.line([X0+VW//2,top,X0+VW//2,bot],fill=(176,156,122,255),width=1)
    for x in (X0+14,X0+15,X0+VW-16,X0+VW-15): d.line([x,top,x,bot+2],fill=(214,162,52,255))
    for y in range(top,bot,32):
        c.alpha_composite(merl,(X0,y)); c.alpha_composite(merl,(X0+VW-14,y))
    return c
VERT=vert()
for m in range(16):
    c=Image.new('RGBA',(CW,CH),(0,0,0,0))
    E,W,S,N=m&1,m>>1&1,m>>2&1,m>>3&1
    if N: c.alpha_composite(VERT)                       # kuzeye bağlı: dikey surun bu karodaki parçası (yatay surun üst hizasına kadar)
    if W: c.alpha_composite(unit.crop((0,0,BW//2+2,BH)),(28-2,BOT-BH))
    if E: c.alpha_composite(unit.crop((BW//2-2,0,BW,BH)),(CX-2,BOT-BH))
    if m!=0b0011 and m!=0b1100: c.alpha_composite(tower,(CX-tower.width//2,BOT-tower.height+2))
    c.save(os.path.join(OUT,'wall_'+format(m,'04b')+'.png'),optimize=True)
t=Image.new('RGBA',(CW,CH),(0,0,0,0)); t.alpha_composite(tower,(CX-tower.width//2,BOT-tower.height+2)); t.save(os.path.join(OUT,'tower.png'),optimize=True)   # kuleyi önündeki dikey surun üstüne yeniden çizmek için
print('ok')
