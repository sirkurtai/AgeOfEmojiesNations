from PIL import Image; import numpy as np
from scipy import ndimage
A=np.array(Image.open('states.png').convert('RGB')).astype(int)
H,W,_=A.shape
mn=A.min(2); sat=A.max(2)-mn
bgc=(mn>=200)&(sat<=28)
lab,n=ndimage.label(bgc)
# kenarla bağlantılı büyük arka plan bölgeleri: alanı 2000'den büyük olanlar arka plan
sz=ndimage.sum(bgc,lab,range(1,n+1))
bg=np.isin(lab,np.where(sz>3000)[0]+1)
fg=~bg
fg[:, :163]=False; fg[:42,:]=False
fg=ndimage.binary_opening(fg,iterations=1)
np.save('fg_states.npy',fg)
Image.fromarray((fg*255).astype(np.uint8)).save('fg_states.png')
lab2,n2=ndimage.label(ndimage.binary_dilation(fg,iterations=2))
objs=ndimage.find_objects(lab2); sz2=ndimage.sum(fg,lab2,range(1,n2+1))
boxes=[(o[1].start,o[0].start,o[1].stop,o[0].stop,int(sz2[i])) for i,o in enumerate(objs) if sz2[i]>150]
print(len(boxes))
boxes.sort(key=lambda b:(b[1]+b[3])/2)
rows=[]
for b in boxes:
    cy=(b[1]+b[3])/2
    if rows and abs(cy-rows[-1][0])<25: rows[-1][1].append(b)
    else: rows.append([cy,[b]])
for cy,r in rows: print(int(cy),len(r))
