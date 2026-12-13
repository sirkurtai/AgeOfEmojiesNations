# assets/ui_src/<ad>.webp kaynaklarından atlas yapar; sıra index.html'deki UIC listesinden okunur.
import re, subprocess, sys
s=open('index.html').read(); m=re.search(r"const UIC=\[(.*?)\]", s); keys=re.findall(r"'([^']+)'", m.group(1))
subprocess.run([sys.executable,'tools/sprites/ui_icons.py']+[f'{k}=assets/ui_src/{k}.webp' for k in keys],check=True)
