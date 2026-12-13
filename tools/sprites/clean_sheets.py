# Birim sayfalarında komşu kareden taşan parçaları (ör. kopuk at kuyruğu) siler:
# karenin sol/sağ kenarına değen, ana gövdeden ayrık ve küçük (ana gövdenin %15'inden az) parçalar.
import json,sys,os,numpy as np
from PIL import Image
from scipy import ndimage as nd
m=json.load(open('assets/sprites/manifest.json')); seen={}
for civ,c in m['civs'].items():
  for k,v in c.get('units',{}).items():
    for a,x in v['anims'].items():
      seen.setdefault(x['file'],x['frameCount'])
      for d,y in (x.get('dirs') or {}).items(): seen.setdefault(y['file'],y.get('frameCount',x['frameCount']))
dry='--dry' in sys.argv
for f,n in seen.items():
  p='assets/sprites/'+f; im=np.array(Image.open(p).convert('RGBA')); fw=im.shape[1]//n; ch=0
  for i in range(n):
    cell=im[:,i*fw:(i+1)*fw]; al=cell[...,3]>40
    lab,k=nd.label(al,structure=np.ones((3,3)))
    if k<2: continue
    sz=nd.sum(al,lab,range(1,k+1)); big=sz.max(); mb=lab==(np.argmax(sz)+1); dist=nd.distance_transform_edt(~mb)
    for j,s in enumerate(sz):
      if s==big or s>big*0.25: continue
      cm=lab==j+1; ys,xs=np.nonzero(cm)
      if (xs.min()<=20 or xs.max()>=fw-21) and dist[cm].min()>4:
        cm=nd.binary_dilation(cm,iterations=3)&~nd.binary_dilation(mb,iterations=2); cell[cm]=0; ch+=1; print(f,i,int(s))
  if ch and not dry:
    Image.fromarray(im).save(p,lossless=True,method=4)
