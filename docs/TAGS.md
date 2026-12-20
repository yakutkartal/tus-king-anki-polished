# Etiket Sistemi

Tüm etiketler tek kök altında: **`tus-king-polished::`** (Anki'de tek tıkla hepsi; alt dallar hiyerarşik açılır).
Etiketlerde boşluk yok (`_` kullan), Türkçe karakter serbest.

## 1. Konu — `tus-king-polished::konu::<Ders>::<Ana_Konu>::<Alt_Konu>` (zorunlu, ≥1)

- Ders adları sabit: `01_Anatomi`, `02_Fizyoloji_Histo_Embriyo`, `03_Biyokimya`, `04_Mikrobiyoloji`,
  `05_Patoloji`, `06_Farmakoloji`, `07_Dahiliye`, `08_Pediatri`, `09_Genel_Cerrahi`, `10_Kadin_Dogum`,
  `11_Kucuk_Stajlar`.
- Ana/alt konu: upstream deste yapısındaki başlıkları kısaltılmış hâliyle kullan, **doğru olanını** seç
  (upstream'in ~%30 yanlış destesi var — ör. osteomalazi Psikiyatri'de değil).
  Örnek: `tus-king-polished::konu::04_Mikrobiyoloji::Gram_Pozitif::Clostridium`
- **Çok konulu bilgi** (ve birleştirilmiş ikizler): birden fazla konu etiketi. Örn. Addison →
  `...::konu::07_Dahiliye::Endokrin::Adrenal` + `...::konu::05_Patoloji::Endokrin::Adrenal`.
- En alt seviye **spesifik kavram** olabilir (sub-tag): `...::Clostridium::C_botulinum`.
  Aynı kavram için tutarlı yazım: önce `scripts/search.py` ve mevcut etiketlere bak.

## 2. Yield — `tus-king-polished::yield::high|medium|low` (zorunlu, tam 1)

| Değer | Ölçüt |
|---|---|
| `high` | Banko / sık çıkan, "en sık", ilk tercih tedavi, patognomonik, klasik tanı kriteri |
| `medium` | Puan farkı yaratan destekleyici bilgi, ayırıcı tanı detayı |
| `low` | Niş/aşırı detay, TUS'ta pek sorulmayan. **Silinmez**; kullanıcı isterse Anki'de suspend eder |

## 3. Soru tipi — `tus-king-polished::tip::<tip>` (zorunlu, ≥1)

`tani_kriteri`, `ilk_tercih_tedavi`, `tedavi`, `mekanizma`, `en_sik`, `yan_etki`, `ayirici_tani`,
`anatomik_komsuluk`, `innervasyon_kanlanma`, `etiyoloji_etken`, `patoloji_bulgu`, `laboratuvar`,
`klinik_bulgu`, `tanim`, `siniflama`, `genetik`, `epidemiyoloji`, `kontrendikasyon`, `etkilesim`,
`komplikasyon`, `embriyoloji`, `fizyoloji`, `sayisal_deger`, `kilavuz`

## 4. Kalite — `tus-king-polished::qa::<etiket>` (isteğe bağlı)

| Etiket | Anlamı |
|---|---|
| `fixed_medical` | Tıbbi hata düzeltildi |
| `fixed_format` | Kart kuralı/biçim düzeltildi (hint, sızıntı, bölme) |
| `fixed_deck` | Upstream'de yanlış destedeydi |
| `merged` | (otomatik) başka karta birleştirildi |
| `needs_visual` | Görsel faydalı olur (Aşama 4) |
| `needs_guideline_check` | Kılavuza bağlı, güncelliği teyit edilmeli |
| `uncertain` | Ajan emin değil — denetimde mutlaka bakılmalı |
| `upstream_issue` | `docs/UPSTREAM_ISSUES.md`'ye eklendi |

## 5. Otomatik (build sırasında eklenir, elle yazma)

- `tus-king-polished::durum::raw|cleaned|audited|approved`
- `tus-king-polished::upstream::...` (sadece hiç işlenmemiş `raw` notlarda, geçici)

## 6. Örtüşme (kişisel çalışma önceliği — isteğe bağlı)

- `tus-king-polished::ortusme::yerel` — Kullanıcının özel yerel destesinde (`tus-yerel-deste-private`) benzeri/karşılığı bulunan kartlara işlenir (Anki'de suspend edip sona bırakmak için).
- Bu etiket **hiçbir özel kart metni içermez**. Dışa/upstream'e paylaşım için paket üretilirken `python3 scripts/build.py --version vX.Y --public` parametresi bu etiketi otomatik temizler.
