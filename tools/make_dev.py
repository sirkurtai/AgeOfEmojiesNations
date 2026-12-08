# Sana özel test oyununun index.html'ini üretir: DEV=true (Test modu + düzen düzenleyicisi, ayrı oda öneki)
import sys
s=open('index.html').read(); a="const DEV=false;"
assert s.count(a)==1
open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/devbuild/index.html','w').write(s.replace(a,"const DEV=true;"))
