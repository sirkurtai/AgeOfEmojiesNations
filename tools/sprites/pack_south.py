# Millet binalarını tek dosyada toplar (artifact dosya sınırı için):
#   python3 tools/sprites/pack_south.py            -> assets/south_src/<millet>/*.webp hepsi
# Çıktı: assets/sprites/<millet>/south/pack.webp; konumlar index.html'deki SOUTHPACK sabitine yazılır.
import json, re, pathlib
from PIL import Image
R = pathlib.Path(__file__).resolve().parents[2]
ORDER = ['tc','barracks','archery','stable','workshop','tower','temple','house_0','house_1','house_2','mill','lumber','quarry']
PACK = {}
for d in sorted((R/'assets/south_src').iterdir()):
    ims = [(k, Image.open(d/f'{k}.webp').convert('RGBA')) for k in ORDER if (d/f'{k}.webp').exists()]
    W = 2048; x = y = rowh = 0; pos = {}
    for k, im in ims:   # raf yerleşimi: soldan sağa, sığmazsa alt satır
        if x + im.width > W: x = 0; y += rowh + 2; rowh = 0
        pos[k] = [x, y, im.width, im.height]; x += im.width + 2; rowh = max(rowh, im.height)
    sheet = Image.new('RGBA', (W, y + rowh))
    for k, im in ims: sheet.paste(im, tuple(pos[k][:2]))
    out = R/f'assets/sprites/{d.name}/south'; out.mkdir(parents=True, exist_ok=True)
    sheet.save(out/'pack.webp', quality=88, method=6); PACK[d.name] = pos
    print(d.name, sheet.size, len(pos), 'bina')
p = R/'index.html'; s = p.read_text()
s2 = re.sub(r'const SOUTHPACK=/\*P\*/.*?/\*P\*/;', 'const SOUTHPACK=/*P*/' + json.dumps(PACK, separators=(',', ':')) + '/*P*/;', s, flags=re.S)
assert s2 != s or 'const SOUTHPACK=' in s, 'index.html içinde SOUTHPACK yok'
p.write_text(s2)
