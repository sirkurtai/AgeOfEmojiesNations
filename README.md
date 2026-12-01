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

## Görseller
- `atlas.webp` (yedeği `atlas.png`): 6×5 ızgara, her biri 192 px. Sıra: köylü, piyade, okçu, atlı, topçu, kartal / merkez, ev, ev 1, ev 2, demirci, teknoloji kışlası / değirmen, kereste fabrikası, taş ocağı, kışla, ahır, atölye / kule, duvar, kapı, tarla, fidanlık, taş madeni / ağaç, çalı, taş, ekmek, odun, dağ.
- Görseldeki kırmızı tonlar oyun içinde oyuncunun rengine çevrilir (Kırmızı oyuncu orijinal renkleri görür).
- Görsel yüklenemezse oyun emojilerle çalışmaya devam eder.
