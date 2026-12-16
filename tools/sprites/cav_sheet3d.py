# 3.03: atlı birim sayfası (c3.html kareleri): 360x250 hücre, köylüyle aynı piksel ölçeği
import sys
from PIL import Image,ImageEnhance
src,out=sys.argv[1],sys.argv[2];rows=['idle','walk','attack']
k=172/267;CW,CH=380,256;BASE=CH-12;DIR=[4,3,2,1,0]
a=Image.open(f'{src}/idle_0_0.png').getchannel('A').point(lambda v:255 if v>60 else 0);GY=a.getbbox()[3]   # toynak tabanı
S=Image.new('RGBA',(8*CW,16*CH),(0,0,0,0))
def cell(p):
    im=Image.open(p).convert('RGBA');w,h=im.size;im=im.resize((round(w*k),round(h*k)),Image.LANCZOS)
    rgb=im.convert('RGB');al=im.getchannel('A')
    rgb=ImageEnhance.Brightness(rgb).enhance(1.15);rgb=ImageEnhance.Color(rgb).enhance(1.13);rgb=ImageEnhance.Contrast(rgb).enhance(1.05);rgb.putalpha(al)
    c=Image.new('RGBA',(CW,CH),(0,0,0,0));c.alpha_composite(rgb,(0,0)) if False else None
    dx=round(CW/2-w/2*k);dy=round(BASE-GY*k)
    big=Image.new('RGBA',(CW+800,CH+800),(0,0,0,0));big.alpha_composite(rgb,(dx+400,dy+400));return big.crop((400,400,400+CW,400+CH))
for j,r in enumerate(rows):
    for d,di in enumerate(DIR):
        for f in range(8): S.alpha_composite(cell(f'{src}/{r}_{di}_{f}.png'),(f*CW,(j*5+d)*CH))
for f in range(8): S.alpha_composite(cell(f'{src}/death_2_{f}.png'),(f*CW,15*CH))
S.save(out,'WEBP',quality=88,method=6);print(S.size)
