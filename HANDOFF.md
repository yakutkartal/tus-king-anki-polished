# HANDOFF — Başka hesap / yeni sohbet için devir notu

> Yeni sohbete şunu yapıştırman yeterli:
>
> **"`yakutkartal/tus-king-anki-polished` reposunda çalışıyoruz. Önce `AGENTS.md`, `HANDOFF.md` ve
> `docs/WORKFLOW.md`'yi oku, `python3 scripts/stats.py` çalıştır, sonra sıradaki 40 notluk temizleme
> paketini yap."**
>
> Denetim için (üst model): **"... `docs/WORKFLOW.md` B bölümüne göre sıradaki denetim paketini yap."**

## Başka hesapta kurulum (bir kez)

1. Yeni hesabın GitHub'ına erişim: repo **public**. Yazma için ya
   (a) yeni GitHub hesabını bu repoya **collaborator** ekle (`yakutkartal` hesabından:
   Settings → Collaborators), ya da (b) aynı `yakutkartal` GitHub hesabını yeni Antigravity hesabına bağla.
2. Antigravity'de bir proje oluşturup bu repoyu projeye ekle (repo VM'e otomatik klonlanır).
3. Bağımlılık: `pip install genanki` (`requirements.txt`). Başka bir şey gerekmez —
   kaynak veri repoda (`data/notes/`), upstream `.apkg`'ye tekrar ihtiyaç yok.

## Şu anki aşama

- ✅ Aşama 0 bitti: 20.276 not → `data/notes/` (11 ders, 232 konu dosyası).
  Görünmez filigran karakterleri silindi, 20k inline-style HTML tek CSS'e taşındı,
  arka yüz `spot / ayirici[] / kodlama` alanlarına ayrıştırıldı (0 ayrıştırma hatası).
- ⏳ Aşama 1 başlamadı: tüm notlar `raw`. İlk temizleme paketi ile başlanacak (`01_Anatomi`'den, dosya sırası).
- Başlangıç denetim raporu (30 kart, bulunan hatalar): `docs/initial_audit_v1.6.md`.

## Kullanıcı tercihleri (kararlaştırıldı)

- Acele yok; kullanıcı şu an desteyi kullanmıyor, önce belli kaliteye gelmesi bekleniyor.
- Ders ders veya karışık fark etmez; **etiketleme çok önemli**.
- Tüm kartlar tek kök etiket altında: `tus-king-polished`.
- Aynı bilgiyi soran kartlar **birleştirilir**, konu etiketleriyle birden çok konuya atıf yapılır.
- Kart silinmez; gereksizler `yield::low` (isteyen suspend eder). **Yanlış bilgi kesinlikle istenmez.**
- 20–40 notta bir yeni sohbet; ~200–300 notta bir üst modelle denetim.
- Görseller en son; anatomi/patoloji/EKG için AI görseli önerilmez (halüsinasyon riski).
- Upstream'e sadece büyük hatalar, toplu ve kullanıcı onayıyla bildirilir.

## Son oturum notu

- 2026-12-20: Repo ve altyapı kuruldu. İki desteli çalışma düzenine geçildi:
  1. **Öncelik 1:** Özel repo `yakutkartal/tus-yerel-deste-private` (yerel deste — Anatomi hariç 10 ders).
  2. **Öncelik 2:** Bu repo (`tus-king-anki-polished`). Yerel deste bitince `ortusme::yerel` işaretlenir; önce `--skip-tag tus-king-polished::ortusme::yerel` (Anatomi ve yerelde olmayanlar), en son `--only-tag tus-king-polished::ortusme::yerel` temizlenir. Dış paylaşım için `build.py --public` kullanılır.
