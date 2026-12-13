# Bir milletin asker sayfasını kurar: python3 tools/sprites/soldier_build.py <millet> [birim=soldier]
# Kaynaklar assets/unit_src/<millet>/<birim>_1..4.png (1 durma, 2 yürüme, 3 saldırı: 5x8; 4 ölüm: 1x8)
# Çıktı assets/sprites/<millet>/extra/<birim>.webp, 100x120 kare, satırlar: durma 0-4, yürüme 5-9, saldırı 10-14, ölüm 15
import sys, subprocess, os, tempfile
from PIL import Image
nat=sys.argv[1]; u=sys.argv[2] if len(sys.argv)>2 else 'soldier'; D=f'assets/unit_src/{nat}'
tmp=tempfile.mktemp(suffix='.webp')
subprocess.run([sys.executable,'tools/sprites/unit_sheet.py',tmp,'assets/sprites/ottoman/extra/villager.webp','100','120',
  f'0:{D}/{u}_1.png',f'5:{D}/{u}_2.png',f'10:{D}/{u}_3.png',f'45:{D}/{u}_4.png:1'],check=True)
T=Image.open(tmp); O=Image.new('RGBA',(800,16*120))
O.paste(T.crop((0,0,800,15*120)),(0,0)); O.paste(T.crop((0,45*120,800,46*120)),(0,15*120))
os.makedirs(f'assets/sprites/{nat}/extra',exist_ok=True); O.save(f'assets/sprites/{nat}/extra/{u}.webp',quality=92); os.remove(tmp)
print('tamam',f'assets/sprites/{nat}/extra/{u}.webp')
