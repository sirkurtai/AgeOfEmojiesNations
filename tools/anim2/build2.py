from PIL import Image; import numpy as np, pickle, json, os
from scipy import ndimage
from common import *
REPO='/home/claude/ageofemojiesnations'; OUT=REPO+'/assets/sprites'
man=json.load(open(OUT+'/manifest.json'))
st=pickle.load(open('states.pkl','rb')); dr=pickle.load(open('dirs.pkl','rb'))
atl=np.array(Image.open(REPO+'/atlas-default.png'))
SPR_N=['villager','soldier','archer','cavalry','artillery','eagle','tc','house','house1','house2','blacksmith','techlab','mill','lumber','quarry','barracks','stable','workshop','tower','wall','gate','farm','nursery','mine','tree','berry','stone','i_food','i_wood','mountain','v_wood','v_stone','v_food','temple','priest']
CIV='default'; U=man['civs'][CIV]['units']
def save(ch,name,frames,fw,ax,ay,refH,fps,loop,event=None,civ=CIV):
    d=os.path.join(OUT,civ,ch); os.makedirs(d,exist_ok=True)
    im=Image.new('RGBA',(fw*len(frames),FH))
    for k,f in enumerate(frames): im.alpha_composite(f,(k*fw,0))
    im.save(os.path.join(d,name+'.png'),optimize=True)
    return dict(file=f'{civ}/{ch}/{name}.png',frameWidth=fw,frameHeight=FH,frameCount=len(frames),fps=fps,loop=loop,anchorX=ax,anchorY=ay,direction='E',eventFrames=[event] if event is not None else [],refHeight=refH)
# eski sayfalara kendi boy bilgisini ekle
for ch,u in U.items():
    for a in u['anims'].values(): a.setdefault('refHeight',u['refHeight'])
GOODDIR={'catapult':['S','N'],'ram':['S']}
for ch in st:
    if ch in ('gallop','rolling'): continue
    A=U[ch]['anims']
    fr,fw,ax,ay,rh=strip(st[ch]['idle']); A['idle']=save(ch,'idle',fr,fw,ax,ay,rh,4,True)
    fr,fw,ax,ay,rh=strip(st[ch]['walk']); A['walk']=save(ch,'walk',fr,fw,ax,ay,rh,8,True)
    fr,fw,ax,ay,rh=strip(st[ch]['death'],fade=(5,3)); A['death']=save(ch,'death',fr,fw,ax,ay,rh,8,False)
    dirs={}
    for dn in ['N','S','NE','NW','SE','SW']:
        if ch in GOODDIR and dn not in GOODDIR[ch]: continue
        fr,fw,ax,ay,rh=strip(dr[ch][dn]); e=save(ch,'walk_'+dn,fr,fw,ax,ay,rh,8,True); e['direction']=dn; dirs[dn]=e
    A['walk']['dirs']=dirs
    for k in ('gather','build','repair'):
        if k in A and 'work' in A: A[k]=dict(A['work'])
# süvari dörtnal, koçbaşı yuvarlanma
fr,fw,ax,ay,rh=strip(st['gallop']); U['cavalry']['anims']['run']=save('cavalry','run',fr,fw,ax,ay,rh,12,True)
U['cavalry']['anims']['run']['dirs']=U['cavalry']['anims']['walk']['dirs']
fr,fw,ax,ay,rh=strip(st['rolling']); U['ram']['anims']['walk']=dict(save('ram','walk',fr,fw,ax,ay,rh,10,True),dirs=U['ram']['anims']['walk'].get('dirs',{}))
# yeni okçu atış kareleri (olay: 5. kare)
A0=np.array(Image.open('archer.png'))
a=A0[...,3]>60
red=(A0[...,0]>150)&(A0[...,1]<80)&(A0[...,2]<90); a&=~red
lab,n=ndimage.label(a); sz=ndimage.sum(a,lab,range(1,n+1)); objs=ndimage.find_objects(lab)
big=sorted([i for i in range(n) if sz[i]>20000],key=lambda i:objs[i][1].start)
frames=[]
for i in big:
    o=objs[i]; m=(lab==i+1)[o]; m=ndimage.binary_dilation(m,iterations=2)
    c=A0[o].copy(); c[...,3]=np.where(m,c[...,3],0); c[...,3]=np.where(red[o],0,c[...,3]); frames.append(c)
fr,fw,ax,ay,rh=strip(frames); U['archer']['anims']['attack']=save('archer','attack',fr,fw,ax,ay,rh,10,False,event=4)
print('okçu atış kareleri',len(frames))
# rahip: oyun birimi
U['priest']['unit']='priest'
# durağan görsel boyu: rahip için bekleme karesinden
def hfrac_img(im):
    a=np.array(im)[...,3]>100; ys=np.where(a.any(1))[0]; return (ys.max()-ys.min()+1)/im.size[1]
# --- kartal (tüm milletler, varsayılan hariç: orada gözcü) ---
P=np.array(Image.open('parts.png'))
def row(y0,y1,minsz,xmin=170):
    a=P[...,3]>60; a[:, :xmin]=False; a[:y0]=False; a[y1:]=False
    lab,n=ndimage.label(a); sz=ndimage.sum(a,lab,range(1,n+1)); objs=ndimage.find_objects(lab)
    ids=sorted([i for i in range(n) if sz[i]>minsz],key=lambda i:objs[i][1].start); res=[]
    for i in ids:
        o=objs[i]; m=ndimage.binary_dilation((lab==i+1)[o],iterations=2); c=P[o].copy(); c[...,3]=np.where(m,c[...,3],0); res.append((o,c))
    return res
def center_strip(items,size=128):
    # ağırlık merkezine göre hizala (uçan kuş)
    S=max(max(c.shape[:2]) for o,c in items)+8
    fr=[]
    for o,c in items:
        cy,cx=ndimage.center_of_mass(c[...,3]>100); g=Image.new('RGBA',(S*2,S*2))
        g.alpha_composite(Image.fromarray(c),(int(S-cx),int(S-cy))); fr.append(g)
    st_=np.stack([np.array(f) for f in fr]); al=st_[...,3].max(0)>20; ys,xs=np.where(al)
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; sc=(size-4)/max(x1-x0,y1-y0)
    out=[f.crop((x0,y0,x1,y1)).resize((int((x1-x0)*sc),int((y1-y0)*sc)),Image.LANCZOS) for f in fr]
    W_=max(f.size[0] for f in out); H_=max(f.size[1] for f in out); res=[]
    for f in out: g=Image.new('RGBA',(W_,H_)); g.alpha_composite(f,((W_-f.size[0])//2,(H_-f.size[1])//2)); res.append(g)
    return res,W_,H_,int((S-x0)*sc),int((S-y0)*sc)
flap=row(640,790,3000); glide=row(830,935,3000)
print('kartal',len(flap),len(glide))
def save2(civ,ch,name,frames,fps,loop,ax,ay):
    d=os.path.join(OUT,civ,ch); os.makedirs(d,exist_ok=True); fw,fh=frames[0].size
    im=Image.new('RGBA',(fw*len(frames),fh))
    for k,f in enumerate(frames): im.alpha_composite(f,(k*fw,0))
    im.save(os.path.join(d,name+'.png'),optimize=True)
    return dict(file=f'{civ}/{ch}/{name}.png',frameWidth=fw,frameHeight=fh,frameCount=len(frames),fps=fps,loop=loop,anchorX=ax,anchorY=ay,direction='E',eventFrames=[])
fl,fw,fh,ax,ay=center_strip(flap); gl,gw,gh,gx,gy=center_strip(glide)
# kartalın gövde boyu = karenin yüksekliğinin bir kısmı; durağan kartalla aynı genişlikte çizilsin diye refHeight
man['civs']['*']={'tint':None,'units':{'eagle':{'unit':'eagle','refHeight':fh,'staticHeight':0.75,'anims':{
  'walk':dict(save2('shared','eagle','flap',fl,12,True,ax,ay),refHeight=fh),
  'idle':dict(save2('shared','eagle','glide',gl,8,True,gx,gy),refHeight=gh)}}}}
# bayrak (varsayılan milletin binalarında dalgalanır)
flag=row(80,225,3000)
ff=[]; W_=max(c.shape[1] for o,c in flag); H_=max(c.shape[0] for o,c in flag)
for o,c in flag:   # direk sol-alt köşeye hizalı
    g=Image.new('RGBA',(W_,H_)); g.alpha_composite(Image.fromarray(c),(0,H_-c.shape[0])); ff.append(g)
d=os.path.join(OUT,'shared','fx'); os.makedirs(d,exist_ok=True)
im=Image.new('RGBA',(W_*len(ff),H_))
for k,f in enumerate(ff): im.alpha_composite(f,(k*W_,0))
im.save(d+'/flag.png',optimize=True)
# direk dibi: en soldaki koyu sütunun altı
a0=np.array(ff[0])[...,3]>100; xs=np.where(a0.any(0))[0]; px=xs.min()
colm=a0[:,px:px+14].any(1); pys=np.where(colm)[0]
man['fx']={'flag':dict(file='shared/fx/flag.png',frameWidth=W_,frameHeight=H_,frameCount=len(ff),fps=8,loop=True,poleX=int(px+7),poleBottom=int(pys.max()),poleTop=int(pys.min()),tint='blue')}
print('bayrak',len(ff),man['fx']['flag'])
json.dump(man,open(OUT+'/manifest.json','w'),ensure_ascii=False,indent=1)
pickle.dump({'priest_idle':st['priest']['idle'][0]},open('priest.pkl','wb'))
