# AGENTS.md — Bu repoda çalışan HER yapay zeka ajanı önce bunu okur

Bu repo, `jewelerrepulsive/tus_king` (v1.6, CC BY-NC-SA 4.0) TUS Anki destesinin
**tıbbi olarak düzeltilmiş, etiketlenmiş, birleştirilmiş** türevidir. Ana etiket: **`tus-king-polished`**.

Kullanıcı Türkçe konuşur, TUS'a hazırlanan bir hekimdir. Acelesi yok; **kalite > hız**.
**Yanlış bilgi asla kabul edilmez.** Emin olmadığın bilgiyi uydurma; `qa::uncertain` ile işaretle.

## Her yeni sohbette yapılacaklar (sırayla)

1. `git pull` → `python3 scripts/stats.py` (nerede kaldığımızı gör).
2. `HANDOFF.md` içindeki "Şu anki aşama" ve "Son oturum notu"nu oku.
3. Kullanıcının istediği oturum tipini uygula:
   - **Temizleme oturumu** (varsayılan): `docs/WORKFLOW.md` → "A. Temizleme paketi"
   - **Denetim oturumu** (üst model, her ~200–300 notta bir): `docs/WORKFLOW.md` → "B. Denetim paketi"
4. Bitirirken: `python3 scripts/stats.py` → `HANDOFF.md` "Son oturum notu"nu güncelle →
   `git add -A && git commit -m "..." && git push`.

## Değişmez kurallar

- Tek doğruluk kaynağı `data/notes/<Ders>/<Konu>.json`. `.apkg` sadece `scripts/build.py` ile üretilir.
- Notları elle dosyada değil, **`next_batch.py` → `work/batch.json` düzenle → `apply_batch.py`** akışıyla değiştir.
  `apply_batch.py` doğrulamadan geçmeyen pakette hiçbir şey yazmaz; hataları düzelt, tekrar çalıştır.
- `id` (TK-... kodu) ve `anki_guid` **asla değiştirilmez** (Anki güncellemesi buna dayanır).
- Paket boyutu: temizlemede **20–40 not / sohbet**. Bağlam şişerse kullanıcıya "yeni sohbete geç" de.
- Kart kuralları: `docs/CARD_RULES.md`. Etiket sistemi: `docs/TAGS.md`. Bunların dışına çıkma;
  yeni bir `tip`/`qa` etiketi gerekiyorsa hem `docs/TAGS.md` hem `scripts/common.py`'ye ekle.
- Kartı **silme**. Yanlışsa düzelt; ikizse **birleştir** (`merged_into`); gereksizse `yield::low` ver.
- Upstream'e bildirilecek **büyük tıbbi hataları** `docs/UPSTREAM_ISSUES.md`'ye ekle (kart kodu, hatalı, doğrusu, kaynak).
- Görsel (AI dahil) ekleme bu aşamada YOK; gerekiyorsa sadece `qa::needs_visual` etiketi.
