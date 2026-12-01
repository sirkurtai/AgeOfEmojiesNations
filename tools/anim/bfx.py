from PIL import Image, ImageDraw; import numpy as np, json
from scipy import ndimage
SPR_N=['villager','soldier','archer','cavalry','artillery','eagle','tc','house','house1','house2','blacksmith','techlab','mill','lumber','quarry','barracks','stable','workshop','tower','wall','gate','farm','nursery','mine','tree','berry','stone','i_food','i_wood','mountain']
CIVS=['default','ottoman','english','french','greek','german','spanish','arab','egypt']
KINDS=['tc','house','house1','house2','blacksmith','workshop','techlab','mill','lumber','barracks','stable']
out={}; prev=Image.new('RGBA',(len(KINDS)*100,len(CIVS)*100),(70,120,60,255)); d=ImageDraw.Draw(prev)
for ci,c in enumerate(CIVS):
    at=np.array(Image.open(f'/home/claude/ageofemojiesnations/atlas-{c}.png')).astype(float)/255
    out[c]={}
    for ki,k in enumerate(KINDS):
        i=SPR_N.index(k); s=at[(i//6)*192:(i//6)*192+192,(i%6)*192:(i%6)*192+192]
        rgb=s[...,:3]; a=s[...,3]>0.4; mx=rgb.max(2); mn=rgb.min(2); sat=(mx-mn)/(mx+1e-6)
        r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]; dd=mx-mn+1e-6
        hue=np.where(mx==r,((g-b)/dd)%6,np.where(mx==g,(b-r)/dd+2,(r-g)/dd+4))*60
        ent={}
        sm=a&(sat<0.10)&(mx>0.62)&(mx<0.97); sm[int(192*0.42):]=False
        lab,n=ndimage.label(sm)
        if n:
            sz=ndimage.sum(sm,lab,range(1,n+1)); j=np.argmax(sz)
            if sz[j]>=70:
                ys,xs=np.where(lab==j+1); ent['smoke']=[round(float(np.median(xs[ys>ys.max()-6]))/192,3),round(float(ys.max())/192,3)]
        fi=a&(hue>15)&(hue<52)&(sat>0.55)&(mx>0.93)
        lab,n=ndimage.label(fi)
        if n and k in ('blacksmith','workshop'):
            sz=ndimage.sum(fi,lab,range(1,n+1)); j=np.argmax(sz)
            if sz[j]>=40: ys,xs=np.where(lab==j+1); ent['fire']=[round(float(xs.mean())/192,3),round(float(ys.mean())/192,3)]
        if ent: out[c][k]=ent
        im=Image.fromarray((s*255).astype(np.uint8),'RGBA').resize((96,96)); prev.alpha_composite(im,(ki*100,ci*100))
        for key,col in (('smoke',(0,200,255,255)),('fire',(255,0,0,255))):
            if key in ent: x,y=ent[key]; d.ellipse([ki*100+x*96-4,ci*100+y*96-4,ki*100+x*96+4,ci*100+y*96+4],outline=col,width=2)
prev.save('bfx.png'); json.dump(out,open('bfx.json','w'))
print(json.dumps(out)[:1500])
