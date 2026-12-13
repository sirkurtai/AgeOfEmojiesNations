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
# Ana dala göre değişmiş birim sayfaları test sayfasının kendi kopyasından (test/sprites/): manifest yolu ../../test/sprites/...
import subprocess, json
ch=[l for l in subprocess.check_output(['git','diff','--name-only','main','HEAD','--','assets/sprites/']).decode().split() if l.endswith('.webp') and '/south/' not in l and '/ui/' not in l]
if ch:
    m=json.load(open('/tmp/testpage/manifest.json')); rel={c[len('assets/sprites/'):] for c in ch}
    def fix(o):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='file' and v in rel: o[k]='../../test/sprites/'+v
                else: fix(v)
        elif isinstance(o,list):
            for v in o: fix(v)
    fix(m); open('/tmp/testpage/manifest.json','w').write(json.dumps(m,ensure_ascii=False,indent=1))
    for c in ch:
        d='/tmp/testpage/sprites/'+c[len('assets/sprites/'):]; os.makedirs(os.path.dirname(d),exist_ok=True); shutil.copy(c,d)
    print('test kopyası birim sayfaları:',len(ch))
