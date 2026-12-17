# Age of Emojies Nations — Yapılacaklar

> Ana oyun: 3.02 (16.12.2026 aktarıldı, yedek: yedek-v2.95). Not: yapıtta 256 dosya sınırı yok (257 denendi), sınır tek yüklemede 256 dosya.

Tek liste burası. Biten işe `[x]` konur, tarih ve sürüm yazılır.
"Nerede kalmıştık?" sorusunun cevabı bu dosyadır.

Kurallar: önce test oyunu, "aktar" denince ana oyun. Onaysız değişiklik yok.
Dönem: 1400–1600 (barut çağının başı); güçler mitolojik olabilir.
Yeni çizimler önce yalnızca düz (kare) görünüm için.

## Tamamlananlar (son)
- [x] Büyük haritalarda katılamama sorunu (parçalı ağ mesajları) — 1.89
- [x] 7 milletin animasyonlu birimleri — 1.89
- [x] Düz görünümde kare karolar — 1.90
- [x] Bilgisayar, merkez yeniden kurulunca / rakip surla kapanınca pasif kalmıyor — 1.91
- [x] 🔥 Ateş: kendi binanı/duvarını yıkma — 1.91
- [x] Kaynak tesisleri kare görsellerle (geçici, 2 boyutlu) — 1.92

## A. Küçük işler
- [x] A1. Mini harita: keşfedilmemiş yer koyu gri, üs ve birlik noktaları büyük — 1.93
- [x] A2. Başlangıç sayacı: sesli "3-2-1-başla" kalksın; yazı yarı saydam denensin (küçültme kararı sonra) — 1.93
- [x] A3. Üretim düğmelerinde güçlü/zayıf simgeleri (yeşil: güçlü olduğu birim, kırmızı: zayıf olduğu) — 1.93
- [x] A4. Harita boyutu: son seçilen boyut hatırlansın (varsayılan oyuncunun tercihi) — 1.93
- [x] A10. 2.00: farklı ülkeden bağlanma. Doğrudan bağlantı (WebRTC) 9 sn'de kurulamazsa oyun verisi ücretsiz, hesapsız MQTT sunucularından geçer (EMQX, HiveMQ, Mosquitto). Eski ücretsiz TURN sunucuları çalışmıyordu. aynı ağda (Libya) kodla bağlandı; ülkeler arası deneme bekleniyor
- [x] A11. 2.01: kullanıcının düğme düzeni herkes için varsayılan. Anahtarlar millete/dile bağlı değil (u:birim, b:bina, r:araştırma); uzun adlarda yazı küçülür, düğme büyümez. Kazan adı KUDRET MACUNU KAZANI. Not: bazı milletlerin birim resimleri (ör. İngiliz köylü) daha büyük çizilmiş, adın üstüne biniyor; B7 birim yenilemesinde düzelecek
- [x] A12. 2.02: oyuna geri dönme. Kurucu ve tek oyunculu oyun 5 sn'de bir cihaza kaydedilir; sayfa kapanıp açılınca "↩️ Oyuna dön" ile kaldığı yerden sürer, oda aynı kodla açılır, misafirler kendiliğinden bağlanır. Misafir oyun içinde koparsa ilk deneme doğrudan, sonra sunucu aktarması
- [x] A14. 2.03: "Açık Oyunlar" listesi. Kurucu lobi açıkken odasını 3 sn'de bir sunucu aktarmasından duyurur (gerçek IP gönderilmez, türetilmiş ağ kodu). Liste: 📶 Aynı ağda üstte, 🌍 Diğer açık oyunlar altta; gizli oda görünmez, parolalı oda 🔒. Oyun başlayınca listeden kalkar. Eski doğrudan arama da paralel çalışır
- [x] A15. 2.04: Kudret Macunu Kazanı'nın yeni görseli bütün milletlerde (milletten bağımsız)
- [x] A19. (2.13) Ev düğmesi çoklu köylü/İnşa Et'te soluk: Merkez'in nüfus dolu Köylü düğmesinden kalan soluk işaret siliniyor. Dağ cebi: birimler iki dağın köşesinden çapraz geçip kapalı cebe girmiyor; cepte kalan birim en yakın dışarı kareye alınıyor. Düz görünümde aynı sıradaki birim dağın önünde çiziliyor
- [x] A18. Bina kurarken onay düğmesi yer seçilene kadar gri kalıyordu: artık seçili köylüye en yakın uygun yer önerilir, onay hemen parlak (ev, ekonomi, askeri, savunma, tarla/fidanlık/maden; duvar ve kapı hariç) (2.11). Bütün menüler tarandı: diğer gri düğmeler gerçekten kullanılamaz durumda (kilitli bina, boş sıra, işsiz yok)
- [x] A17. Varsayılan atlının koşu (saldırı da bunu kullanır) ve ölüm sayfalarında komşu kareden taşan kopuk kuyruk parçaları silindi; aynı temizlik inşaatçı ölüm, okçu GB yürüyüş, koçbaşı sayfalarında (2.08, tools/sprites/clean_sheets.py)
- [x] A16. Varsayılan surlarında hilal yerine zambaklı kalkan (takım renginde); tek atlas walls/default_atlas.webp (2.06). Osmanlı hilali, diğer milletler kendi bayrağını korur
- [x] A13. Varsayılan değirmenin çatısı tamamen mavi (2.07; mevcut görsel üzerinde düzenletildi)
- [ ] A5. Kudret Macunu: çok oyunculuda maç başına depodan çekme sınırı (rakam kullanıcıdan) — SONRAYA BIRAKILDI

## B. Görsel yenileme (yalnız düz görünüm)
- [x] B1. Sanat yönetmeni skill'i: stil rehberi (dönem, kamera, ışık, gölge, ölçek, millet paletleri) — hazırlandı, kaydetmek kullanıcıda
- [x] B2. Deneme resimleri onaylandı (art/deneme_b2): köylü tamam; çim tamam (3-4 varyasyon); tarla çitsiz; kamera = B, kamera_referans.png açısı (önden-sol çapraz); kışla deneme olarak kullanılabilir ama her millete yeniden tasarlanacak (kubbe/hilal yalnız Müslüman milletlerde)
- [ ] B3. (Seri 1a istemi verildi; çim 4 çeşit 1.94'te; tarla/fidanlık 1–5 (1. seviyeler 5 sıralı yeniden çizildi) 1.95'te test oyununda) Kalan: Zemin: 3 boyutlu, dikişsiz çim/toprak/kaya/su kenarı/kum dokuları; binalar ve birlikler için temas gölgesi
  - [x] 2.29: tepe, dağ zemini, su, yol dokuları düz görünümde (tools/sprites/ground_tex.py: 2x2 ızgarayı keser, dikişsiz yapar). Kalan: kum, temas gölgesi
  - B3 istemi verildi 13.12: 2 resim, her biri 2x2 dikişsiz doku (tepe çimi x2, kayalık zemin x2, toprak yol x2, su x2). Arazi türleri: 1 tepe, 2 dağ zemini, 3 su, 4 köprü (kodla), 5 yol. Temas gölgesi kodla
- [ ] B4. (Seri 1b: 14 bina 1.95'te test oyununda, takım rengine boyanıyor; ahır at nalı simgesiyle yeniden çizildi) Kalan: maden 5 yön (B5) Varsayılan milletin bütün binaları 3 boyutlu, kareye oturan (tarla/fidanlık/maden dahil: çit, yükselen ekin, gölge)
- [x] B4b. Varsayılan ibadethane nötr tapınak (görsel 1.95). Birim adları 2.05'te: Rahip → İbadetçi, Şaman → Cinci
- [x] B5. Maden yönü (1.99): açık tarafı en yakın kendi taş ocağına bakar; 5 seviye × 8 yön (mevcut = güney, 4 yön çizildi, 3 yön aynalandı); taş ocağı yoksa güney
- [x] B6. Diğer 8 milletin binaları kendi mimarileriyle (millet millet paketler) — 2.28'de hepsi tamam
  - [x] B6a. Osmanlı (2.23; Merkez büyük resimden, diğerleri ChatGPT'nin katalog resminden kesildi, evler biraz büyütüldü — istenirse büyük tek tek yeniden çizdirilir; Osmanlı'da da mavi sancaklar takım rengine boyanıyor): Merkez, Kışla, Okmeydanı, Ahır, Tophane, Kule, Cami, Ev 1–3. Değirmen/kereste/taş ocağı/tesisler zaten var. Takım rengi: kraliyet mavisi sancak/bayrak → oyun boyar (Osmanlı için de tintBlue açılacak)
  - [x] B6b. İngiliz (2.24; kesme: python3 tools/sprites/building_sheet.py <millet> <resim> adlar...). Değirmen/kereste/taş ocağı kendi çizilene kadar Varsayılan'ınki (Osmanlı'nınki hilalli)
  - [x] B6d. Fransız (2.25; 13 bina, değirmen/kereste/taş ocağı dahil)
  - Yöntem (2.25): kaynaklar assets/south_src/<millet>/<ad>.webp; python3 tools/sprites/pack_south.py hepsini assets/sprites/<millet>/south/pack.webp yapar ve index.html SOUTHPACK'e konumları yazar (artifact 512 dosya sınırı). Kendi binası olmayan millet: tarla/fidanlık/maden Osmanlı'nınki, değirmen/kereste/taş ocağı Varsayılan'ınki, diğerleri eski atlas
  - [x] B6c. Osmanlı ve İngiliz'e yeni kameralı değirmen, kereste atölyesi, taş ocağı (2.26)
  - [x] B6e. Alman (2.26; 13 bina). Not: Tophane duvarında küçük zambak oyması var (Fransız motifi), istenirse yeniden çizdirilir
  - [x] B6f. İspanyol ve Yunan/Bizans (2.27; 13'er bina). Not: İspanyol kışla, taş ocağı ve değirmenin çan kemerinde küçük haç var
  - [x] B6g. Arap (2.28; 26'lık karma resimden, küçük kaynak: kule ve evler biraz yumuşak, istenirse büyük yeniden çizdirilir) ve Mısır/Memluk (2.28; ikinci denemede Arap'tan farklı: kesme taş, siyah-beyaz ablak, sarkıtlı kapı, katlı minare; binalar uzun)
- [ ] B7. Birlikler: referans beden SABİT kalır; her millete dönemine uygun kıyafet/zırh/silah giydirilir; animasyon sayfaları
  - [x] B7a sonucu (2.30): ChatGPT 4 sayfa verdi (2 farklı şapka); kasketli takım kullanıldı. Araç: python3 tools/sprites/unit_sheet.py <çıktı> <ref> 100 120 0:<durma> 5:<yürüme> — kareleri Osmanlı karelerinin boyuna ve ayak noktasına hizalar. Kaynaklar assets/unit_src/. Kalan durumlar (toplama, yük taşıma, inşaat, ölüm) şimdilik durma/eski görsel
  - [x] B7a. İngiliz köylüsü TAMAM (2.31): 10 sayfa (durma, yürüme, 3 toplama, inşaat, 3 yük, ölüm). Yöntem: Osmanlı sayfalarını tek numaralı resimde gönder, 'aynı sohbet, aynı kıyafet' iste; unit_sheet.py ile hizala (ölüm: 45:<resim>:1). Sıradaki: diğer 6 milletin köylüsü, sonra asker/okçu/atlı. Eski not: İngiliz köylüsü durma + yürüme. Referans: Osmanlı köylüsü sayfası assets/sprites/ottoman/extra/villager.webp (100x120 kare, 8 sütun; her durum 5 satır K, KD, D, GD, G; batı aynalanır). ChatGPT aynı ızgarayı yalnız kıyafeti değiştirerek yeniden çizer
  - [x] Fransız köylüsü (2.33, yürüme dahil; yürürken kazma yok). Araç: python3 tools/sprites/villager_build.py <millet> [idle]
  - [x] Alman köylüsü (2.34)
  - [x] İspanyol köylüsü (2.35)
  - [x] Yunan köylüsü (2.36)
  - [x] Arap köylüsü (2.37; odun sayfasında kütük var)
  - [x] Mısır köylüsü (2.38) (her millete ayrı sohbet, tam istem)
  - [x] Birim sayfaları millet paketlerinde (2.39, tools/sprites/pack_units.py): Claude sayfası 512 → 197 dosya
  - [x] B7b. Askerler (piyade; Osmanlı 2.40, İngiliz 2.41, Fransız 2.42, Alman 2.43, İspanyol 2.44, Yunan 2.45, Arap 2.46, Mısır 2.47 HEPSİ TAMAM; tools/sprites/soldier_build.py, mavi kuşak takım rengine boyanır): 4 sayfa (durma, yürüme, saldırı 5×8; ölüm 1×8), köylü ızgarası. Sıra: Osmanlı, İngiliz, Fransız, Alman, İspanyol, Yunan, Arap, Mısır. Kodda XANIM attack seti eklenecek
  - [x] 2.63: tools/sprites/matte.py: iç beyaz boşluklar (at bacak arası) ve kenar beyaz halesi temizlenir; bütün birim sayfaları yeniden kuruldu
  - [x] B7e. Atlı okçular: İngiliz 2.63, Osmanlı 2.64 (eski görünüm), Fransız/Alman 2.65, İspanyol/Yunan/Arap/Mısır 2.66 HEPSİ TAMAM; İspanyol, Yunan, Arap, Mısır bekliyor
  - [x] B7f. Mancınık (8 millet; topçulu yeni tasarım. 2.70: Osmanlı, İngiliz, Fransız, Alman tamam; 2.71: İspanyol (yıkılış hareketsiz, sonra yenilenebilir). 2.72: Yunan (proje ile, yıkılış hareketli). 2.73: Arap (2.75: atış part 2 yenilendi, tamam). 2.74: Mısır (2.76: atış part 2 yenilendi). 8 millet tamam, ChatGPT Projesi ile millet başına ayrı sohbette yeniden üretilecek)
  - [x] 2.67: ilk açılışta eski görünüm sorunu: birim sayfaları yalnız oyundaki milletler için yüklenir, Başlat'ta 'Yükleniyor' çubuğu resimler bitene kadar bekler
  - [x] 2.77: beyaz temizliği yenilendi (matte.py): bacak/ip arası beyaz boşluklar, yer gölgesi ve kenar halesi; 8 milletin bütün birim sayfaları yeniden kuruldu (İngiliz köylüsü dahil)
  - [x] 2.87: bütün insansı birimler aynı boyda (≈1,1 karo): piyade, köylü, lanetçi, İmam aynı ölçek; atlı binicisi ve topçular millete göre ölçülüp ayarlandı (index.html HUMH, HSC). Kafa oranı farkları çizimden, ölçekle düzelmez
  - [x] B7c. Okçular (Osmanlı 2.48, İngiliz 2.49, Fransız arbaletçi 2.50, Alman 2.51, İspanyol 2.52, Yunan 2.53, Arap 2.54, Mısır 2.55 HEPSİ TAMAM; XANIM wu: okun çıktığı an), B7d. Atlılar: Osmanlı sipahi 2.56, İngiliz 2.57, Fransız 2.58, Alman 2.59, İspanyol 2.60, Yunan/Arap/Mısır 2.61 HEPSİ TAMAM; 2.62 atlılar %25 büyütüldü (köylünün 1,55 katı); 2.59: sayfa başına ölçek mızraksız etkin boydan (tools/sprites/cavalry_sheet.py, kare 220x200, sayfa başına sabit ölçek)
- [x] B4c. Kamera açısı: 3 ev, değirmen, oduncu ve taş ocağı önden açıyla yeniden çizildi (1.97). Ahır olduğu gibi kaldı
- [x] A6. Güçlü/zayıf göstergesi (1.95): üretim düğmesinin solunda ayrı şerit, resim yerine yeşil/kırmızı özgün simgeler (çapraz kılıç, yay, mızrak, top); görselin üstüne binmiyor
- [x] A7. 1.96: güç simgeleri adın üstünde küçük satır (düğme genişliği değişmez); menü kutusu sabit boyut (168px); test geri alma düğmeleri menünün dışında; tarla/fidanlık/maden "kalan" yazısı kaldırıldı; başak ve fidanlar 1.2x uzun; binaların içindeki beyaz boşluklar temizlendi
- [x] A8. 1.97: bilgi yazıları (tarla kalan, üretim durumu, seviye) menünün dışında, menünün üstünde 3 sn görünüp kayboluyor; menü yüksekliği içerik kadar (üretim 108px, eskiden 128/168), genişlik sabit
- [x] A9. 1.98: fidanlık ve taş madeninde kahverengi toprak kaldırıldı, altta oyunun çimi görünüyor (tarla toprağı kaldı)
- [x] B8. Emojiler yerine resimli simgeler (kaynaklar, düğmeler, 🔥🍆 efektleri, Kudret Macunu Kazanı)
  - [x] 2.21: 24 çerçevesiz simge oyunda (kesme: tools/sprites/ui_grid.py <resim> 4 3 adlar...). Kaynak simgeleri bedellerde ve üst çubukta, menü düğmeleri, alt çubuk, kafatası/ateş/grupla, ayarlar, tam ekran
  - [x] 2.22: haritada taşınan yük ve kazan yedek ateşi resimli (drawEmo eşlemesi MAP_EMO)
  - Bilgi/mesaj yazılarındaki emojiler bilerek bırakıldı
  - Resim 1: 1 yiyecek 🍞, 2 odun 🪵, 3 taş 🪨, 4 Kudret Macunu 🍆, 5 Sat 💰, 6 Geri ↩️, 7 Seçimi kaldır ✖️, 8 Saklan 🔔, 9 İşe dön 🔕, 10 Temizle 🧹, 11 İptal 🚫, 12 Kaldır 🗑️
  - Resim 2: 13 GİT/Toplanma 🚩, 14 Propaganda 📜, 15 Depola 📥, 16 Depodan al/Çıkar 📤, 17 Grupla 🔢, 18 Onar 🔧, 19 Öldür 💀, 20 Ateş 🔥, 21 İnşa Et 🔨, 22 Ekonomi 🪙, 23 Ayarlar ⚙️, 24 Tam ekran ⛶
- [x] B9. Geliştirme düğmesi görselleri (2.16: bütün milletler, Osmanlı dahil, aynı ortak simgeleri kullanır; 2.17: mücevherin üstüne oyun seviye renginde rozet ve rakam çizer, ChatGPT istemleri mücevherli kalır) (amblem tarzı, ahşap zemin + altın çerçeve; seviye = rozet rengi: 1 bronz, 2 gümüş, 3 altın, 4 mor, 5 elmas). Osmanlı kullanıcının çizdirdiği lale çerçeveli 4 simgeyi kullanır, diğer milletler tarafsız çerçeve
  - [x] B9a. Grup 1 (2.07): Araştırmalar, Seviye (Sv2 bronz, Sv3 gümüş, Sv4 altın, Sv5 elmas), Yükselt (bölünmüş kart ve ev kademesi) görselli; tek atlas assets/sprites/ui/icons.webp. Osmanlı lale çerçeveli simgeleri kullanır
  - [x] B9b. Grup 2 (2.12): Kışla Saldırı 5 + Zırh 4, Kule Sur 1 + Menzil 4 = 14 (ChatGPT tek resimde ızgara olarak verdi). Resimli kartta soluk rakam ve tik yok; kart bir sonraki seviyenin simgesini gösterir, en üstte son simge. Not: ChatGPT bir mesajda en fazla 6–7 görsel üretiyor, istemler buna göre bölünecek
  - [x] B9c. Grup 3 (2.14): Ok Meydanı Ok 5 + Zırh 4 + Menzil 4 = 13. Yöntem: ChatGPT'den TEK resimde ızgara iste (sıra başına 4–5 simge, geniş beyaz boşluk); kaynaklar assets/ui_src/<ad>.webp, atlas: python3 tools/sprites/build_ui_atlas.py
  - [x] B9d. Grup 4 (2.15; kesme aracı: python3 tools/sprites/ui_sheet.py <resim> ad1 ad2 ...): Ahır Saldırı 5 (mızrak) + Zırh 4 (at başlığı) + Menzil 4 (nal ve ok) = 13. Osmanlı Menzil'de kendi sahne kartlarını korur
  - [x] B9e. Grup 5 (2.16): Tophane Barut 5 (gülle, fıçı) + Zırh 4 (top tekerleği) + Menzil 4 (top ve gülle yayı) = 13
  - [x] B9f. Grup 6 (2.17): Merkez Toplama 5 + Saldırı Menzili 4 = 9
  - [x] B9g. Grup 7 (2.18; Eğitim kum saati, İnşaat çekiç ve tuğla, Sepet sepet): Merkez Sepet 2 + Eğitim 4 + İnşaat 4 (kullanıcının çekiç-keski simgesi temel) = 10
  - [x] B9h. Grup 8 (2.19): Değirmen, Kereste, Taş Atölyesi Verim 5'er = 15
  - [x] B9i. Ev kademesi 2 görsel (2.20; düğme artık simgeli kart: Kademe 1/2). Not: kullanıcı simge setlerinin tek istemde, ardışık resimler olarak verilmesini istiyor
  - [x] B9j. Kod: araştırma kartlarında ve seviye düğmesinde emoji yerine seviyeye göre görsel (RIMG sistemi var; Osmanlı Atlı Menzil sahne kartları 4 adet zaten oyunda)

## C. Milletlerin özel birimi ve gücü (etkiler aynı, görsel ve hikâye millete özgü)
- [x] C1. Liste onaylandı (15.12.2026; etkiler her millette aynı: özel top = Şahi Topu, lanetçi = Şaman, güç = gökten alan saldırısı):
  Osmanlı: Şahi Topu, Şaman, Zümrüdüanka'nın ateş tüyleri ·
  Mısır (Memlük): Neft mancınığı, Şaman (Kıpçak kökeni), Ra'nın güneş ışını ·
  Arap: Fas Topu (Saadi, 1578), Remmal (kum falcısı), Rukh kuşu ·
  Alman: Faule Mette (1411), Hexe (cadı), Vahşi Av (Wilde Jagd) ·
  İngiliz: Harfleur bombardası (1415), Kurnaz Kadın, Kızıl Ejderha (Tudor) ·
  Fransız: Bureau bombardası, Simyacı (Flamel), Mélusine'in fırtınası ·
  İspanyol: Granada lombardası, Toledo büyücüsü, Herkül'ün taşları ·
  Yunan (Bizans): Rum ateşi sifonu, Bizans müneccimi, Zeus'un yıldırımı ·
  Varsayılan: sevimli dev top, Cinci, meteor yağmuru
- [x] C2. Güç sistemi (2.78): Merkez ve İbadethane 6. seviye (standart bedel); Merkez araştırmaları bitince 5 kartın yerine tek geniş güç düğmesi. Bedel 40.000🍞 40.000🪵 20.000🪨, bekleme 3 dk, 8 karelik alan (yarıçap 4): binalar canının yarısı kadar hasar, düşman birimlerin %80'i ölür, kalan %25 canla kalır. Efekt geçici (millet simgesi gökten düşer)
  - [ ] Yapay zekâ gücü kullanmıyor (istenirse eklenir)
- [x] C1 kodu (2.79): özel top (Tophane Sv5) ve lanetçi (İbadethane) her millette, adlar millete özgü; görseller gelene kadar topçu/rahip görünümü
- [ ] C3. Özel birim ve güç görselleri (millet başına; 2.80: Arap Remmal; 2.81: Alman, İngiliz, Fransız, İspanyol, Yunan lanetçileri ve 7 milletin güç efekti (tools/sprites/power_strip.py). 2.82: Osmanlı gücü. Kalan:, Mısır şamanı, bütün SIEGE): ChatGPT projesi "özel birimler"; her millet 2 sohbet: <MİLLET> SIEGE (7 sayfa), <MİLLET> MAGE (4 sayfa + 1 güç şeridi); Osmanlı yalnız OTTOMAN POWER

## D. İleride
- [ ] D1. Baklava görünüm için yeni çizimler
- [ ] D2. Demirci ve Teknoloji Kışlası'nı yeniden değerlendir
- [ ] D3. Milletlerin oynanışı da farklılaşsın (uzun iş)
- [ ] D4. "Oyun fabrikası" skill zinciri: tarifle benzer oyunu sıfırdan kurma

## E. Mağazalara yükleme (en son, oyun tamamlanınca)
- [ ] E1. Yeni oyun adı: "Age of Emojies" Microsoft'un "Age of Empires" markasına çok benziyor; mağaza reddi/kaldırma riski. Ayırt edici bir ad seçilecek (kullanıcı)
- [ ] E2. Apple Developer Program üyeliği: yıllık 99 USD; iPhone/iPad'deki Apple Developer uygulamasından; iki adımlı doğrulama, gerçek ad. Libya'dan kabul edilip edilmediği başvuruda görülecek (kullanıcı)
- [ ] E3. Google Play Console hesabı: tek sefer 25 USD; kimlik doğrulama (kullanıcı)
- [ ] E4. Oyunu uygulama kabuğuna koyma (Capacitor); oyun dosyaları uygulamanın içinde, internetsiz açılır (Claude)
- [ ] E5. Android derlemesi: GitHub Actions'ta ücretsiz (Claude)
- [ ] E6. iPhone derlemesi bulutta (Mac yok): GitHub Actions macOS (depo açık, ücretsiz) ya da Codemagic (ayda 500 dk ücretsiz, hesap gerekir). İmza için App Store Connect API anahtarı (kullanıcı iPad'den oluşturur, Claude adım adım anlatır)
- [ ] E7. Mağaza malzemeleri: simge (1024), ekran görüntüleri, açıklama, gizlilik politikası sayfası (GitHub Pages'te, Claude), yaş sınıflandırması ve veri güvenliği formları (cevapları Claude hazırlar, kullanıcı doldurur)
- [ ] E8. Google Play kapalı test: en az 12 test kullanıcısı 14 gün kesintisiz (yeni kişisel hesap şartı); sonra yayına çıkma başvurusu
- [ ] E9. App Store incelemesine gönderme (TestFlight ile önce kendi cihazında dene)
- Not: Başvurudan önce görsel yenileme ve emojilerin yerine özgün simgeler (B8) bitmiş olmalı; Apple yarım ya da sadece web sitesi açan uygulamaları kabul etmiyor. Ücretsiz ara çözüm: Safari'de "Ana Ekrana Ekle"

## Bekleyen görsel düzeltmeleri (en sonda tek istemde)
- [x] İngiliz SIEGE: 3 ve 5 yenilendi, oyunda (2.89)
- [x] Alman SIEGE: 5 tekerlekli arabayla yenilendi, oyunda (2.92)
- [x] Yunan SIEGE: tek tasarımla (Rum ateşi sifonu arabası) yenilendi, oyunda (2.91). Duruş part 1 gelmedi: hareket part 1'in ilk karesinden durağan yapıldı. Not: GD atışında alev nozülden sola akıyor (çizim hatası)
- [x] Varsayılan SIEGE: 7 sayfa yenilendi, oyunda (2.90). Not: 6 (atış part 2) KD satırlarında topçu başlıkları sarığa benziyor, 7'de bir topçu krem başlıklı
- İsteğe bağlı: İspanyol mancınık yıkılışı hareketsiz; İngiliz mancınık duruş part 2 kalkanında hilal

## 2.93 (16.12) kullanıcı listesi
- [x] Çift dokunuş: topçu, mancınık ve özel top birlikte seçilir (aynı görünüyorlar)
- [x] Bina yerleştirme ekranın ortasından başlar; yer ekranda değilse kamera oraya gider
- [x] Eğitimde millet seçimi
- [x] Alt menü çerçevesi kaldırıldı, düğmeler ortada toplu
- [x] Kuşatma birimleri dağı yıkar (dağ karosu 3000 can; dağa dokun → kuşatma birimleri gider ve vurur; çok oyunculuda TD ile eşlenir)
- [x] Duvar yükseltmesi (Sur) duvarda; kulede Menzil + yeni Ok ve Zırh
- [x] Saldırı uyarısına boru sesi (konuşma sesi iOS'ta güvenilmez)
- [x] Üst çubuk: uygulama içinde (iframe) 34 px aşağı, uygulamanın bulanık başlığının altında kalmasın. Kullanıcıdan teyit bekleniyor
- [x] Gözcü düğmesinde kartal resmi
- [x] "Açık Oyunlar" → "Lokal Oyuna Bağlan"
- [x] 2.94: diğer milletlerin köylüleri küçük ve kaymış çiziliyordu (Osmanlı köylüsünün 240x240 kare boyutunu kopyalıyorlardı) → 100x120
- [x] 2.94: dağa vuran kuşatma birimi dağa döner; hasarlı dağın üstünde can çubuğu (çok oyunculuda MH ile eşlenir)

## 2.95 (16.12)
- [x] Merkez yıkılınca oyun durmaz: kale paketi bir köylüde (📦). Köylüyü götürüp "Kaleyi buraya kur" ya da köşedeki 🏰 düğmesiyle yer seç; birim oraya gidip kurar. İlk yeniden kurma bedava, sonrakiler her kaynaktan 10 bin. Bütün birimler ölünce yenilir
- [x] Nüfus: yaya 1, atlı 2, topçu/mancınık 3, özel top 4, kartal 0
- [x] Çift dokunuş yine cinse göre; Varsayılan topçusunda takım renkli bayrak (mancınıktan ayırt)

## 2.96 (16.12)
- [x] Osmanlı köylüsü: Meshy API ile riglendi, kütüphaneden gerçek hareketler (Idle, Casual Walk, Heavy Hammer Swing → odun/taş/inşa, Male Bend Over Pick Up → ekin, Carry Heavy Object Walk → taşıma, Dying Backwards → ölüm). Kaynak: assets/unit_src/ottoman/3d/villager_anim.glb, araç: tools/sprites/render3d_villager.html (?glb=...). Meshy kredisi: rig 5 + animasyon 21
- [x] 2.97: Osmanlı yeniçerisi 3B (ChatGPT A-poz → Meshy API: model 30 + rig 5 + hareket 18 kredi). Hareketler: Idle, Casual Walk, Right Hand Sword Slash, Dying Backwards; yatağan elde (araçta 'sword'). Ölçek baş kemiğine göre (?hy=1.1536) köylüyle aynı boy. Araç: tools/sprites/render3d_villager.html?glb=..&unit=soldier&hy=1.1536
- [x] 2.98: Osmanlı okçusu 3B (yeşil kaftan; model 30 + rig 5 + hareket 15 kredi). Hareketler: Idle, Casual Walk, Archery Shot 1 (?ay=1.5708), Dying Backwards; yay sol elde. Araç: render3d_villager.html?glb=okc5&unit=archer&hy=1.1536&ay=1.5708
- [x] 2.99: Osmanlı imamı 3B (model 30 + rig 5 + hareket 27 kredi). Hareketler: Idle, Casual Walk, mage_soell_cast (şifa: asayı kaldırır), Dying Backwards; altın hilalli asa sağ elde, her karede dik. Araç: render3d_villager.html?glb=imam&unit=priest&hy=1.1536, sayfa: tools/sprites/sheet3d.py
- [x] 3.00: Osmanlı şamanı 3B (eski 2D tasarıma göre; model 30 + rig 5 + hareket 18 kredi). Hareketler: Idle, Casual Walk, Charged_Spell_Cast (güçsüzleştirme), Dying Backwards; hilal-yıldızlı, boncuk ve tüylü asa sağ elde. Kaftan kraliyet mavisi → tint:true ile takım rengi (sayfada mavi ton 222°'ye çekildi). Araç: render3d_villager.html?glb=saman&unit=shaman&hy=1.1536
- [x] 3.01: İmamda asa yerine eskisi gibi sağ elde kitap, sol elde tesbih (yeniden çizim, kredi yok). Boylar: diğer milletlerin asker/okçusu 2.97–2.98'den beri Osmanlı h'sini kopyalayıp %20 büyük çiziliyordu → HUMH.soldier/archer. Osmanlı 3B asker, okçu, imam, şaman başlık dahil köylü boyuna (172 px) ayarlandı.
- [x] 3.02: Yeniçeri, okçu, imam, şaman OYUNDAKİ ESKİ RESİMLERİNDEN (yeni ChatGPT sohbeti, yalnız eski resim) A-pozda yeniden çizildi ve 3B yapıldı (~190 kredi). Kural: yeni birim tasarlanmaz, eski oyun resmi temel alınır; Meshy'den önce eskisiyle yan yana kontrol + kullanıcı onayı. Boy: sayfada başlık dahil 172 px (sheet3d.py 4. parametre ölçek), çizim ölçeği köylüyle aynı. Şamanda takım rengi yok (eskisi gibi).
- [x] 3.03: Osmanlı sipahisi 3B: eski resimden binici (A-poz) ve at (yandan) ayrı çizdirildi; at Meshy'de dört ayaklı rig (animation_type quadruped; horse_Idle/Walk/Canter), binici Chair_Sit_Idle_M ile eyere oturtuldu, mızrak saplama elle (THR). Araç tools/sprites/render3d_cavalry.html + cav_sheet3d.py (380x256 hücre). ~88 kredi. Sırada atlı okçu.
- [x] 3.04: Osmanlı atlı okçusu 3B (eski resimden binici + at; ~88 kredi). Yay sol elde, kiriş çekme ve ok atışı elle (c3.html?unit=ha, SH tablosu); ok 6. karede (wu 0.72). Osmanlı'nın bütün insan ve atlı birimleri 3B oldu; kalan: mancınık, Şahi.
- [x] 3.05: Telefonda "Yükleniyor 4/15" ekranında takılma: 3B sayfalar ~11 MB → webp kalite 78 ile küçültüldü; yükleme bekleme sınırı 45 sn → 10 sn (kalan resimler arkada iner, o arada birim eski/emoji görünebilir).
- [x] 3.06: Kullanıcı: mızrak ve yaylar görünmüyordu. Sipahi: sağ kol dışarı, mızrak öne eğik (restArm, st 0.22). Okçu ve atlı okçu: yürürken/dururken yay sağ elde, dünyaya göre dik, çapraz (byw 0.6), kalın. Oyunda 8 yön denetimi: /tmp/wv/dirs8.py.
- [x] 3.07: Kullanıcı: atlılardaki binici köylü boyunda olsun, at da aynı oranda büyüsün (at+binici köylüden uzun). Binici yüzü köylünün ~%75'iydi → Osmanlı sipahi ve atlı okçu oyunda 1.25 kat (CAVS) büyütüldü; yeniden çizim yok.
