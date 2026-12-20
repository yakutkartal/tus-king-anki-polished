# `tus_king` (v1.6) Anki Destesi Kalite ve Tutarlılık Denetim Raporu

**İncelenen Kaynak:** `jewelerrepulsive/tus_king` — Sürüm `v1.6` (`tus_king_15.11.26_v1.6.apkg`)  
**Genel Ölçek:** `20.276` not · `30.896` kart · `340` alt deste · `1` aktif not tipi (`TUS_OpenSource_Cloze`) · `0` medya/görsel dosyası (`media = {}`)  
**Örneklem Yöntemi:** İşletim sistemi rastgele üreteci (`SystemRandom`) ile birbiriyle örtüşmeyen **10 derin inceleme kartı** + **20 tasarım/düzen tutarlılık kartı** (toplam **30 benzersiz kart**).

> [!NOTE]
> **Anki Kural Referansı:** Anki/aralıklı tekrar literatüründeki standart kaynak Piotr Wozniak'ın **"Bilgiyi Formüle Etmenin 20 Kuralı" (SuperMemo 20 Rules)** ve modern tıbbi Cloze kart ilkeleridir (minimum bilgi ilkesi, atomiklik, bağlam ipucu, belirsiz/çok cevaplı boşluklardan kaçınma, ipucu sızıntısı yasağı, görselleştirme, yanlış/çelişkili bilgi yasağı). Değerlendirme bu ilkeler temel alınarak yapılmıştır.

---

## Yönetici Özeti

| Boyut | Sonuç | Temel Bulgu |
| :--- | :---: | :--- |
| **Tıbbi Doğruluk** | **Riskli** | İlk 10 kartta **2 ciddi tıbbi/TUS hatası** (biri kendi arka yüzüyle çelişen ağır halüsinasyon), ek 20 kartın arka yüzlerinde **2 ciddi tıbbi hata daha** (Nelson sendromu, Zenker patofizyolojisi) saptandı. |
| **Anki Kart Kuralları** | **Orta-Zayıf** | Ön yüzler genelde kısa olsa da; jenerik/hatalı cloze ipuçları (ilaca `"Pediatrik sendrom / Bulgular"` denmesi), çift hedefli veya ucu açık boşluklar, ön yüzü tekrar eden arka yüzler ve **sıfır görsel** kullanımı yaygın. |
| **TUS Mantığı & Sınıflandırma** | **Zayıf** | İlk 10 kartın **3'ü (%30)**, ek 20 kartın **6'sı (%30)** tamamen ilgisiz alt destelere düşmüş (örn. Osteomalazi/Rikets → Psikiyatri; Sifiliz/Jarisch-Herxheimer → Üriner İnkontinans). |
| **Tasarım & Düzen Tutarlılığı** | **Yüzeyde Düzenli, İçeride Tutarsız** | Dış HTML çerçevesi ve renk paleti %100 aynı görünse de; `🧠 Kodlama / İpucu` bölümü (%30), kalın madde başlıkları (%35), noktalama, ipucu (hint) standardı, detay derinliği ve etiketleme (%15 boş) belirgin biçimde tutarsız. |

---

## Bölüm 1: Rastgele 10 Kartın Detaylı İncelemesi

### 1. Kart — `TK-KAD-ABBB3D4F` (Aktif Cloze: `c1`)
- **Deste:** `10_Kadin_Dogum :: 05. Obstetrik :: 02. Abortus, Ektopik Gebelik, Kanamalar, Preeklampsi...`
- **Ön Yüz:** *"Yirmi gebelik haftasından önce intrauterin fetal kardiyak aktivitenin olmadığı, ölü dokunun atılmadığı ve serviksin kapalı olduğu durum `{{c1::missed abortus::Klinik tanı}}` olarak adlandırılır ve en korkulan komplikasyonu `{{c2::dissemine intravasküler koagülasyon::Komplikasyon}}` tablosudur."*
- **Arka Yüz Özeti:** *"Retike kalan ölü fetal dokudan salınan tromboplastinler..."* · Çeldiriciler: Abortus insipiens, Komplet abortus.
- **Tıbbi Değerlendirme:**
  - Temel tanım ve DİK komplikasyonu doğru (nüans: DİK özellikle 2. trimesterde ve >4–5 hafta retansiyonda belirgindir).
  - **Dil/Terim Bozulması:** Arka yüzde **"Retike kalan"** yazılmış; doğrusu **"retine kalan"** (veya uterusta alıkonan/retansiyona uğrayan) olmalıdır.
- **Anki Kuralları:** `c1` sorulurken cümlenin sonunda `dissemine intravasküler koagülasyon` açıkta durduğu için **ipucu sızıntısı (cue leakage)** oluşturur ve aktif hatırlamayı aşırı kolaylaştırır.
- **TUS Mantığı:** Yüksek verimli klasik bilgi ve doğru deste. Ancak TUS'un asıl çeldiricisi olan **abortus imminens** (serviks kapalı + canlı fetüs) yerine komplet abortus konulması eksik kalmış.

---

### 2. Kart — `TK-FAR-99B2F207` (Aktif Cloze: `c1`) — 🚨 CİDDİ HATA
- **Deste:** `11_Kucuk_Stajlar :: 01. Nöroloji :: 03. Demiyelinizan (MS), Nöromüsküler Kavşak (MG) ve Periferik Sinir (GBS, ALS) Hastalıkları`
- **Ön Yüz:** *"`{{c1::Lakosamid::İlaç / Reseptör / Etki}}`, sodyum kanallarını yavaş inaktivasyon ile bloke ederek `{{c2::nöropatik ağrı::Endikasyon}}` tedavisinde kullanılan bir antiepileptiktir."*
- **Arka Yüz Özeti:** Rufinamid (Lennox-Gastaut), Ezogabin (K+ kanal aktivatörü).
- **Tıbbi & TUS Hatası (Kritik):**
  - Lakosamid'in FDA/EMA onaylı ve TUS'ta sorulan ana endikasyonu **fokal (parsiyel) başlangıçlı nöbetler** (ve primer jeneralize tonik-klonik nöbetlerde ek tedavi) şeklindedir. **Diyabetik nöropatik ağrı için FDA onayı reddedilmiştir** (yalnızca off-label araştırılmıştır). Nöropatik ağrıda klasik TUS antiepileptikleri **gabapentin, pregabalin** (ve trigeminal nevraljide **karbamazepin/okskarbazepin**)'dir. `c2` doğrudan öğrenciye yanlış bilgi ezberletir.
  - Çeldiricide geçen **Ezogabin (Retigabin)** retinal/kutanöz pigmentasyon nedeniyle 2017'de piyasadan çekilmiştir; not düşülmemiş.
- **Yanlış Deste:** Farmakoloji üretimi (`TK-FAR`) bir antiepileptik kartı, Nöroloji'nin `Epilepsi` destesi dururken **MS / MG / GBS / ALS** destesine atılmış (otomatik sınıflandırıcı `"nöropatik ağrı"` ifadesini periferik sinir sanmış görünüyor).
- **Anki Kuralları:** `::İlaç / Reseptör / Etki` şablon ipucu aşırı geniş; ayrıca ön yüzde yanlış endikasyon (`nöropatik ağrı`) görünmesi `c1` sorulurken kullanıcıyı yanlış ilaca yönlendirir.

---

### 3. Kart — `TK-KUC-267F1845` (Aktif Cloze: `c2`) — 🚨 YANLIŞ DESTE
- **Deste:** `11_Kucuk_Stajlar :: 03. Psikiyatri :: 02. Anksiyete, OKB, Travma (TSSB), Somatoform, Yeme, Uyku ve Çocuk Psikiyatrisi`
- **Ön Yüz:** *"Erişkinlerde osteoid doku mineralizasyon kusuru nedeniyle kemiklerin yumuşamasına yol açan tablo `{{c1::osteomalazi::Klinik spot kavram}}`, çocuklardaki benzer epifizyal büyüme plak defekti ise `{{c2::rikets::Klinik spot kavram}}` olarak adlandırılır."*
- **Tıbbi Değerlendirme:** Temel tanım doğru. Arka yüzde D vitamini ve kalsiyum anılmış ancak TUS'ta çok sık sorulan **fosfat eksikliği / hipofosfatemik rikets (FGF-23)** mekanizması atlanmış.
- **Yanlış Deste (Ağır Sınıflandırma Hatası):** Osteomalazi ve Rikets kartı **Psikiyatri / Çocuk Psikiyatrisi** alt destesine düşmüş (muhtemelen `"çocuklardaki"` kelimesi yüzünden otomatik etiketleme hatası).
- **Anki Kuralları & TUS Mantığı:** `::Klinik spot kavram` jenerik/faydasız bir hint. `c2` aktifken `osteomalazi` açıkta göründüğü için çok düşük bilişsel zorlukta (TUS ayırt ediciliği düşük, giriş seviyesi).

---

### 4. Kart — `TK-MIK-9F5243E2` (Aktif Cloze: `c1`)
- **Deste:** `04_Mikrobiyoloji :: 02. Gram Pozitif Bakteriler :: 02. Enterococcus, Bacillus, Clostridium...`
- **Ön Yüz:** *"`{{c1::Clostridium botulinum::Mikroorganizma / Virülans / Tanı}}` nörotoksini sinir-kas kavşağında `{{c2::asetilkolin::Nörotransmitter}}` salınımını önleyerek gevşek felç yapar."*
- **Arka Yüz Özeti:** *"Botulinum toksini sinir uçlarından asetilkolin salınımını engelleyerek kas felcine yol açar."* · Çeldiriciler: Tetanoz toksini, Lambert-Eaton.
- **Tıbbi Değerlendirme:** Doğru; ancak TUS'un asıl vurucu mekanizması olan **SNARE proteinlerinin (sinaptobrevin, SNAP-25, sintaksin) çinko-bağımlı endopeptidazla parçalanması** ve **inen simetrik paralizi + antikolinerjik bulgular** arka yüzde bile yok.
- **Anki Kuralları:**
  - **Katma Değersiz Tekrar:** Arka yüz (`TUS Mekanizma & Spot`), ön yüz cümlesini neredeyse kelimesi kelimesine tekrar ediyor.
  - **Şişkin Hint:** `::Mikroorganizma / Virülans / Tanı` — yalnızca etken adı sorulmasına rağmen üç farklı kategori yazılmış.
- **TUS Mantığı:** Konu ve deste doğru, ancak içerik TUS için fazla yüzeysel.

---

### 5. Kart — `TK-MIK-5FF847F5` (Aktif Cloze: `c1`)
- **Deste:** `04_Mikrobiyoloji :: 04. Viroloji :: 01. DNA Virüsleri...`
- **Ön Yüz:** *"Yüzme havuzu salgınlarıyla ilişkili olarak çocuklarda ateş, farenjit ve konjunktivit triadı ile seyreden faringokonjunktival ateşin ana etkeni `{{c1::Adenovirüs serotip 3 ve 7::Mikroorganizma / Virülans / Tanı}}`'dir."*
- **Tıbbi Değerlendirme:** Doğru (Adenovirüs serotip 3 ve 7 faringokonjunktival ateşin klasik TUS etkenidir; 11 ve 21 akut hemorajik sistit).
- **Anki Kuralları (İhlaller):**
  - **Minimum Bilgi İlkesi İhlali (Çift Hedefli Cloze):** Tek `c1` içine hem virüs adı (`Adenovirüs`) hem iki spesifik serotip (`3 ve 7`) gömülmüş. Hint `Mikroorganizma / Virülans / Tanı` olduğu için öğrenci sadece `"Adenovirüs"` mü yoksa serotipleri de mi söylemesi gerektiğini bilemez.
  - **Boş/Tekrarlayıcı Arka Yüz Blokları:** Çeldirici ilk maddesi kartın kendi cevabını tekrarlamış (asıl TUS çeldiricisi **epidemik keratokonjunktivit: 8, 19, 37** yok). `🧠 Kodlama / İpucu` kutusunda ise gerçek bir kodlama değil, ön yüzün özeti var.
- **TUS Mantığı:** Yüksek verimli bilgi ve doğru deste.

---

### 6. Kart — `TK-KAD-F0181486` (Aktif Cloze: `c2`) — 🚨 YANLIŞ DESTE & BELİRSİZ CLOZE
- **Deste:** `10_Kadin_Dogum :: 02. Ürojinekoloji ve Pelvik Taban Bozuklukları :: 01. Üriner İnkontinans Tipleri (Stres, Urge, Mikst, Taşma) ve Tedavisi`
- **Ön Yüz:** *"Sifiliz tedavisi sırasında görülen `{{c1::Jarisch-Herxheimer::Reaksiyon}}` reaksiyonu uterin kontraksiyonları tetikleyerek `{{c2::fetal kalp atım bozukluklarına::Klinik Bulgular}}` yol açabilir."*
- **Tıbbi Değerlendirme:**
  - Gebelikte Jarisch-Herxheimer reaksiyonunun uterin kontraksiyonları ve FHR anormalliklerini/preterm eylemi tetikleyebilmesi doğru.
  - **Eksik TUS Kritik Bilgisi:** Reaksiyon geliştiğinde **penisilin tedavisinin kesilmemesi/ertelenmemesi** gerektiği belirtilmemiş. Ayrıca mekanizmada *"saldığı toksinler"* yerine *T. pallidum* lizisiyle açığa çıkan **lipoproteinlerin sitokin (TNF-α, IL-6) fırtınasını** tetiklemesi daha doğru bir ifadedir.
- **Yanlış Deste:** Obstetrik enfeksiyon kartı **Üriner İnkontinans Tipleri** destesine yerleştirilmiş.
- **Anki Kuralları (Ağır İhlal):**
  - **Ucu Açık / Çok Cevaplı Cloze (`c2`):** `"...uterin kontraksiyonları tetikleyerek [Klinik Bulgular] yol açabilir"` sorusuna **preterm eylem**, **erken doğum**, **fetal distres**, **geç deselerasyon** veya **abortus** cevaplarının tamamı tıbben doğrudur; öğrenci tam olarak `fetal kalp atım bozukluklarına` ifadesini tutturamaz.
  - **Eksik Bağlam & Tekrar:** Cümle gebelikte geçtiğini açıkça yazmıyor; ayrıca `{{c1::Jarisch-Herxheimer::Reaksiyon}} reaksiyonu` ifadesi hem hint hem metin tekrarı içeriyor.

---

### 7. Kart — `TK-GEN-88375B23` (Aktif Cloze: `c2`)
- **Deste:** `09_Genel_Cerrahi :: 06. Akut Apandisit, Kolon, Rektum... :: 02. Anorektal Hastalıklar`
- **Ön Yüz:** *"Anorektumu besleyen ana damarlardan superior rektal arter `{{c1::inferior mezenterik arter::Arteryal Kaynak}}`, middle rektal arter ise `{{c2::internal iliak arter::Arteryal Kaynak}}` kökenlidir."*
- **Arka Yüz Hatası:** `• İnterior Pudaendal Arter: Inferior rektal arterin kökenidir`
- **Tıbbi & Terminoloji Hataları:**
  - Ön yüz tıbben doğru.
  - **Çift Anatomik Yazım Hatası (Arka Yüz):** **"İnterior Pudaendal Arter"** yazılmış — doğrusu **"İnternal Pudendal Arter"** (*a. pudenda interna*). `"İnterior"` yanlış anatomik yön terimi, `"Pudaendal"` ise bariz yazım yanlışı.
  - Ön yüzde **"middle rektal arter"** İngilizce-Türkçe karışık kullanılmış (*a. rectalis media* veya *orta rektal arter* olmalı).
- **Anki Kuralları & TUS Mantığı:** Ön yüz atomik, net ve TUS için yüksek verimli. Ancak TUS'un çok sevdiği **venöz drenaj / portokaval anastomoz** bağlantısı arka yüzde hiç verilmemiş.

---

### 8. Kart — `TK-PED-4F48E7CC` (Aktif Cloze: `c1`)
- **Deste:** `02_Fizyoloji_Histo_Embriyo :: 11. Genel ve Özel Embriyoloji :: 01. Gametogenez, Fertilizasyon, İmplantasyon ve Trilaminar Disk`
- **Ön Yüz:** *"Nöral tüp defektlerinin prenatal tanısında amniyotik sıvıda `{{c1::alfa-fetoprotein (AFP)::Belirteç}}` yüksekliği ile birlikte daha spesifik olan `{{c2::asetilkolinesteraz::Pediatrik sendrom / Bulgular}}` artışı saptanır."*
- **Tıbbi Değerlendirme:**
  - Temel bilgi doğru, fakat ön yüzde **"açık"** nöral tüp defekti şartı eksik (kapalı NTD'lerde AFP ve AChE yükselmez; arka yüzde `"Açık nöral tüp defektlerinde"` diye düzeltilmiş ama ön yüz genelleyici kalmış).
- **Anki Kuralları (Hatalı Hint):** `{{c2::asetilkolinesteraz::Pediatrik sendrom / Bulgular}}` — **Asetilkolinesteraz bir enzim/biyokimyasal belirteçtir**, pediatrik sendrom değildir! Kart kodu `TK-PED` olduğu için Pediatri şablon hint'i otomatik yapıştırılmış.
- **TUS Mantığı:** Yüksek verimli bir konu; ancak kart kodu `TK-PED`, destesi `Embriyoloji / Gametogenez`, ikinci etiketi `Biyokimya / Plazma Proteinleri` — çoklu/tutarsız yerleşim var.

---

### 9. Kart — `TK-MIK-7FD9036D` (Aktif Cloze: `c1`) — 🚨 KRİTİK TIBBİ HALÜSİNASYON
- **Deste:** `04_Mikrobiyoloji :: 02. Gram Pozitif Bakteriler :: 02. Enterococcus, Bacillus, Clostridium...`
- **Ön Yüz:** *"Bacillus ve Clostridium cinsi sporlu bakterilerde **çimlenme (germinasyon) aşamasında spor zarının çatlamasını sağlayan ve ortamdan kalsiyum çeken şelatör madde** `{{c1::dipikolin asit::Kimyasal Madde}}` iken, hücre içi enerji kaynağı olarak tüketilen molekül `{{c2::3-fosfogliserat::Molekül}}` bileşiğidir."*
- **Arka Yüz Özeti:** *"Dipikolin asit sporun ısıya dayanıklılığını sağlar, **çimlenme sırasında kalsiyum ile birlikte dışarı atılır**."* · *"Keratin protein: Sporun dış kabuğunu oluşturan koruyucu yapıdır."*
- **Tıbbi Doğruluk (Ağır Hata + İç Çelişki):**
  1. **Ön Yüz Tamamen Yanlış:** Dipikolinik asit (DPA) çimlenme (germinasyon) aşamasında spor zarını çatlatan ve ortamdan kalsiyum çeken madde **DEĞİLDİR**. Tam tersine, **sporulasyon** sırasında sentezlenip spor korunda kalsiyumla şelat oluşturur (**kalsiyum dipikolinat**) ve ısı/kuruluk direncini sağlar. **Germinasyon** sırasında Ca-dipikolinat dışarı salınır, su içeri girer ve peptidoglikan korteks **korteks-litik enzimlerce (CwlJ, SleB)** yıkılır. Kartın **kendi arka yüzü bile ön yüzü yalanlamaktadır!**
  2. **Arka Yüz Ek Hatası:** Bakteriyel spor kılıfında gerçek ökaryotik `"keratin protein"` değil, **keratin benzeri (disülfid bağından zengin) proteinler** bulunur.
- **Anki Kuralları & TUS Mantığı:** Aralıklı tekrarın en tehlikeli hatası olan **yanlış bilgi ezberletme** durumu mevcut. Ayrıca `3-fosfogliserat` (biyolojik olarak doğru olmakla birlikte) TUS açısından düşük verimli aşırı niş bir detayken, asıl yüksek verimli sporulasyon/ısı direnci bilgisi tersine çevrilmiş.

---

### 10. Kart — `TK-KUC-D444E6BD` (Aktif Cloze: `c1`)
- **Deste:** `11_Kucuk_Stajlar :: 09. Halk Sağlığı, Biyoistatistik, Radyoloji, Acil Tıp ve Adli Tıp :: 02. Radyoloji, Nükleer Tıp, Acil Tıp ve Adli Tıp`
- **Ön Yüz:** *"Temel yaşam desteği algoritmasında ilk adım `{{c1::olay yeri güvenliğinin sağlanması::İlk Müdahale}}` olarak belirlenmiştir."*
- **Arka Yüz Hatası:** `• ABCDE yaklaşımı: Güvenlik sonrası havayolu ve solunum kontrolü.` · `• İleri yaşam desteği: Güvenlik sonrası ritim analizi.`
- **Tıbbi & TUS Değerlendirmesi:** Ön yüz AHA/ERC TYD (BLS) kılavuzuna göre doğru. Ancak arka yüzdeki çeldirici açıklamaları hatalı/yüzeysel: TYD'de olay yeri güvenliğinden sonra önce **bilinç kontrolü → yardım/112 & OED → nabız/solunum kontrolü → C-A-B (göğüs basısı öncelikli)** uygulanır; doğrudan `"havayolu ve solunum kontrolü"` demek güncel C-A-B yaklaşımıyla çelişir.
- **Anki Kuralları:** `::İlk Müdahale` ipucu, kişiyi güvenlik adımı yerine tıbbi bir müdahaleye (göğüs basısı, bilinç kontrolü vb.) yönlendirebilir; `İlk Adım` daha net olurdu.

---

## Bölüm 2: Ekstra 20 Rastgele Kart — İçerik Tasarımı ve Düzen Tutarlılığı

İlk 10 karttan tamamen bağımsız çekilen 20 rastgele kartın yapısal denetim tablosu aşağıdadır:

| # | Kart Kodu | Yerleştiği Deste (Kısaltılmış) | Cloze & Hintler | Kodlama Bölümü | Çeldirici Madde Biçimi | Etiket (Tag) | Tasarım / İçerik Sorunu |
| :-: | :--- | :--- | :--- | :-: | :--- | :-: | :--- |
| 01 | `TK-KUC-55FCF87D` | Psikiyatri > Şizofreni | `c1:Klinik Kriter`, `c2:Psikiyatrik Hastalık` | Yok | 2 madde · Düz · Noktalı | 1 | Arka yüzde **Klozapin** hiç geçmiyor! |
| 02 | `TK-PED-E83D5198` | Pediatri > Nörokutanöz | `c1:Pediatrik sendrom / Bulgular`, `c2:Göz bulgusu` | Yok | 2 madde · Düz · Noktasız | 1 | Jenerik şablon hint (`c1`). |
| 03 | `TK-ANA-CBFAE2C8` | Anatomi > Beyin Damarları | `c1:Anatomik bölge`, `c2:Arter` | Yok | 2 madde · Düz · Noktasız | **0 (BOŞ)** | Etiket yok; maddeler aşırı kısa (2 kelime). |
| 04 | `TK-FIZ-5FD65111` | Fizyoloji > Özel Duyular | `c1:Fizyolojik mekanizma / Yapı`, `c2:Sinyal molekülü` | **Var** | 2 madde · **Kalın (`<b>`)** · Noktalı | 2 | Kodlama gerçek mnemonic değil, ön yüz tekrarı. |
| 05 | `TK-GEN-EBF0A6C1` | Genel Cerrahi > Özofagus | `c1:Cerrahi patoloji / Yaklaşım`, `c2:Anatomik bölge` | **Var** | 2 madde · **Kalın (`<b>`)** · Noktalı | 1 | **Tıbbi hata (Arka Yüz):** Zenker'e *"krikofaringeus zayıflığı"* demiş (doğrusu krikofaringeus hipertonisitesi/gevşeme kusuru!). |
| 06 | `TK-BIY-17DD15F3` | Biyokimya > Aminoasitler | `c1:Biyokimyasal Parametre` | Yok | 2 madde · Düz · Noktalı | 1 | Hint büyük harf stili (#03/#04 ile tutarsız). |
| 07 | `TK-FAR-62A0FAF3` | Farmakoloji > Farmakodinamik | `c1:İlaç / Reseptör / Etki`, `c2:İlaç / Reseptör / Etki` | Yok | **3 madde** · Düz · Noktalı | **0 (BOŞ)** | Etiket yok; 286 karakter uzun cümle; jenerik hint. |
| 08 | `TK-PED-ABAC0BC2` | Farmakoloji > Astım, KOAH | `c1:Pediatrik sendrom / Bulgular`, `c2:Pediatrik sendrom / Bulgular` | Yok | 2 madde · Düz · Noktalı | 1 | **Absürt Hint:** Montelukast ve Zafirlukast ilaçtır, `"Pediatrik sendrom / Bulgular"` değil! |
| 09 | `TK-FAR-FA94DE92` | Farmakoloji > Dislipidemi | `c1:İlaç / Reseptör / Etki` | **Var** | 2 madde · **Kalın (`<b>`)** · Noktalı | 2 | Çapraz tag (Fizyoloji + Farmakoloji); kodlama zayıf. |
| 10 | `TK-PAT-3FBBC43D` | Patoloji > **Hücre Hasarı** | `c1:Patolojik bulgu / Gen / Tümör`, `c2:Patolojik bulgu / Gen / Tümör` | **Var** | 2 madde · **Kalın (`<b>`)** · Noktalı | 1 | **Yanlış alt deste** (Endokrin Patoloji yerine Hücre Hasarı) + **Tıbbi hata (Arka Yüz):** Nelson sendromuna *"hipofiz cerrahisi sonrası"* demiş (doğrusu **bilateral adrenalektomi** sonrası!) + MSH'ye bulgu/gen/tümör hint'i. |
| 11 | `TK-KAD-B74FD17D` | Kadın Doğum > **Jinekolojik Onkoloji** | `c1:Seks Steroidi` | Yok | 2 madde · Düz · Noktasız | 1 | **Yanlış alt deste** (Endokrinoloji yerine Onkoloji); Androstenedion SHBG/albümin bağlanma ifadesi tıbben kaba. |
| 12 | `TK-PED-309D712B` | Pediatri > Neonatoloji | `c1:Pediatrik sendrom / Bulgular`, `c2:Enfeksiyon` | **Var** | 2 madde · **Kalın (`<b>`)** · Noktalı | 1 | **Absürt Hint:** `Grup B streptokok` bir bakteridir, `"Pediatrik sendrom / Bulgular"` değil! |
| 13 | `TK-ANA-AB9D1920` | Anatomi > Plexus Lumbosacralis | `c1:Kas`, `c2:Sinir / Nöral yapı` (×2) | Yok | **3 madde** · **Kalın (`<b>`)** · Noktalı | 1 | Tek notta iki adet `c2` (aynı kartta iki boşluk birden); arka yüz diğer kartların 3 katı uzunlukta paragraf. |
| 14 | `TK-ANA-367D1269` | Anatomi > Kraniyal Sinirler | `c1:Arter`, `c2:Sinir / Nöral yapı` | Yok | **3 madde** · Düz · Noktalı | 1 | İlk çeldirici kartın kendi ön yüzünü aynen tekrar ediyor. |
| 15 | `TK-MIK-D29D485C` | Farmakoloji > Antifungaller | `c1:Mikroorganizma / Virülans / Tanı`, `c2:Yan etki` | Yok | 2 madde · Düz · Noktalı | 1 | **Absürt Hint:** `Amfoterisin-B` bir antifungal ilaçtır, mikroorganizma değil! Yazım hatası: `"ergesterol"` (doğrusu **ergosterol**). |
| 16 | `TK-PED-C9137344` | Patoloji > **İnflamasyon** | `c1:Laboratuvar` | Yok | 2 madde · Düz · Noktasız | 1 | **Yanlış deste:** Pediatrik JİA/üveit/ANA kartı Patoloji İnflamasyon destesinde! |
| 17 | `TK-PED-C5A555F0` | Anatomi > **Mide, İnce Bağırsak** | `c1:Anatomik Bölge`, `c2:Pediatrik sendrom / Bulgular` | Yok | 2 madde · Düz · Noktasız | **0 (BOŞ)** | **Yanlış deste** (Demir/C vit emilimi Anatomi'de!) + **Absürt Hint** (`C vitamini` → Pediatrik sendrom!) + Etiket yok + Büyük/küçük harf tutarsız (`Anatomik Bölge` vs #03 `Anatomik bölge`). |
| 18 | `TK-KAD-8D995931` | Kadın Doğum > **Pelvik Anatomi / Müllerian** | `c1:Obstetrik / Jinekolojik spot`, `c2:Obstetrik / Jinekolojik spot` | **Var** | 2 madde · **Kalın (`<b>`)** · Noktalı | 1 | **Yanlış alt deste** (Meme fizyolojisi Pelvik Anatomi'de!) + İngilizce yazım karışmış (`progesterone`). |
| 19 | `TK-PED-E6479E1B` | Pediatri > **Kalıtsal Metabolizma** | `c1:Metabolik`, `c2:Metabolik` | Yok | **1 madde** · Düz · Noktasız | 1 | **Yanlış alt deste** (SGA yenidoğan komplikasyonu Neonatoloji yerine Kalıtsal Metabolizma'da!) + Hipotermi `"Metabolik"` diye etiketlenmiş. |
| 20 | `TK-BIY-A95BFF9A` | Biyokimya > Özel Ürünler | `c1:Kimyasal Parametre`, `c2:Kimyasal Özellik` | Yok | 2 madde · Düz · Noktasız | 1 | `c1` (`pH`) aktifken `asidik` açıkta kalıyor (aşırı kolaylaştırıcı ipucu sızıntısı). |

---

## Bölüm 3: Tutarlılık Analizi (20 Ekstra Kart + Tüm Deste Doğrulaması)

20 ekstra kartta görülen tasarım ve yapısal kalıplar, tüm `20.276` notluk veritabanı üzerinde de sayımla doğrulandı:

### Tutarlı Olan (İyi) Yönler
1. **Tek Tip Şablon ve Görsel Kimlik:** Tüm kartlar tek bir not tipini (`TUS_OpenSource_Cloze`), aynı yeşil/gri kart tasarımını, aynı üst logo + filigranı ve aynı alt bildirim çubuğunu (`Kart_Kimligi_ve_Bildirim`) kullanıyor.
2. **Temiz Ön Yüz HTML'i:** İncelenen 30 kartın hiçbirinde ön yüz (`Text`) içine sızmış bozuk HTML etiketi yok; ön yüz uzunlukları çoğunlukla 130–230 karakter bandında okunabilir.
3. **Standart İki Ana Arka Yüz Bloğu:** `🎯 TUS Mekanizma & Spot:` ve `🔍 360° Öncül & Çeldirici Ayırıcı Tanısı:` başlıkları 20/20 kartta mevcut.

### Tutarsız Olan (Sorunlu) Yönler
1. **İki Farklı Üretim Stili (Batch İzleri):**
   - `🧠 Kodlama / İpucu:` bölümü 20 kartın yalnızca **6'sında (%30)** var (tüm destede **%25,4**).
   - Çeldirici madde başlıklarında `<b>` kalınlaştırma 20 kartın **7'sinde (%35)** var, **13'ünde (%65)** yok (tüm destede **%28,2 kalın / %71,8 düz**).
   - Madde sonlarında nokta kullanımı (12 noktalı / 8 noktasız) ve madde sayısı (1–3 arası; tüm destede 0'dan 7'ye kadar) tutarsız.
   - Metin derinliği dalgalı: #13'te her madde 2–3 satırlık ansiklopedik paragrafken, #03'te `• MCA: Lateral korteks` gibi 2 kelimelik kesik notlar var.
2. **Bozuk ve Şablon-Kalıp Cloze İpuçları (Hintler):**
   - Deste genelinde en sık kullanılan hint'ler (`Fizyolojik mekanizma / Yapı` 1.686×, `Pediatrik sendrom / Bulgular` 1.544×, `İlaç / Reseptör / Etki` 1.500×, `Mikroorganizma / Virülans / Tanı` 1.026×) otomatik jenerik şablonlardan basılmış.
   - Bu yüzden **montelukast, zafirlukast, C vitamini, asetilkolinesteraz ve Grup B streptokok** için `Pediatrik sendrom / Bulgular`; **Amfoterisin-B** için `Mikroorganizma / Virülans / Tanı` gibi anlamsız hint'ler oluşmuş.
   - Hintlerde büyük/küçük harf standardı da yok (`Anatomik bölge` vs `Anatomik Bölge`).
3. **Etiket (Tag) ve Deste Sınıflandırma Dağınıklığı:**
   - 20 kartın **%15'inde** (tüm destede **%10,0 — 2.036 not**) etiket alanı tamamen boş; **%10'unda** (tüm destede **%16,0**) çoklu/çapraz branş etiketi var.
   - İncelenen 30 kartın **9'u (%30)** bariz biçimde yanlış deste veya alt destede yer alıyor (otomatik anahtar kelime/LLM sınıflandırması kaynaklı).
4. **Teknik / CSS Tasarım Kusurları:**
   - **Sıfır Görsel:** 20.276 notun tamamında **0 adet `<img>`** var. Anatomi, Patoloji, Dermatoloji, Radyoloji ve EKG gibi görsel ağırlıklı TUS dersleri tamamen düz metne sıkıştırılmış.
   - **Inline CSS Şişmesi ve Gece Modu Bozulması:** Stil kuralları CSS sınıfına alınmak yerine her kartın `Back Extra` alanına inline `style="..."` olarak tekrar kopyalanmış (veritabanını 85 MB'a şişiriyor). Üstelik `.nightMode .extra-temiz div { background-color: #262626 !important; }` kuralı gece modunda iç/dış kutuların tamamını aynı renge boyayarak ayırıcı tanı kutusunun görsel kontrastını siliyor.
   - **Gizli Unicode Filigran:** Her kartın hem `Back Extra` hem `Kart_Kimligi_ve_Bildirim` alanına `122` adet sıfır genişlikli görünmez Unicode karakteri (`\u200b`, `\u200c`, `\u200d`) gömülmüş; kopyalama/arama işlemlerinde beklenmedik karakter bozulmalarına yol açabilir.

---

## Genel Sonuç

`tus_king v1.6`, dış görünüş olarak derli toplu bir şablona oturtulmuş olsa da **otomatik yapay zeka (LLM) üretimi ve otomatik deste sınıflandırmasının tipik kalite kontrol eksiklerini** ağır biçimde taşıyor:

- **Doğrudan ezberlenmeden önce tıbbi teyit şart:** Rastgele 30 kartta 4 ciddi tıbbi/TUS hatası (**Lakosamid endikasyonu**, **Dipikolinik asit germinasyon tersliği**, **Nelson sendromu etiyolojisi**, **Zenker divertikülü patofizyolojisi**) tespit edildi. Bu oran (~%13) yüksek riskli bir hata yoğunluğuna işaret eder.
- **Tutarlılık:** Yalnızca dış HTML iskeletinde tutarlı; içerik biçimlendirmesi, ipucu kalitesi, etiketleme, detay derinliği ve özellikle **deste yerleşimi (%30 yanlış sınıflandırma)** bakımından tutarlı **değil**.
