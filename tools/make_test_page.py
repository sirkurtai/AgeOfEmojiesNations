# GitHub'daki test adresini (/test/) üretir: test/index.html (DEV=true, <base href="../">) ve test/manifest.json.
# Test dalındayken depo kökünden çalıştır: python3 tools/make_test_page.py  -> çıktı: /tmp/testpage/
# Sonra bu iki dosya ana dala (main) test/ klasörüne konur; yeni görsel klasörleri de main'e kopyalanır.
import os, shutil
s=open('index.html').read()
assert s.count("const DEV=false;")==1 and s.count('<head>')==1 and s.count("fetch('assets/sprites/manifest.json')")==1
s=s.replace("const DEV=false;","const DEV=true;").replace('<head>','<head>\n<base href="../">',1)
s=s.replace("fetch('assets/sprites/manifest.json')","fetch('test/manifest.json')")
os.makedirs('/tmp/testpage',exist_ok=True)
open('/tmp/testpage/index.html','w').write(s); shutil.copy('assets/sprites/manifest.json','/tmp/testpage/manifest.json')
print('hazır: /tmp/testpage/index.html, /tmp/testpage/manifest.json')
