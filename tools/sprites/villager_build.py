# Bir milletin köylü sayfasını kurar: python3 tools/sprites/villager_build.py <millet> [yürüme yoksa: idle]
# Kaynaklar assets/unit_src/<millet>/villager_1..10.png (1 durma, 2 yürüme, 3-5 toplama, 6 inşaat, 7-9 yük, 10 ölüm)
import sys, subprocess, os
nat=sys.argv[1]; D=f'assets/unit_src/{nat}'; W=f'{D}/villager_2.png'
if len(sys.argv)>2 and sys.argv[2]=='idle': W=f'{D}/villager_1.png'
rows=[0,5,10,15,20,25,30,35,40]
args=[f'{r}:{D}/villager_{i+1}.png' if i!=1 else f'5:{W}' for i,r in enumerate(rows)]+[f'45:{D}/villager_10.png:1']
os.makedirs(f'assets/sprites/{nat}/extra',exist_ok=True)
subprocess.run([sys.executable,'tools/sprites/unit_sheet.py',f'assets/sprites/{nat}/extra/villager.webp','assets/sprites/ottoman/extra/villager.webp','100','120']+args,check=True)
