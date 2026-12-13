# Birim sayfalarını (manifest.json'daki "file" yolları) millet başına tek pakete toplar: assets/sprites/<millet>/unitpack.webp
# Konumları manifest.json "packs" alanına yazar: {dosya: [paket, x, y, w, h]}. Oyun (sheetImg) paketten keser.
# Amaç: dosya sayısını azaltmak (Claude test sayfası 512 dosya sınırı). Kaynak sayfalar depoda kalır.
# Kullanım: python3 tools/sprites/pack_units.py
import json, os
from PIL import Image
R='assets/sprites/'; M=R+'manifest.json'
m=json.load(open(M))
files=set()
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='file' and isinstance(v,str) and v.endswith('.webp') and not v.startswith('../'): files.add(v)
            else: walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(m['civs'])
groups={}
for f in sorted(files):
    if os.path.exists(R+f): groups.setdefault(f.split('/')[0] if f.split('/')[0]!='default' else '/'.join(f.split('/')[:2]),[]).append(f)   # varsayılan millet büyük: birim başına paket
packs={}; WMAX=2048
for g,fs in groups.items():
    ims={f:Image.open(R+f).convert('RGBA') for f in fs}
    order=sorted(fs,key=lambda f:-ims[f].height)
    x=y=rowh=0; pos={}; W=0
    for f in order:
        w,h=ims[f].size
        if x+w>WMAX and x>0: y+=rowh+2; x=0; rowh=0
        pos[f]=(x,y); x+=w+2; rowh=max(rowh,h); W=max(W,x)
    H=y+rowh
    P=Image.new('RGBA',(W,H),(0,0,0,0))
    for f,(px,py) in pos.items(): P.paste(ims[f],(px,py))
    pf=f'{g}/unitpack.webp'; P.save(R+pf,quality=92,method=4)
    for f,(px,py) in pos.items(): packs[f]=[pf,px,py,*ims[f].size]
    print(g,len(fs),'dosya ->',pf,P.size,os.path.getsize(R+pf)//1024,'KB')
m['packs']=packs
json.dump(m,open(M,'w'),ensure_ascii=False,indent=1)
print('toplam',len(packs),'sayfa paketlendi')
