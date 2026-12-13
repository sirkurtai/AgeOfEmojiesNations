# Bir sırada yan yana binalar olan ChatGPT resmini keser ve oyuna hazırlar:
#   python3 tools/sprites/building_sheet.py <millet> <resim> ad1 ad2 ...   (soldan sağa)
# Her bina south_buildings.py ile arka plandan ayrılır, assets/south_src/<millet>/<ad>.webp olur; sonra pack_south.py çalışır.
import sys, os, numpy as np, tempfile
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, os.path.dirname(__file__)); import south_buildings as SB
from pathlib import Path
nat, f, names = sys.argv[1], sys.argv[2], sys.argv[3:]
im = np.array(Image.open(f).convert('RGB'))
m = im.min(2) < 238; m = nd.binary_closing(m, iterations=6); m = nd.binary_fill_holes(m)
lab, k = nd.label(m); sl = nd.find_objects(lab); sz = nd.sum(m, lab, range(1, k+1))
bx = sorted([s for s, z in zip(sl, sz) if z > max(sz)*0.15], key=lambda s: s[1].start)
if len(bx) != len(names): sys.exit(f'HATA: {len(bx)} bina bulundu, {len(names)} ad verildi')
out = SB.R/f"assets/south_src/{nat}"; out.mkdir(parents=True, exist_ok=True)
tmp = tempfile.mkdtemp()
for n, s in zip(names, bx):
    y0, y1, x0, x1 = s[0].start, s[0].stop, s[1].start, s[1].stop
    p = f'{tmp}/{n}.png'; Image.fromarray(im[max(0,y0-8):y1+8, max(0,x0-8):x1+8]).save(p)
    print(n.ljust(9), x1-x0, 'px →', *SB.cut(p, n, out))
import subprocess; subprocess.run([sys.executable, str(SB.R/'tools/sprites/pack_south.py')], check=True)
