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

## Surlar (otomatik bağlantı)
- Her duvar karosu doğu (1), batı (2), güney (4) ve kuzey (8) komşusuna bakar; 4 bitlik maskeye göre `walls/wall_0000.png` … `wall_1111.png` parçalarından biri çizilir. Maske yalnızca bir duvar ya da kapı eklenince, yıkılınca veya satılınca o karo ve dört komşusu için yeniden hesaplanır.
- Kapılar komşu surlara göre yönünü kendisi seçer: doğu/batıda sur varsa yatay, yalnızca kuzey/güneyde varsa dikey. Görseller: `gate_horizontal_open/closed`, `gate_vertical_open/closed`.
- Kapı, sahibinin ya da müttefiklerinin birimi yaklaşınca açık görünür. Kapıyı seçip "🔒 Kapıyı kilitle" denince kimse geçemez; kilit açıkken dostlar geçer, düşman geçemez.
- Parçalar `tools/walls_gen.py` ile üretilir (aynı 3B geometri, dünya koordinatına hizalı taş dokusu, referanstaki mavi arma). Arma oyuncunun rengine boyanır.
- Surlar birimlerle birlikte derinliğe göre (ön kenarı) sıralanır: surun arkasındaki birim surun arkasında kalır.

## Seçim
- Birime çift dokun: aynı türden tüm birimler seçilir.
- Boş yere çift dokun ve parmağını kaldırmadan sürükle: çizilen kutudaki tüm birimlerin seçilir.

## Animasyonlar
- `assets/sprites/<millet>/<karakter>/<durum>.png` yatay kare şeritleri, `assets/sprites/manifest.json` her şerit için frameWidth, frameHeight, frameCount, fps, loop, anchorX, anchorY, direction, eventFrames bilgisini tutar. Oyuncu rengi çalışma anında boyanır; aynı şerit bellekte bir kez yüklenir.
- Varsayılan millet: köylü (çekiç), oduncu, madenci, çiftçi, kılıçlı, okçu, süvari, gözcü (kartal birimi), mancınık (topçu) referans sayfasındaki 8 kareyle oynar; mızraklı, rahip ve koçbaşı da hazır (oyunda karşılıkları yok).
- Durumlar oyundan otomatik çıkar: bekleme, yürüme/koşma (gerçek hıza bağlı), saldırı, toplama, inşaat, onarım, ölüm. Duran birim yürümez; işçi yalnızca gerçekten çalışırken çalışma animasyonu oynatır.
- Saldırıda hasar, animasyonun vuruş karesinde verilir (okun bırakıldığı, taşın fırlatıldığı an). Saldırı hızı, hasar ve menzil değişmedi; her saldırı tek hasar verir.
- Kare şeridi olmayan milletlerde durağan görsele yürüme sallantısı, saldırı hamlesi, iş hareketi, topta geri tepme, namlu alevi ve duman uygulanır.
- Binalarda baca dumanı ve demirci ateşi; ağaç, çalı ve ekinlerde hafif sallanma.
- Ana menüde "Animasyonlar": Yüksek, Orta, Düşük, Kapalı.
- Araçlar: `tools/anim/` (kesme, hizalama, şerit ve manifest üretimi).

## İbadethane ve rahip
- İbadethane (Askeri binalar, kışla gerekir): 150 odun, 150 taş. Rahip: 150 yiyecek, 60 taş, 22 sn.
- Rahip dokunmadan, 4 kare uzaktan menzildeki en çok yaralanmış dost birimi saniyede 4 can iyileştirir; boştayken 7 kare içindeki yaralılara yaklaşır. Saldırmaz.

## Yol bulma (engelde sıkışma düzeltmesi)
- Hedef duvar, dağ ya da bina üstündeyse en yakın boş kareye alınır; diziliş yerleri engelin öbür yanına düşüyorsa hedefle aynı taraftaki boş karelere dağıtılır.
- Hedefe yol yoksa birlik durmak yerine hedefe en yakın ulaşılabilir noktaya gider.

## Animasyon ekleri
- 8 yönlü yürüme (K, G, KD, KB, GD, GB ayrı; D ve B aynalı), 8 karelik bekleme, yürüme ve ölüm; süvari dörtnal, koçbaşı yuvarlanma; yeni okçu atış kareleri (olay: 5. kare).
- Kartal (varsayılan millet dışında): kanat çırpma ve süzülme. Varsayılan milletin merkez ve kışlasında dalgalanan bayrak.
- Oyun içi ⚙️ Ayarlar penceresi: animasyon kalitesi anında değişir.

## Arayüz
- Oyun alanının üstündeki siyah şeritte oyuncu arması (ve geniş ekranda ad), kaynak çubuğu ve ⚙️ ayarlar; harita bu şeridin altından başlar. Sağda mini harita ve ⛶ tam ekran. Yakınlaştırma iki parmakla.
- Alt menü: İnşa Et, Birlikler, Ekonomi, Savunma, Araştırma, Ayarlar.
- Ayarlar: Genel (mini harita, can çubukları, alt menü yazıları), Görsel (animasyon kalitesi, önizleme, oyun sırasında değiştir), Ses, Kontroller, Çok Oyunculu, Hesap (oyuncu adı).

## Görüş
- Menzilli saldırı birimlerinde görüş = saldırı menzili (okçu, topçu, kule; geliştirme ve tepe bonusu dahil). Birlik kendi görüşü dışındaki hedefe saldırı başlatmaz. Yakın dövüşçüler, işçi, rahip, kartal ve diğer binalar eski görüşünü korur.

## Hareketli parçalar
- Mancınık (varsayılan millet) ve top arabası (diğer milletler): gövde + ayrı tekerlek katmanı; tekerlek yalnızca hareket ederken, yola orantılı döner; geri giderken ters. Değirmen (varsayılan millet): pervane ayrı katmanda sürekli döner. Kaynak: `assets/sprites/default/vehicles/`, araç: `tools/parts/mk.py`.

## Başlangıç geri sayımı
- Oyun, bütün oyuncular merkezini kurana kadar bekler; sonra 3-2-1-BAŞLA! geri sayımıyla başlar.

## Kudret Macunu 🍆
- Kudret Macunu Kazanı (Ekonomi binaları, 200🪵 150🪨): her oyuncu en fazla 1 tane kurar; 60 sn'de 1🍆 üretir.
- Düşman kazanı yıkamaz, can bitince ele geçirir (%40 canla).
- Kullanımı: inşaatın altındaki "⚡ HEMEN BİTİR" ve üretimdeki tesisin altındaki 🍆 düğmesi. Bedel: kalan her 20 sn için 1🍆 (en az 1).
- Depo: merkez ya da kazan seçiliyken 📥 Depola / 📤 Depodan al (5'er). Depo bu cihazda saklanır ve sonraki oyunlarda kullanılır; oyun bitince eldeki macun kendiliğinden depoya gider.

## Gruplar
- Birimleri seç, panelde 🔢 Grupla. Gruplar mini haritanın sağ altında 1'den 9'a sıralanır. Numaraya dokun: grubu seç; çift dokun: grubun yanına git.

## Geliştirmeler (seviye üst sınırları)
- Demirci: Silahlar 5 (+%20/seviye → +%100), Zırh 4 (+%25 → +%100), Okçuluk 5 (+1 menzil), Duvar güçlendirme 1 (×2).
- Teknoloji Kışlası: Mimarlık 4 (toplam %30, %60, %85, %100), Eğitim 4 (+%25 → +%100), Aletler 5 (+%20 → +%100), Sepetler 2 (10 → 20), Bereket 5 (teslim edilen kaynak ×2,5 / ×3,5 / ×4,25 / ×4,75 / ×5).

## 🏰 Krallıklar haritası (Sürüm 1.17)
Lobide **Harita → 🏰 Krallıklar** seçilir (yalnız kurucu değiştirir).
- Krallıklar haritası seçilen boyutun **2 katı** kenar uzunluğundadır (XS→80, M→144, XXL→288).
- Her oyuncu, açık tarafı merkeze bakan at nalı şeklinde bir **dağ cebinde** başlar.
- Ortada **hendekle çevrili tepe adası** var: zengin taş ve meyve; adaya **köprülerden** geçilir.
- Büyük haritalarda (M+) merkezden dışarı akan **dereler** haritayı 4 bölgeye ayırır; her derede 2 köprü.
- Oyuncular arasında taş ve ağaçlı **tepe yaylaları** var (tepede menzil/görüş avantajı).
- Su geçilemez ve üstüne bina kurulamaz; köprüler yürünebilir.

## 🌸 Çiçek haritası (Sürüm 1.19)
Lobide **Harita → 🌸 Çiçek** seçilir. Harita seçilen boyutun 2 katıdır.
- Dairesel harita; çevrede dağlarla çevrili **8 taç yaprağı yayla**, her birinin merkeze bakan dar bir **kapısı** var. Boş kalan yapraklar zengin kaynak alanıdır.
- Yapraklardan merkeze uzanan **8 ana yol** ve bir **çevre yolu** (yolda birimler %20 hızlı, yola bina kurulmaz).
- Yolların arasındaki dilimlerde taşlı **tepe yaylaları**.
- Ortada **hendekle çevrili tepe adası** (zengin taş/meyve), 8 köprü.

## 🇹🇷 Osmanlı binaları (Sürüm 1.20)
Osmanlı milletinin 16 bina görseli kullanıcının verdiği yeni resimlerle değiştirildi (atlas-ottoman.webp/png): Merkez, Teknoloji Kışlası, Kereste Fabrikası, Değirmen ve Demirci tek tek gönderilen büyük resimlerden; diğerleri toplu resimden ayıklandı. Ev, Demirci ve Değirmen bacasından duman, Demirci ocağında ateş efekti var.

## 🏯 Osmanlı 2. seviye surlar (Sürüm 1.21)
Osmanlı oyuncusu Demircide **Duvar güçlendirme** araştırmasını yaptığında surları (mevcut ve yeni) kubbeli kuleler ve sancaklı yeni görünüme geçer. Parçalar `tools/walls_o2/gen.py` ile kullanıcının verdiği resimden üretilir (`walls/ottoman2/`). Kapılar şimdilik ortak görünümdedir.

## Osmanlı tesis taban alanları (Sürüm 1.25)
Osmanlı'nın geniş görselli 3x3 tesisleri (Merkez, Demirci, Teknoloji Kışlası, Kışla, Ahır, Atölye) **3 genişlik × 2 derinlik** taban alanına sahiptir; görseller bu alana tam oturur, binalar iç içe geçmez. Diğer milletler 3x3 kalır. (`FP_WIDE`, `fpOf`, varlıklarda `sw/sh`.)

## 🔷 Baklava (izometrik) görünüm (Sürüm 1.37)
Harita, binalar, tesisler ve surlar baklava dilimi ızgarada çizilir (Ayarlar → Genel → "Baklava (izometrik) görünüm" ile kapatılabilir; `?iso=0`).
Oyun mantığı (yol bulma, çarpışma, ağ) kare ızgarada kalır; yalnızca çizim ve dokunma dönüşümü değişir (`PX/PY`, `s2w`, `camTo`, `isoT`, `bT`, `drawWallIso`).

## Araştırmalar binalarda (Sürüm 1.39)
Demirci ve Teknoloji Kışlası kaldırıldı. Araştırmalar ilgili binada, üretimi durdurmayan ayrı bir sırada yürür:
Merkez (Alet, Sepet, Eğitim, Mimari), Kışla (Kılıç, Kalkan → piyade), Okmeydanı (Ok, Zırh, Menzil → okçu), Ahır (Mızrak, Zırh → atlı), Tophane (Barut, Zırh → topçu), Kule (Sur), Değirmen/Kereste/Taş ocağı (Bereket: kendi kaynağı).
Okçular yeni **Okmeydanı**nda, topçular **Tophane**de (eski Atölye) üretilir.

## Mancınık (Sürüm 1.42)
- Tophane'de (atölye) üretilen yeni kuşatma birimi: 🪨 Mancınık — 150 odun + 60 taş, menzil 7, binalara/surlara 45 hasar, yavaş ama uzun menzilli.
- Topçu gibi surları vurabilir; Topçu geliştirmelerini (saldırı/can/menzil) paylaşır.
- Osmanlı'da animasyonlu sprite: bekleme, yürüme, kol atış animasyonu (9 kare) ve parçalanarak yıkılma (3 kare). Diğer milletler mevcut kuşatma çizimini kullanır.
- Yapay zekâ da zaman zaman mancınık üretir.

## Bina seviyeleri ve Tophane (Sürüm 1.43)
- Üretim binaları (Merkez, Kışla, Okmeydanı, Ahır, Tophane, İbadethane) 5 seviyeye kadar yükseltilebilir (panelde ⬆️ Seviye). Yükseltme araştırma sırasında yürür, üretimi durdurmaz.
- Her seviye: bina canı +%5, birim üretim hızı +%5 (taban değere göre).
- Tophane: Seviye 1'de yalnızca Mancınık; Seviye 2'den itibaren Topçu (Mancınık menüden kalkar, sıradakiler iade edilir); Seviye 4'te Osmanlı için 💥 Şahi Topu (Fatih'in topları: menzil 8, binalara 90 hasar, yavaş).
- Köylülerin kendiliğinden kaynağa gitme mesafesi 4 → 6 kare.

## Sade menüler ve yeni Osmanlı görselleri (Sürüm 1.44)
- "Boştaki işçiler" ve "Tüm ordu" düğmeleri seçim panellerinden kaldırıldı; yalnızca alttaki **Birlikler** menüsünün alt menüsünde (Ordu, Boştakiler, kayıtlı gruplar).
- Osmanlı Okmeydanı'nın kendi görseli (diğer milletler kışla görselini kullanmaya devam eder).
- Osmanlı köy evi: 1., 2. ve 3. kademe için yeni görseller.

## Şahi Topu animasyonu (Sürüm 1.45)
- Osmanlı Şahi Topu kendi görseliyle çiziliyor: bekleme (2 kare), yürürken tekerlek sarsıntısı, ateşleme (namlu alevi, gülle, duman — 5 kare) ve yıkıldığında alevler içinde enkaz.

## Şahi Topu 8 yön (Sürüm 1.46)
- Şahi Topu hedefe ve yürüdüğü yöne göre ekranda 8 yönden birine bakar: Doğu (animasyonlu kareler), Güneydoğu, Güney, Kuzey görselleri; Batı tarafı aynalanır. Kuzeydoğu görseli 1.47 ile eklendi.
- Yan yönlerde ateşte topun ağzında alev, geri tepme ve duman çizilir.

## Daha dengeli bilgisayar rakip (Sürüm 1.49)
- İlk saldırı: kolay 10 dk, normal 7 dk, zor 5 dk. Topçu/mancınık bundan sonra: kolay 15, normal 10, zor 7 dk.
- Saldırılar rastgele aralıklarla büyük dalgalar halinde gelir (normal: 1–2,5 dk arası); aralarda 1–3 birlikle küçük akınlar köylüleri ve dış binaları hedefler. Büyük saldırıda uyarı mesajı çıkar.
- Binalar ve surlar %80 daha dayanıklı; piyade/atlı binalara %50, okçular %30 hasar verir; kuşatma birimleri surlara %50 hasar verir.
- Merkez ilk yıkıldığında oyun bitmez: keşfettiğin herhangi bir yere yeni merkez kurabilirsin. İkinci kez yıkılırsa oyun biter. Bilgisayar da aynı hakkı kullanır.
- Haritanın çevresinde 4 karelik oynanamayan kenar şeridi görünür; kenardaki karelere parmakla rahat ulaşılır.

## Merkez paneli (Sürüm 1.50)
- Merkez araştırmaları kısa adlarla kart olarak, 5'i yan yana: Saldırı Menzili, Toplama Hızı, Eğitim Hızı, İnşaat Hızı, Sepet Kapasitesi. Kartta üstte ad ve seviye, altta bedel; en üst seviyedekiler soluk ✔. Diğer binaların araştırmaları da aynı kart düzeninde.
- Merkezde tek satır: Alarm: Saklan!, Gözcü (eski Kartal), Depola, Depodan Al.

## Osmanlı İbadethane, Tophane ve Ahır görselleri (Sürüm 1.51)
- Üç binaya yeni görsel: camili İbadethane, toplu Tophane, atlı Ahır.

## Osmanlı İmamı (Sürüm 1.52)
- Osmanlı'da Rahip'in adı İmam; 4 yönlü (K, KD, D, G) 8 karelik yürüyüş animasyonu, diğer yönler aynalanır. Panel simgesi yeni görsel.
- 1.53: İyileştirirken 8 karelik dua/ışık animasyonu (4 yön + aynalama); beklerken iyileştirme setinin sakin ilk karesi.
- 1.54: Yeni İmam görünüşü; 5 yönlü (K, KD, D, GD, G) 8 karelik yürüyüş, bekleme yürüyüşün ilk karesi. İyileştirme kareleri şimdilik eski set.
- 1.55: Yeni İmam iyileştirme (5 yön × 7 kare, altın ışık halkası) ve bekleme (5 yön × 8 kare) animasyonları.

## Osmanlı Köylüsü animasyonları (Sürüm 1.56)
- 9 hareket seti × 5 yön (K, KD, D, GD, G; batı tarafı aynalanır) × 8 kare: bekleme, yürüme, odun kesme (balta), taş kırma (kazma), yiyecek toplama (orak), inşaat/onarım (çekiç), odun/taş/yiyecek taşıma. Ölüm 8 kare.
- Taşınan yük artık çizimde görünür (simge kalktı).
- İmam ölüm animasyonu (8 kare).

## Osmanlı Şamanı animasyonları (Sürüm 1.57)
- Yürüme, bekleme ve güçsüzleştirme (mor büyü halkası): 5 yön × 8 kare, batı tarafı aynalanır. Ölüm 8 kare.

## Sade menüler (Sürüm 1.58)
- Panel en fazla ekranın üçte biri (dikey telefon); bütün düğmeler eşit boyutlu kutucuk, bilgiler tek satırda.
- Bırak / Geri / Grupla küçük simge düğmeler; boş sıra düğmeleri (Çıkar, Temizle, Nokta sil) yalnızca işe yaradığında görünür.
- PES ET merkez panelinden Ayarlar'a taşındı (iki kez dokunarak).
- Köylü menüsünde Ev, Ekonomi/Askeri/Savunma ile aynı sırada; Ekonomi simgesi değirmen.
- Şaman güçsüzleştirme karelerindeki duman geri getirildi.

## Panel düzeni (Sürüm 1.59)
- Üretim: normal ve hızlı üretim tek düğmede (sağdaki ⚡ yarısı hızlı üretim, bedeli alt alta); bütün binalarda.
- Sıradan çıkarma: yazısız küçük düğme (birim simgesi + sayı).
- Toplanma → "GİT": nokta varken bayrakta soluk ✖, basınca nokta kalkar.
- Depola / Depodan al yalnızca Kudret Macunu Kazanı'nda.
- Araştırma ve Seviye yan yana; seviye rakamı düğmenin arkasında soluk, son seviyede yeşil ✔. Araştırma kartları da aynı.
- Sol alt düzen (bütün panellerde): Gözcü, yanında üstte Saklan / Sat, altta ✖ (Bırak).
- Merkezdeki 🍆 rozeti %50 küçük; kaynak çubuğu arma ile ayar düğmesi arasına sığar; harita dışı alan siyah.

## Sürüm 1.60
- Kuşatma birimlerinde parça tesiri: yarıçap Tophane seviyesiyle 1 → 2 kare; Şahi Topu (artık Tophane Sv.5) +%25. Çevredeki düşman birimleri kenara doğru yarıya inen hasar alır.
- Üretim düğmesi %25 uzun; sağ şeridin üst 1/3'ü sıradan çıkarma (➖ sayı), alt 2/3'ü ⚡ hızlı üretim.
- Temizle (üstte) / GİT (altta) küçük ikili: tek birimli binada birimin sağında, çok birimlide ilk iki birimin arasında.
- Seviye (üstte) / Araştırma (altta) küçük ikili, panelin en sağında.
- "Araştırmayı iptal" kalktı: araştırılan karta dokununca İptal ve (varsa) Yükselt çıkar; sonraki seviye sıraya eklenebilir.
- Birimler tam canla doğar (can araştırması hatası düzeltildi).
- Kışla: Saldırı / Zırh; Ahır: Saldırı.
- İbadethane her seviye: İmam iyileştirmesi ve Şaman güçsüzleştirmesi +%10.
- Propaganda (İbadethane Sv.5): İmam + Şaman seçilince "Propaganda" düğmesi; her çift aynı anda bir düşman askerini 6 sn'de ikna eder, sonra sıradakine geçer. İkna edilenler 200 nüfus sınırına sayılmaz.
- Tarla / Maden / Fidanlık seçilebilir; "Kaldır" bedelin yarısını iade eder.

## Sürüm 1.61
- Yalnızca Sat/✖ olan panellerde ikisi yan yana; dar panel.
- Köylü paneli: solda Saklan/✖, ortada Ev–Ekonomi–Askeri–Savunma, sağda küçük dörtlü (Grupla, Yiyecek, Odun, Taş ara).
- Gözcü yalnızca Merkezin ana menüsünde (araştırma menüsünde yok).
- Araştırılan karta dokununca kart ikiye bölünür: üstte Yükselt, altta İptal (son seviyede yalnızca İptal).
- Araştırma ve seviye yükseltmede yüzdeli ilerleme çubuğu.
- Propaganda köylüleri de ikna edebilir.
- Oklar ve gülleler güdümlü değil: hedefin hızına göre önüne nişan alınır (önlemeli atış), nişan noktasına düşer.
- Değirmen / Kereste / Taş ocağı: Çevreye → Toplu, Doldur → İşbaşı, Bereket → Verim.

## Sürüm 1.62
- Harita boyutları: X Small 72, Small 96, Medium 120, Large 144 (varsayılan), X Large 168. Krallıklar/Çiçek haritaları eski kuralla (seçilen boyutun 2 katı, en fazla 288).
- Oyun sonu istatistikleri: süre, üretilen köylü/asker, öldürülen/kaybedilen birim, yapılan/yıkılan/kaybedilen bina, toplanan kaynaklar, araştırma ve seviye, propaganda, en yüksek nüfus; nüfus ve ordu grafiği.
- Osmanlı Atlı Okçu Menzil araştırması 4 seviye görseli; tamamlanınca dördü birden ve yeşil ✔.
- Kartlardaki seviye rakamı kutuyu dolduracak kadar büyük.
- Merkezde Gözcü %25 büyük ve Saklan/✖ ikilisinin sağında.
- Ekonomi inşa menüsü: Değirmen/Tarla, Kereste/Fidanlık, Taş ocağı/Taş madeni ikili sütunlar, uzun Macun Kazanı, en sağda Geri/Grupla/✖.
- Kazan ve Ev panellerinde açıklamalar boşlukta alt alta.

## Test modu ve düğme düzeni (Sürüm 1.66)
- Ana menüde 🧪 Test modu: harita, boyut ve milliyet seçilir; oyuncuya 1.000.000 yiyecek/odun/taş ve 100 macun; inşaat, üretim, araştırma ve bina seviyesi anlık; rakip saldırmaz.
- Test modunda geri alma: araştırma kartına dokununca Yükselt / Geri al; Seviye düşür; Ev kademe düşür.
- Ayarlar → ✏️ Düğme düzeni: bir düğmeye dokun, ◀ ▶ ile sırasını kaydır, － ＋ ile boyutlandır (0,5×–2×). Cihazda saklanır. 📋 Düzeni kopyala ile ayarlar paylaşılabilir; ↺ Düzeni sıfırla.

## Verim seviyesine göre tarla görseli (Sürüm 1.67)
- Osmanlı Tarlası, Değirmen'deki Verim seviyesine göre değişir: Sv0 filizler, Sv1 genç başaklar, Sv2 dolgun başaklar, Sv3 sık ve çuvallı, Sv4–5 demetlenmiş hasat.
- Fidanlık ve Taş madeni için de aynı altyapı hazır (görseller gelince bağlanacak).
- 1.68: Düğme düzeninde genişlik/yükseklik/ölçek, görsel–rakam–yazı boyutu, hizalama, yeniden adlandırma ve parmakla sürükleyerek serbest konumlandırma.
- 1.69: Düğme düzeninde ad–görsel ve görsel–rakam boşluğu (1 px adım); sürüklerken komşu düğme ve panel kenarlarına otomatik hizalama (mavi kılavuz çizgiler).
- 1.70: Düğme düzeninde seçilen düğmenin büyütülmüş önizlemesi; içindeki her parça (görsel, ad, bedel, hızlı, çıkar, seviye, tik…) ayrı seçilip taşınır (sürükle veya 1 px oklar), boyutlanır ve gizlenir; ad yazısı yeniden adlandırılabilir, bağlı metinler yalnızca konum/boyut/görünürlük olarak ayarlanır
- 1.71: Ekranda iki ayrı düzen düğmesi (🧩 Menü düzeni, 🔍 Düğme içi) ve çubukta aralarında geçiş; bedeller kaynak türüne göre ayrı parçalar; hızlı üretimin şimşeği ve bedelleri ayrı ayrı taşınır/boyutlanır/gizlenir
- 1.72: Menüler ekran görüntülerine göre: Araştırma tek sıra + sağda Geri/Alarm; Savunma Kule/Duvar/Kapı + Geri/✖ (dar); Askeri binalar tek sıra + ✖/Geri; Ekonomi sağ sütun Geri/✖; menü adları büyük harf (Ok Meydanı, İbadet, Kereste Atölyesi, Taş Atölyesi, Ocak, Tüm Ordu, Boş), Sepet Hacmi; Grupla menülerden çıktı, 💀 düğmesinin sağında yuvarlak 🔢 düğmesi
- 1.73: Osmanlı fidanlık ve taş madeni için Verim seviyesine göre 5 görsel (Sv0–Sv4; Sv5 son görseli kullanır)
- 1.74: Düzen düzenleyicisi (🧩/🔍 ve Ayarlar'daki düzen düğmeleri) yalnızca test modunda; kayıtlı düzen yalnızca test modunda uygulanır, eski kayıtlı düzen silindi; panel ekran genişliğini aşmıyor (border-box); köylü paneli tek sıra
- 1.75: Araştırma kartları gönderilen görüntüye göre: solda üstte ad, sağ üstte seviye rakamı, ortada büyük görsel, sol altta alt alta bedeller
- 1.76: Tarla, fidanlık ve maden zemin katmanında çiziliyor: binalar ve birimler her zaman üstte (baklava görünümünde değirmenin tarlalarca örtülmesi giderildi)
- 1.77: Düz görünüm artık güneyden 30° bakış: karolar 2:1 dikdörtgen; Osmanlı değirmeni ve tarlası (Verim Sv0–Sv4) için güneyden çizilmiş resimler; diğerleri düz resmi gelene kadar mevcut resimle
- 1.78: Düz görünüm 45° güney bakış (zemin oranı ~1.6:1); değirmen ve tarla için keskin köşeli 45° resimler, tarlalar boşluksuz birleşiyor
- 1.79: 1.76'daki tarla zemin katmanı geri alındı: baklava görünümünde derinlik sırası yeniden normal (öndeki tarla binanın önünde)
- 1.80: Tarlanın üzerindeki birimler her zaman o tarladan sonra çiziliyor (başakların altında kaybolmuyor); bina–tarla derinlik sırası korunuyor
- 1.81: Merkez kurulmadan alt menüye basınca yerleştirme iptal olmuyor (oyunun donması giderildi)
- 1.82: Ana menüde 🌐 Çok Oyunculu: Oyun Kur (gizli oyun ve parola seçeneği), Lokal Ağ Üzerinden Bağlan (aynı Wi-Fi'deki açık oyunlar listelenir), Oyun Kodu ile Bağlan (her yerden, parola ile)
- 1.83: Test modu yalnızca ayrı test oyununda (DEV=true, tools/make_dev.py ile üretilir, ayrı oda öneki); asıl oyunda Test modu düğmesi yok
- 1.84 (test): Binalar ulaşılan en yüksek seviyeyle kurulur (kalıcı, Merkez dahil); yıkılan Merkez için kartal kutu taşır, kutuya dokununca Merkez kurulur; yerleşim ölçüleri tüm milletlerde Osmanlı ile aynı
- 1.85 (test): Merkez yıkılınca kartal kutuyla gelir, dokunulan yere uçar (keşfeder); "Merkezi burada kur" ile yer seçilir, kutu düşer, köylü belirir, 2 sn sonra Merkez inşaatı başlar (30 sn); İbadethane tüm milletlerde 2×2
- 1.86 (test): Kartal 8 yönlü yeni çizimler (kutu taşıyan ve gözcü); bilgisayar ibadethane kurar, İmam/Şaman üretir, binalarını zorluğa göre yükseltir, kolayda da araştırma yapar; menzilli birim görüşü menzilin yukarı yuvarlanmışı, binanın bir karesi görünürse tamamı görünür ve dokunulabilir; hedef imleci karanlığın üstünde; kayalık hedefte birlikler engelin başına kadar gider
- 1.87 (test): Bilgisayar duvarla kapatılınca: yalnızca ulaşabildiği alandaki kaynak ve yerleri kullanır, içeride oduncu/fidanlık/değirmen/tarla/ev/taş ocağı kurar, Tophane ve topçu üretir, topçular dışarıya açılan duvarları sırayla yıkar; yol açılınca normale döner
- 1.88 (test): Dört zorluk (Kolay/Normal/Zor/Çok zor; bina ve Verim sınırı 2/3/4/5); bilgisayar Verim ve Merkez Saldırı Menzili araştırır; varsayılan görünüm düz (güneyden)
- 1.89 (test): Çok oyunculuda büyük mesajlar parçalı gönderilir (S ve üstü haritalarda katılan oyuncu oyuna giremiyordu; 8 oyunculu XL harita denendi). İngiliz, Fransız, Alman, İspanyol, Yunan, Arap ve Mısır birimleri (köylü, asker, okçu, atlı) animasyonlu; 4 yönde yürüyüş
- 1.90 (test): Düz görünümde karolar artık kare (önceden dikdörtgendi)
- 1.91 (test): Bilgisayar, rakip kendini surla kapattığında artık pasif kalmıyor (ordu üretir, topçuyla suru yıkar). 🔥 Ateş düğmesi: seçili askerler (topçu dahil) yalnızca dokunulan kendi binanı ya da duvarını yıkar (merkez hariç)
- 1.92 (test): Düz görünümde tarla, değirmen, fidanlık, oduncu, taş madeni ve taş ocağı kare görsellerle tüm karoyu kaplıyor; yan yana tek parça görünüyor
- 1.93 (test): Mini harita okunur (keşfedilmemiş gri, büyük noktalar, merkez halkası); geri sayım sessiz ve yarı saydam; üretim düğmelerinde güçlü/zayıf simgeleri; son seçilen harita boyutu hatırlanır
