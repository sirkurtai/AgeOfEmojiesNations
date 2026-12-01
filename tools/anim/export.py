import pickle, json, os, numpy as np
from PIL import Image
st=pickle.load(open('stats.pkl','rb'))
OUT='/home/claude/ageofemojiesnations/assets/sprites'
CIV='default'
atl=np.array(Image.open('/home/claude/ageofemojiesnations/atlas-default.png'))
SPR_N=['villager','soldier','archer','cavalry','artillery','eagle','tc','house','house1','house2','blacksmith','techlab','mill','lumber','quarry','barracks','stable','workshop','tower','wall','gate','farm','nursery','mine','tree','berry','stone','i_food','i_wood','mountain','v_wood','v_stone','v_food']
def hfrac(n):
    i=SPR_N.index(n); a=atl[(i//6)*192:(i//6)*192+192,(i%6)*192:(i%6)*192+192,3]>100; ys=np.where(a.any(1))[0]; return (ys.max()-ys.min()+1)/192
# karakter → oyun birimi ve animasyonlar. frames: kullanılan kare indisleri
UNIT={'builder':'villager','lumberjack':'v_wood','miner':'v_stone','farmer':'v_food','swordsman':'soldier','archer':'archer','cavalry':'cavalry','scout':'eagle','catapult':'artillery','spearman':None,'priest':None,'ram':None}
ACT={  # ana hareket sayfası: hangi durum(lar)a, hangi karelerle, olay karesi
 'builder':   dict(state='work',  frames=list(range(8)),fps=8, event=5),
 'lumberjack':dict(state='work',  frames=list(range(8)),fps=8, event=4),
 'miner':     dict(state='work',  frames=list(range(8)),fps=8, event=3),
 'farmer':    dict(state='work',  frames=list(range(7)),fps=8, event=4, note='8. kare hatalı (çiftçinin elinde çekiç var), kullanılmadı'),
 'swordsman': dict(state='attack',frames=list(range(8)),fps=10,event=4),
 'archer':    dict(state='attack',frames=list(range(8)),fps=10,event=4),
 'spearman':  dict(state='attack',frames=list(range(8)),fps=10,event=5),
 'cavalry':   dict(state='run',   frames=list(range(8)),fps=12,event=None),
 'scout':     dict(state='idle',  frames=list(range(8)),fps=6, event=None),
 'priest':    dict(state='work',  frames=list(range(8)),fps=6, event=None),
 'catapult':  dict(state='attack',frames=list(range(8)),fps=10,event=6),
 'ram':       dict(state='walk',  frames=list(range(8)),fps=10,event=None),
}
man={'version':1,'civs':{CIV:{'tint':'blue','units':{}}},'notes':[]}
for ch,s in st.items():
    d=os.path.join(OUT,CIV,ch); os.makedirs(d,exist_ok=True)
    fw,fh=s['fw'],128
    def sheet(name,idx,fps,loop,event,proc=None,state=None):
        im=Image.new('RGBA',(fw*len(idx),fh))
        for k,i in enumerate(idx): im.alpha_composite(s['frames'][i],(k*fw,0))
        im.save(os.path.join(d,name+'.png'),optimize=True)
        e=dict(file=f'{CIV}/{ch}/{name}.png',frameWidth=fw,frameHeight=fh,frameCount=len(idx),fps=fps,loop=loop,
               anchorX=s['anchorX'],anchorY=s['anchorY'],direction='E',eventFrames=([event] if event is not None else []))
        if proc: e['proc']=proc
        return e
    A=ACT[ch]; anims={}
    anims['idle']=sheet('idle',[0],4,True,None,proc='breathe')
    a=sheet(A['state'] if A['state']!='idle' else 'look',A['frames'],A['fps'],A['state'] not in ('attack',),A['event'])
    if A['state']=='idle': anims['idle']=a
    elif A['state']=='run': anims['run']=a; anims['walk']=dict(a,fps=8)
    elif A['state']=='walk': anims['walk']=a; anims['run']=dict(a,fps=12)
    else: anims[A['state']]=a
    if 'walk' not in anims: anims['walk']=dict(anims['idle'] if A['state']!='idle' else sheet('walk',[0],8,True,None),fps=8,proc='bob'); anims['walk']['file']=f'{CIV}/{ch}/idle.png' if A['state']!='idle' else anims['walk']['file']
    if A['state']=='work':
        for k in ('gather','build','repair'): anims[k]=dict(anims['work'])
        anims['attack']=dict(anims['work'],fps=10,loop=False)
    if 'attack' not in anims: anims['attack']=dict(anims.get('run',anims['idle']),fps=10,loop=False,proc='lunge',eventFrames=[])
    anims['death']=dict(anims['idle'],fps=8,loop=False,proc='fall',frameCount=1)
    u=UNIT[ch]
    man['civs'][CIV]['units'][ch]=dict(unit=u,refHeight=s['refHeight'],staticHeight=round(hfrac(u),4) if u else None,anims=anims)
    if A.get('note'): man['notes'].append(ch+': '+A['note'])
man['fps']={'idle':4,'walk':8,'run':12,'attack':10,'work':8,'death':8,'wheel':10,'wing':12}
json.dump(man,open(os.path.join(OUT,'manifest.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(man['civs'][CIV]['units']['archer'],ensure_ascii=False)[:600])
