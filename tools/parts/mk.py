from PIL import Image, ImageDraw; import numpy as np, json, os
from scipy import ndimage
REPO='/home/claude/ageofemojiesnations'; OUT=REPO+'/assets/sprites/default/vehicles'; os.makedirs(OUT,exist_ok=True)
V=np.array(Image.open('veh.png'))
def clean(box,thr=60):
    x0,y0,x1,y1=box; c=V[y0:y1,x0:x1].copy(); m=c[...,3]>thr
    lab,n=ndimage.label(m); sz=ndimage.sum(m,lab,range(1,n+1)); keep=lab==(np.argmax(sz)+1)
    keep=ndimage.binary_dilation(keep,iterations=2)&(c[...,3]>0)
    c[...,3]=np.where(keep,c[...,3],0); return c
BOD={'catapult':(52,15,384,295),'cannon':(447,72,758,289),'ram':(820,67,1149,288),'mill':(1183,19,1506,306)}
# tekerlek ilk kareleri
WB={'catapult':(40,407,124,488),'cannon':(433,413,515,492),'ram':(813,417,889,490)}
# göbek konumları (gövde kırpımına göre) ve arkada mı
HUBS={'catapult':[(132,203,1),(298,207,1),(40,226,0),(206,238,0)],
      'cannon':[(140,150,1),(287,156,1),(42,170,0),(178,183,0)],
      'ram':[(150,165,1),(300,166,1),(24,184,0),(164,195,0)]}
WD={'catapult':94,'cannon':86,'ram':86}
man={}
def wheel_frames(k):
    w=clean(WB[k]); h,wd=w.shape[:2]
    rgb=w[...,:3].astype(float)/255; a=w[...,3]>100
    # yüz dairesi: sağdaki açık renkli disk. Merkez: göbek (en parlak turuncu/en açık bölgenin ortası)
    # yüz dairesini, maskenin sağ kenarına teğet en büyük daire olarak al
    ys,xs=np.where(a); R=(ys.max()-ys.min())/2*0.93; cy=(ys.max()+ys.min())/2; cx=xs.max()-R-1
    frames=[]
    for f in range(8):
        im=Image.fromarray(w,'RGBA')
        face=im.copy(); d=ImageDraw.Draw(face)
        # dönüşü görünür kılan 4 perçin (ahşap halkada)
        for q in range(4):
            ang=np.pi/4+q*np.pi/2; px=cx+np.cos(ang)*R*0.68; py=cy+np.sin(ang)*R*0.68; rr=max(2.5,R*0.11)
            col=(70,70,78,255) if k!='ram' else (120,72,30,255)
            d.ellipse([px-rr,py-rr,px+rr,py+rr],fill=col); d.ellipse([px-rr*0.45-rr*0.25,py-rr*0.45-rr*0.25,px-rr*0.25+rr*0.2,py-rr*0.25+rr*0.2],fill=(200,200,205,255) if k!='ram' else (230,160,80,255))
        # tahta/metal bağlantı çizgisi
        for q in range(4):
            ang=q*np.pi/2; d.line([cx+np.cos(ang)*R*0.42,cy+np.sin(ang)*R*0.42,cx+np.cos(ang)*R*0.9,cy+np.sin(ang)*R*0.9],fill=(60,40,25,200) if k!='ram' else (70,70,75,220),width=max(1,int(R*0.07)))
        rot=face.rotate(-f*11.25,resample=Image.BICUBIC,center=(cx,cy))
        mask=Image.new('L',im.size,0); ImageDraw.Draw(mask).ellipse([cx-R,cy-R,cx+R,cy+R],fill=255)
        out=im.copy(); out.paste(rot,(0,0),mask)
        frames.append(out)
    return frames,(cx,cy),R
prev=Image.new('RGBA',(1400,700),(80,140,70,255)); px_=0
for k in ['catapult','cannon','ram']:
    body=Image.fromarray(clean(BOD[k]),'RGBA')
    fr,(hx,hy),R=wheel_frames(k)
    s=WD[k]/fr[0].size[1]
    fr=[f.resize((int(f.size[0]*s),int(f.size[1]*s)),Image.LANCZOS) for f in fr]
    hx*=s; hy*=s
    fw,fh=fr[0].size
    # birleşik tuval sınırları
    xs=[0,body.size[0]]; ys=[0,body.size[1]]
    for (x,y,b) in HUBS[k]: xs+= [x-hx,x-hx+fw]; ys+=[y-hy,y-hy+fh]
    X0,Y0,X1,Y1=int(min(xs))-2,int(min(ys))-2,int(max(xs))+2,int(max(ys))+2
    W_,H_=X1-X0,Y1-Y0
    canvas=Image.new('RGBA',(W_,H_)); canvas.alpha_composite(body,(-X0,-Y0)); body2=canvas
    body2.save(f'{OUT}/{k}_body.png'); body2.save(f'{OUT}/{k}_body.webp',quality=90,method=6)
    sh=Image.new('RGBA',(fw*8,fh))
    for i,f in enumerate(fr): sh.alpha_composite(f,(i*fw,0))
    sh.save(f'{OUT}/{k}_wheel.png'); sh.save(f'{OUT}/{k}_wheel.webp',quality=90,method=6)
    man[k]=dict(body=f'default/vehicles/{k}_body.webp',wheel=f'default/vehicles/{k}_wheel.webp',w=W_,h=H_,
       wheelW=fw,wheelH=fh,hubX=round(hx,1),hubY=round(hy,1),radius=round(R*s,1),frames=8,step=11.25,
       hubs=[[round(x-X0,1),round(y-Y0,1),b] for (x,y,b) in HUBS[k]])
    # önizleme: 3 kare
    for j in range(3):
        c=Image.new('RGBA',(W_,H_))
        for (x,y,b) in HUBS[k]:
            if b: c.alpha_composite(fr[j*3],(int(x-X0-hx),int(y-Y0-hy)))
        c.alpha_composite(body2)
        for (x,y,b) in HUBS[k]:
            if not b: c.alpha_composite(fr[j*3],(int(x-X0-hx),int(y-Y0-hy)))
        prev.alpha_composite(c.resize((W_*2//3,H_*2//3)),(j*240,['catapult','cannon','ram'].index(k)*220))
# değirmen
mill=Image.fromarray(clean(BOD['mill']),'RGBA')
P=clean((1173,389,1257,483))
ys,xs=np.where(P[...,3]>100); prop=Image.fromarray(P,'RGBA')
# göbek: gri metal (düşük doygunluk) piksellerin merkezi
rgb=P[...,:3].astype(int); g=(P[...,3]>200)&((rgb.max(2)-rgb.min(2))<25)&(rgb.mean(2)<170)
gy,gx=np.where(g); hx,hy=gx.mean(),gy.mean()
S=175/max(prop.size); prop=prop.resize((int(prop.size[0]*S),int(prop.size[1]*S)),Image.LANCZOS); hx*=S; hy*=S
prop.save(f'{OUT}/mill_prop.png'); prop.save(f'{OUT}/mill_prop.webp',quality=90,method=6)
mill.save(f'{OUT}/mill_body.png')
man['mill']=dict(prop='default/vehicles/mill_prop.webp',pw=prop.size[0],ph=prop.size[1],hubX=round(hx,1),hubY=round(hy,1),bodyW=mill.size[0],bodyH=mill.size[1],hub=[255,52])
c=mill.copy(); c.alpha_composite(prop.rotate(20,center=(hx,hy)),(int(255-hx),int(52-hy))); prev.alpha_composite(c.resize((c.size[0]*2//3,c.size[1]*2//3)),(760,0))
prev.save('prev.png'); json.dump(man,open('veh.json','w'),indent=1)
print(json.dumps(man)[:800])
