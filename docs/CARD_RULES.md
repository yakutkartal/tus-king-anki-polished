# Kart Kuralları (her not için kontrol listesi)

Temel: SuperMemo "Bilgiyi Formüle Etmenin 20 Kuralı" + tıbbi cloze pratiği, TUS'a uyarlanmış.

## Tıbbi
1. **Yanlış bilgi yok.** Her iddia standart TUS kaynakları / güncel kılavuzlarla uyumlu olmalı.
2. Ön yüz, spot ve ayırıcı tanı **birbiriyle çelişemez** (upstream'de görüldü: dipikolinik asit kartı).
3. Genelleme hatası yapma: gerekli koşulu yaz ("**açık** nöral tüp defekti", "**gebelikte**").
4. Piyasadan çekilmiş ilaç/eskimiş bilgi → düzelt veya belirt ("(2017'de piyasadan çekildi)").
5. Terim/yazım: doğru Türkçe/Latince (`internal pudendal`, `ergosterol`); İngilizce-Türkçe karışık yazma.

## Cloze yapısı
6. **Tek odak (minimum bilgi):** bir cloze = bir bilgi. "Adenovirüs serotip 3 ve 7" gibi çift hedefi böl
   ya da hint'i netleştir (`::serotipler`).
7. **Tek doğru cevap:** ucu açık boşluk yok ("…yol açabilir" → birçok doğru cevap varsa cümleyi daralt).
8. **İpucu sızıntısı yok:** bir cloze sorulurken açık kalan metin cevabı ele vermemeli.
   Gerekirse kartı iki ayrı nota böl yerine, ilgili clozeları aynı numara yap (`c1` + `c1`) veya cümleyi değiştir.
9. **Hint kısa ve doğru kategori:** `::ilaç`, `::enzim`, `::bakteri`, `::arter`, `::endikasyon`.
   YASAK: `Pediatrik sendrom / Bulgular`, `İlaç / Reseptör / Etki` gibi şablon/çoklu hintler.
   Hint cevabı ele vermemeli; gereksizse hiç yazma.
10. Cloze numaraları 1'den ardışık. Ön yüz ≤ ~250 karakter; daha uzunsa böl veya sadeleştir.
11. Ön yüzde sadece `<b> <i> <u> <sub> <sup> <br>`.

## Arka yüz
12. `spot`: ön yüzü **tekrar etmez**; TUS'un sorduğu mekanizmayı/vurucu noktayı 1–2 cümlede verir.
13. `ayirici`: 2–4 madde, `{"terim": "...", "aciklama": "..."}`. Gerçek **TUS çeldiricileri** olmalı
    (kartın kendi cevabını tekrar eden madde yasak). Açıklama tam cümle, nokta ile biter.
14. `kodlama`: sadece gerçekten akılda tutturan bir kodlama varsa; yoksa boş bırak (ön yüz özeti yazma).

## Birleştirme ve yield
15. Aynı bilgiyi soran kartlar birleştirilir (en iyi ifade edilen hedef; diğerlerinin konu etiketleri hedefe eklenir).
16. Benzer ama **farklı** bilgi soran kartlar birleştirilmez.
17. Her kartın tam bir `yield` etiketi olur (`docs/TAGS.md`).
