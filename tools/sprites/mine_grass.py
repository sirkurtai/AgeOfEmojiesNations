"""Taş madeni görsellerinde turuncu-kahverengi toprağı siler (1.98): altta oyunun çimi görünür.
Toprağa düşen gölgeler yarı saydam koyu gölgeye çevrilir. Kullanım: python3 tools/sprites/mine_grass.py <giriş.webp> <çıkış.webp>"""
import sys, numpy as np
from PIL import Image, ImageFilter
import matplotlib.colors as mc
from scipy import ndimage
def run(src,dst):
    im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(float)/255; hsv=mc.rgb_to_hsv(a); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    hs=ndimage.median_filter(h,5); ss=ndimage.median_filter(s,5)
    soil=(hs>0.03)&(hs<0.072)&(ss>0.5)   # tahta (daha sarı, h≈0.077) toprak sayılmaz
    soil=ndimage.binary_closing(ndimage.binary_opening(soil,iterations=1),iterations=2)
    wood=ndimage.binary_dilation((h>0.068)&(h<0.14)&(s>0.45)&(v>0.55),iterations=2)   # tahta: vinç, palet, kazma sapı
    wood=ndimage.binary_opening(wood,iterations=1); wl,wn=ndimage.label(wood); wz=ndimage.sum(wood,wl,range(1,wn+1))
    wood=np.isin(wl,[i for i,z in enumerate(wz,1) if z>250]); soil&=~wood   # küçük turuncu benekler tahta sayılmaz
    rim=np.zeros_like(soil); rim[:5]=rim[-5:]=True; rim[:,:5]=rim[:,-5:]=True; soil|=rim&(h<0.1)&(s>0.4)   # dış kenar şeridi
    lab,n=ndimage.label(soil); B=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    big=[i for i,z in enumerate(ndimage.sum(soil,lab,range(1,n+1)),1) if z>0.02*soil.size]
    soil=np.isin(lab,list(B|set(big)))   # yalnız kenara değen geniş toprak; tahta paletler ve kazma sapı kalır
    edge=np.concatenate([v[:6].ravel(),v[-6:].ravel()]); sv=np.median(edge)
    shade=np.clip((sv-v)/sv*1.8,0,0.55)                       # toprağa düşen gölge
    al=np.where(soil,0,1.0); col=np.asarray(im).astype(float)
    sh=soil&(shade>0.04); al=np.where(sh,shade,al); col[sh]=[25,35,15]
    al=np.asarray(Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(float)/255
    al=np.where(soil&~sh,np.minimum(al,0.0),al)
    out=np.dstack([col.astype(np.uint8),(al*255).astype(np.uint8)])
    Image.fromarray(out,'RGBA').save(dst,quality=90,method=6)
if __name__=='__main__': run(sys.argv[1],sys.argv[2])
