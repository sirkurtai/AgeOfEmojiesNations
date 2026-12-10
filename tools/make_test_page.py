# GitHub'daki test adresini (/test/) üretir: test/index.html (DEV=true, <base href="../">) ve test/manifest.json.
# Test dalındayken depo kökünden çalıştır: python3 tools/make_test_page.py  -> çıktı: /tmp/testpage/
# Sonra /tmp/testpage içeriği ana dala (main) test/ klasörüne konur; yeni görsel klasörleri de main'e kopyalanır.
# Ana oyunun kullandığı bir dosyanın üzerine yazılacaksa (ör. south/) test sayfası kendi kopyasını kullanmalı.
import os, shutil
s=open('index.html').read()
assert s.count("const DEV=false;")==1 and s.count('<head>')==1 and s.count("fetch('assets/sprites/manifest.json')")==1
s=s.replace("const DEV=false;","const DEV=true;").replace('<head>','<head>\n<base href="../">',1)
s=s.replace("fetch('assets/sprites/manifest.json')","fetch('test/manifest.json')")
os.makedirs('/tmp/testpage',exist_ok=True)
open('/tmp/testpage/index.html','w').write(s); shutil.copy('assets/sprites/manifest.json','/tmp/testpage/manifest.json')
# Düz görünüm kaynak görselleri ana oyunda da aynı adla durduğu için test sayfası kendi kopyasını kullanır (test/south/)
assert s.count("`assets/sprites/ottoman/south/${k}.webp`")==1
s=s.replace("`assets/sprites/ottoman/south/${k}.webp`","`test/south/${k}.webp`")
open('/tmp/testpage/index.html','w').write(s)
import glob; os.makedirs('/tmp/testpage/south',exist_ok=True)
for f in glob.glob('assets/sprites/ottoman/south/*.webp'): shutil.copy(f,'/tmp/testpage/south/')
# Varsayılan milletin düz görünüm binaları da test sayfasının kendi kopyasından (test/south_default/)
s=open('/tmp/testpage/index.html').read(); a="`assets/sprites/default/south/${k}.webp`"
if s.count(a)==1:
    s=s.replace(a,"`test/south_default/${k}.webp`"); open('/tmp/testpage/index.html','w').write(s)
    os.makedirs('/tmp/testpage/south_default',exist_ok=True)
    for f in glob.glob('assets/sprites/default/south/*.webp'): shutil.copy(f,'/tmp/testpage/south_default/')
print('hazır: /tmp/testpage/ (index.html, manifest.json, south/*.webp) -> ana dalda test/ altına kopyala')
