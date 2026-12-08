"""Millet birim sayfalarını (ChatGPT çıktısı) oyuna bağlar.
Kullanım: python3 tools/sprites/build.py plan.json [yükleme_klasörü]
plan.json: {"english":{"soldier":["<A dosya kimliği>","<B dosya kimliği>",null]}, ...}
  dosya = <klasör>/<kimlik>-image.png ; A = 8x4 (bekleme, yürüyüş, iş/saldırı/koşu, ölüm, doğuya bakar),
  B = 5x4 yürüyüş (K, KD, GD, G). Üçüncü alan düzeltme: null | "noattack" | "archer_mixed:5".
Mısır için 'egyptian' yaz: dosyalar assets/sprites/egyptian/ altına, manifest kaydı oyundaki 'egypt' anahtarına gider.
"""
import sys, json, os, numpy as np
from PIL import Image, ImageFilter
from slice import slice_sheet
import pathlib
R=str(pathlib.Path(__file__).resolve().parents[2])+'/'
man=json.load(open(R+'assets/sprites/manifest.json'))
DEF=man['civs']['default']['units']
REF={'villager':'builder','soldier':'swordsman','archer':'archer','cavalry':'cavalry'}
FH,AY=128,121
def frames_of(path):
    im,fg,d,res=slice_sheet(path)
    a=np.asarray(im.convert('RGBA')).copy(); m=Image.fromarray((fg*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    a[:,:,3]=np.minimum(np.asarray(m),255)
    I=Image.fromarray(a)
    return [[I.crop(b) for b in row] for row in res]
def strip(frs,scale,fade=False):
    fr2=[f.resize((max(1,round(f.width*scale)),max(1,round(f.height*scale))),Image.LANCZOS) for f in frs]
    fw=max(f.width for f in fr2)+6
    S=Image.new('RGBA',(fw*len(fr2),FH),(0,0,0,0))
    for i,f in enumerate(fr2):
        if fade and i>=len(fr2)-2:
            al=f.split()[3].point(lambda v:int(v*(0.55 if i==len(fr2)-2 else 0.25))); f.putalpha(al)
        S.alpha_composite(f,(i*fw+(fw-f.width)//2, max(0,AY-f.height)))
    return S,fw
def anim(file,fw,n,base,direction='E'):
    o={k:base[k] for k in ('fps','loop','eventFrames') if k in base}
    o.update(file=file,frameWidth=fw,frameHeight=FH,frameCount=n,anchorX=fw//2,anchorY=AY,direction=direction,refHeight=base.get('refHeight',120))
    return o
def build(nat,unit,pathA,pathB,fix=None):
    A=frames_of(pathA); B=frames_of(pathB); d=DEF[REF[unit]]['anims']
    idle,walk,act,death=A[0],A[1],A[2],A[3]
    if fix=='noattack': death=A[2]; act=A[0]
    if fix and fix.startswith('archer_mixed'):
        k=int(fix.split(':')[1]) if ':' in fix else 3; act=A[2][:k]; death=A[2][k:]
    if fix=='noattack2': death=A[2]; act=A[0]
    def trim(r):
        if len(r)<=8: return r
        keep=sorted(sorted(range(len(r)),key=lambda i:-r[i].width*r[i].height)[:8]); return [r[i] for i in keep]
    idle,walk,act,death=map(trim,(idle,walk,act,death))
    print('  rows',[len(r) for r in A],[len(r) for r in B])
    tgt=d['idle'].get('refHeight',120)*0.92
    h=np.median([f.height for f in idle]); sc=tgt/h
    out=f'assets/sprites/{nat}/units/{unit}/'; os.makedirs(R+out,exist_ok=True)
    U={'unit':unit,'refHeight':d['idle'].get('refHeight',120),'staticHeight':1.0,'anims':{}}
    def save(name,frs,base,direction='E',fade=False):
        S,fw=strip(frs,sc,fade); S.save(R+out+name+'.webp',quality=88,method=6); return anim(out[len('assets/sprites/'):]+name+'.webp',fw,len(frs),base,direction)
    actname='work' if unit=='villager' else ('run' if unit=='cavalry' else 'attack')
    U['anims']['idle']=save('idle',idle,d['idle'])
    U['anims']['walk']=save('walk',walk,d['walk'])
    U['anims']['walk']['dirs']={dn:save('walk_'+dn,B[i],d['walk']['dirs'][dn] if 'dirs' in d['walk'] and dn in d['walk']['dirs'] else d['walk'],dn) for i,dn in enumerate(['N','NE','SE','S'])}
    U['anims'][actname]=save(actname,act,d[actname] if actname in d else d['idle'])
    U['anims']['death']=save('death',death,d['death'] if 'death' in d else d['idle'],fade=True); U['anims']['death']['loop']=False
    if unit=='villager':
        for k in ('gather','build','repair','attack'): U['anims'][k]=U['anims']['work']
    if unit=='cavalry': U['anims']['attack']=U['anims']['run']
    return U
if __name__=='__main__':
    U=(sys.argv[2] if len(sys.argv)>2 else '/mnt/user-data/uploads').rstrip('/')+'/'
    J=json.load(open(sys.argv[1]))
    for nat,units in J.items():
        civ={'egyptian':'egypt'}.get(nat,nat)
        C=man['civs'].setdefault(civ,{'units':{}}); C.setdefault('units',{})
        for unit,(a,b,fix) in units.items():
            u=build(nat,unit,U+a+'-image.png',U+b+'-image.png',fix)
            for sn in ([unit,'v_wood','v_stone','v_food'] if unit=='villager' else [unit]):
                uu=dict(u); uu['unit']=sn; C['units'][civ+'_'+sn]=uu
            print(nat,unit,{k:v['frameCount'] for k,v in u['anims'].items()})
    json.dump(man,open(R+'assets/sprites/manifest.json','w'),ensure_ascii=False,indent=1)
