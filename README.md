# Age of Emojies Nations ⚔️

Age of Emojies'in özgün çizimli sürümü: emojiler yerine Osmanlı temalı özel görseller. Kaftanlar, çatılar ve bayraklar her oyuncunun renginde boyanır. Age of Empires tarzı, tarayıcıda çalışan strateji oyunu. Telefon ve iPad için dokunmatik kontrollerle tasarlandı.

**Oyna:** https://sirkurtai.github.io/AgeOfEmojiesNations/

Emojili ilk sürüm ayrı depoda: https://github.com/sirkurtai/AgeOfEmojies

## Oyun türleri
- **🤖 Tek oyunculu:** 2–8 oyuncu; bilgisayar rakipleri Kolay, Normal ya da Zor. Takımlar serbestçe seçilir (herkes tek, 1'e 7, 4'e 4...).
- **🏠 Oda kur / Katıl:** Bir cihaz oda kurar ve 4 haneli kodu verir, diğerleri kodla katılır (en fazla 8 oyuncu). Boş yerler bilgisayarla doldurulabilir. Herkes kendi takımını lobide seçebilir.
  - Eşleşme için kısa süreli internet gerekir (PeerJS). Bağlantı kurulunca oyun verisi cihazlar arasında doğrudan akar.
  - Odayı kuran cihaz oyunu çalıştırır; onun ekranı açık kalmalı.
  - Arama ya da mesaj için oyundan çıkan oyuncu dönünce kendiliğinden yeniden bağlanır. Sayfa kapanmışsa menüdeki "Oyuna dön" ile aynı oyuncu olarak devam eder.
  - Merkezde "🏳️ PES ET!" ile oyundan çekilinir.
- **Haritalar:** XS (40), S (56), M (72), L (96), XL (120), XXL (144).

## Özellikler (kısaca)
- Demonte merkez, işçiler, yiyecek/odun/taş, değirmen-tarla, kereste fabrikası-fidanlık, taş ocağı-taş madeni
- Piyade, okçu, atlı, topçu; duvar, kapı, kule; işçilerin binalara saklanması
- Demirci ve Teknoloji Kışlası geliştirmeleri, ev kademeleri, kartal keşfi, mini harita, dağ ve tepeler

Tek dosya: `index.html`. Kurulum gerekmez.

## Milletler ve renkler
- Lobide her oyuncu kendi **rengini** ve **milletini** açılır menülerden seçer. Bir renk yalnızca bir oyuncuda olabilir; millet serbesttir (iki oyuncu aynı milleti seçebilir).
- Milletler: Varsayılan, Osmanlı, İngiliz, Fransız, Yunan, Alman, İspanyol, Arap, Mısır.
- Varsayılan setin mavi kısımları oyuncunun rengine boyanır. Milletler kendi bayrak ve renkleriyle görünür; oyuncu rengi birimlerin altındaki halkada, bina zemininde ve mini haritada görünür.
- Varsayılan sette köylü işine göre değişir: oduncu, madenci, çiftçi.
- Harita boyutu, oyuncu türü (bilgisayar zorluğu, boş yer, çıkar), takım, renk ve millet seçimleri açılır menüdür.

## Görseller
- `atlas-<millet>.webp` (yedeği `.png`): 6×6 ızgara, her biri 192 px. Sıra: köylü, piyade, okçu, atlı, topçu, kartal / merkez, ev, ev 1, ev 2, demirci, teknoloji kışlası / değirmen, kereste fabrikası, taş ocağı, kışla, ahır, atölye / kule, duvar, kapı, tarla, fidanlık, taş madeni / ağaç, çalı, taş, ekmek, odun, dağ / oduncu, madenci, çiftçi (yalnızca varsayılan set).
- Bir sette eksik olan görseller benzer bir setten tamamlanır (ör. Mısır için tablodaki 12 görsel dışındakiler Osmanlı setinden).
- Görsel yüklenemezse oyun emojilerle çalışmaya devam eder.
