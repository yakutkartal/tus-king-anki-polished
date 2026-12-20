# Çalışma Akışı

## Yol haritası (aşamalar)

| # | Aşama | Durum |
|---|---|---|
| 0 | Altyapı + otomatik temizlik (CSS, görünmez karakterler, alan ayrıştırma) | ✅ Bitti |
| 1 | **Kart kart düzeltme + etiketleme + yield + ikiz birleştirme** (temizleme paketleri) | ⏳ Devam |
| 2 | Üst model denetimi (her ~200–300 `cleaned` notta bir) → `audited` | Aşama 1 ile iç içe |
| 3 | Sürüm çıkarma: `build.py --min-status audited` → GitHub Release | Her ~1000 audited notta |
| 4 | Görseller (`qa::needs_visual` etiketli kartlar) — en son | Sonra |
| 5 | Upstream'e toplu issue (`docs/UPSTREAM_ISSUES.md`) | İsteğe bağlı, ara ara |

Sıra: ders ders veya karışık fark etmez (kullanıcı tercihi). Varsayılan: dosya sırası (`01_Anatomi` → ...).

---

## A. Temizleme paketi (her sohbet: 20–40 not)

```bash
git pull
python3 scripts/next_batch.py --size 40            # istersen --branch 04_Mikrobiyoloji
# -> work/batch.json
```

`work/batch.json` içindeki her not için (`docs/CARD_RULES.md` kontrol listesini uygula):

1. **Tıbbi doğruluk**: `text`, `spot`, `ayirici` içindeki her iddiayı kontrol et. Yanlışı düzelt.
   Kılavuza bağlı/değişken bilgi → `qa::needs_guideline_check`. Emin değilsen → `qa::uncertain` + `_change`'e not.
2. **Kart kuralları**: tek odak, ipucu sızıntısı yok, tek doğru cevap, anlamlı kısa hint, ön yüzü tekrar etmeyen spot.
3. **İkiz kontrolü**: anahtar kavramla `python3 scripts/search.py "<terim>"`. Aynı bilgiyi soran kart varsa
   en iyisini hedef seç, diğerine `"merged_into": "<hedef id>"` yaz; hedefin `merged_from` listesine ekle ve
   hedefe diğerinin konu etiketlerini de ekle. (Hedef bu pakette değilse: `next_batch` ile değil, hedef notu da
   batch'e manuel ekleyebilirsin — `id` + tüm düzenlenebilir alanlar.)
4. **Etiketler** (`docs/TAGS.md`): ≥1 `konu`, tam 1 `yield`, ≥1 `tip`, gerekiyorsa `qa`.
5. Her nota kısa `"_change"` yaz (ör. `"tıbbi: endikasyon fokal nöbet olarak düzeltildi; hint netleştirildi"`).

```bash
python3 scripts/apply_batch.py --dry-run   # hataları düzelt
python3 scripts/apply_batch.py             # raw -> cleaned
python3 scripts/stats.py
git add -A && git commit -m "clean: <ders> <ilk id>..<son id> (N not)" && git push
```

Büyük tıbbi hata bulduysan `docs/UPSTREAM_ISSUES.md`'ye satır ekle.

---

## B. Denetim paketi (üst model; ~200–300 notta bir, yeni sohbette)

Kullanıcı bunu daha güçlü bir modelle açar. Talimat:

```bash
git pull
python3 scripts/next_batch.py --status cleaned --size 250 --audit
```

Her notu `_context.orig` (upstream hâli) ile karşılaştır. Ara:
- düzeltme sırasında **eklenmiş yeni hata/halüsinasyon**, kaçırılmış tıbbi hata,
- yanlış birleştirme, yanlış konu/yield/tip etiketi, kural ihlali.

Gerekeni düzelt, `_change`'e `"audit: ..."` yaz, sonra:

```bash
python3 scripts/apply_batch.py --set-status audited
python3 scripts/stats.py && git add -A && git commit -m "audit: N not" && git push
```

250 not tek bağlama sığmıyorsa `--size 80` ile birkaç sohbete böl.

---

## C. Sürüm çıkarma

```bash
# Kişisel çatı deste altına derleme (örtüşme etiketleri korunur — Anki'de suspend edebilirsin):
python3 scripts/build.py --version v0.X --min-status audited --deck-root "TUS_Ana_Deste::02_tus-king-polished"

# Dışa/topluluğa temiz paylaşım (ortusme::yerel etiketleri otomatik silinir):
python3 scripts/build.py --version v0.X --min-status audited --public
gh release create v0.X dist/tus-king-polished_v0.X.apkg -t "v0.X" -n "<değişiklik özeti>"
```

## D. İki desteli çalışma sırası (yerel deste ile birlikte)

1. Önce özel repo (`tus-yerel-deste-private`) temizlenir.
2. Ardından o repodaki `match_overlap.py --tus-king ../tus-king-anki-polished --apply-tags` ile yerel destede karşılığı olan kartlar `tus-king-polished::ortusme::yerel` olarak işaretlenir.
3. Bu repoda önce yerelde olmayan kartlar (özellikle Anatomi) işlenir:
   `python3 scripts/next_batch.py --size 40 --skip-tag tus-king-polished::ortusme::yerel`
4. En son örtüşen kartlar da temizlenir:
   `python3 scripts/next_batch.py --size 40 --only-tag tus-king-polished::ortusme::yerel`

Anki'de: Dosya → İçe Aktar. Aynı GUID'ler korunduğu için sonraki sürümler mevcut notları günceller,
öğrenme geçmişi korunur. Çalışmayı `tag:tus-king-polished::durum::audited` filtresiyle sınırlayabilirsin.
