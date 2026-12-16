import sys
from PIL import Image,ImageEnhance
src,out,rows=sys.argv[1],sys.argv[2],sys.argv[3].split(',')
ref=(130,109,263,376);k=172/(ref[3]-ref[1]);X0=120;oy=64-ref[1]*k;CW=CH=240
if len(sys.argv)>4:
    SC=float(sys.argv[4]);base=oy+ref[3]*k;k*=SC;oy=base-ref[3]*k   # boy eşitleme: ayak çizgisi sabit
DIR=[4,3,2,1,0]
nr=len(rows)*5+1;S=Image.new('RGBA',(8*CW,nr*CH),(0,0,0,0))
def cell(p):
    im=Image.open(p).convert('RGBA');w,h=im.size
    im=im.resize((round(w*k),round(h*k)),Image.LANCZOS)
    rgb=im.convert('RGB');a=im.getchannel('A')
    rgb=ImageEnhance.Brightness(rgb).enhance(1.15);rgb=ImageEnhance.Color(rgb).enhance(1.13);rgb=ImageEnhance.Contrast(rgb).enhance(1.05)
    rgb.putalpha(a);return rgb,round(X0-w/2*k),round(oy)
for j,r in enumerate(rows):
    for d,di in enumerate(DIR):
        for f in range(8):
            im,dx,dy=cell(f'{src}/{r}_{di}_{f}.png')
            c=Image.new('RGBA',(CW+400,CH),(0,0,0,0));c.alpha_composite(im.crop((0,max(0,-dy),im.width,min(im.height,CH-dy))),(dx+200,max(0,dy)))
            S.alpha_composite(c.crop((200,0,200+CW,CH)),(f*CW,(j*5+d)*CH))
for f in range(8):
    im,dx,dy=cell(f'{src}/death_2_{f}.png');bb=im.getbbox()
    c=Image.new('RGBA',(CW+400,CH),(0,0,0,0));c.alpha_composite(im.crop((0,max(0,-dy),im.width,im.height)),(dx+200,max(0,dy)))
    bb=c.getbbox()
    if bb:
        sh=0
        if bb[2]>200+CW-4: sh=(200+CW-4)-bb[2]
        if bb[0]+sh<204: sh=204-bb[0]
        c2=Image.new('RGBA',c.size,(0,0,0,0));c2.alpha_composite(c,(sh,0)) if sh>=0 else c2.alpha_composite(c.crop((-sh,0,c.width,c.height)),(0,0));c=c2
    S.alpha_composite(c.crop((200,0,200+CW,CH)),(f*CW,(nr-1)*CH))
S.save(out,'WEBP',quality=88,method=6);print(S.size)
