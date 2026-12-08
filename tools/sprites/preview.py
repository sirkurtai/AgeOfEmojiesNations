"""Bir milletin birim şeritlerini tek resimde gösterir (göz kontrolü için).
Kullanım: python3 tools/sprites/preview.py english [çıktı.png]
Her satır bir şerit: birim/anim. Saldırı satırında düşme, yürüyüşte arkadan görünüş olmamalı."""
import sys, glob, os, pathlib
from PIL import Image, ImageDraw
R=pathlib.Path(__file__).resolve().parents[2]
nat=sys.argv[1]; out=sys.argv[2] if len(sys.argv)>2 else f'/tmp/onizleme_{nat}.png'
fs=sorted(glob.glob(str(R/f'assets/sprites/{nat}/units/*/*.webp')))
ims=[Image.open(f).convert('RGBA') for f in fs]
W=max(i.width for i in ims)+160; S=Image.new('RGBA',(W,128*len(ims)),(90,140,70,255)); d=ImageDraw.Draw(S)
for k,(f,i) in enumerate(zip(fs,ims)):
    d.text((4,128*k+56),'/'.join(f.split('/')[-2:]),fill='white'); S.alpha_composite(i,(160,128*k))
S.convert('RGB').resize((W//2,64*len(ims))).save(out); print(out)
