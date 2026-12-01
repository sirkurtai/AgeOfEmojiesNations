from PIL import Image; import numpy as np, pickle
REPO='/home/claude/ageofemojiesnations'
SPR_N=['villager','soldier','archer','cavalry','artillery','eagle','tc','house','house1','house2','blacksmith','techlab','mill','lumber','quarry','barracks','stable','workshop','tower','wall','gate','farm','nursery','mine','tree','berry','stone','i_food','i_wood','mountain','v_wood','v_stone','v_food','temple','priest']
S=192
CIVS=['default','ottoman','english','french','greek','german','spanish','arab','egypt']
src={c:Image.open(f'{REPO}/atlas-{c}.png').convert('RGBA') for c in CIVS}
def cell(c,n): i=SPR_N.index(n); return src[c].crop(((i%6)*S,(i//6)*S,(i%6)*S+S,(i//6)*S+S))
TEMPLE={'default':('greek','techlab'),'english':('greek','techlab'),'french':('greek','techlab'),'german':('greek','techlab'),'spanish':('greek','techlab'),
        'greek':('greek','techlab'),'ottoman':('egypt','techlab'),'arab':('egypt','techlab'),'egypt':('arab','techlab')}
pi=pickle.load(open('priest.pkl','rb'))['priest_idle']
im=Image.fromarray(pi,'RGBA'); im=im.crop(im.getbbox()); s_=max(im.size); sq=Image.new('RGBA',(s_,s_)); sq.paste(im,((s_-im.size[0])//2,s_-im.size[1])); priest=sq.resize((S,S),Image.LANCZOS)
temples={c:cell(*TEMPLE[c]) for c in CIVS}
for c in CIVS:
    at=src[c].copy()
    for n,img in (('temple',temples[c]),('priest',priest)):
        i=SPR_N.index(n); box=((i%6)*S,(i//6)*S)
        at.paste(Image.new('RGBA',(S,S)),box); at.alpha_composite(img,box)
    if c=='default':   # gömülü bayrakları sil: yerine dalgalanan bayrak çizilir
        a=np.array(at)
        for n,(x0,x1,y1) in (('tc',(92,184,43)),('tc',(118,184,56)),('barracks',(58,120,64))):
            i=SPR_N.index(n); ox,oy=(i%6)*S,(i//6)*S; a[oy:oy+y1,ox+x0:ox+x1,3]=0
        at=Image.fromarray(a)
    at.save(f'{REPO}/atlas-{c}.png',optimize=True); at.save(f'{REPO}/atlas-{c}.webp',quality=90,method=6)
# önizleme
o=Image.new('RGBA',(9*130,260),(80,140,70,255))
for k,c in enumerate(CIVS):
    o.alpha_composite(temples[c].resize((128,128)),(k*130,0))
d=Image.open(f'{REPO}/atlas-default.png')
for k,n in enumerate(['tc','barracks','priest']):
    i=SPR_N.index(n); o.alpha_composite(d.crop(((i%6)*S,(i//6)*S,(i%6)*S+S,(i//6)*S+S)).resize((128,128)),(k*130,130))
o.save('atlas_add.png')
