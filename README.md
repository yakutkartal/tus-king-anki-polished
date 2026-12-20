# tus-king-anki-polished

[`tus_king`](https://github.com/jewelerrepulsive/tus_king) TUS Anki destesinin (v1.6, 20.276 not)
tıbbi olarak denetlenmiş, kart kurallarına göre düzeltilmiş, ikizleri birleştirilmiş ve
**`tus-king-polished`** kök etiketi altında ayrıntılı etiketlenmiş türevi.

- Başlangıç: [`AGENTS.md`](AGENTS.md) · Devir: [`HANDOFF.md`](HANDOFF.md) · İlerleme: [`PROGRESS.md`](PROGRESS.md)
- Akış: [`docs/WORKFLOW.md`](docs/WORKFLOW.md) · Kurallar: [`docs/CARD_RULES.md`](docs/CARD_RULES.md) · Etiketler: [`docs/TAGS.md`](docs/TAGS.md)

## Yapı

```
data/notes/<Ders>/<Konu>.json   # tek doğruluk kaynağı (not başına: text, spot, ayirici, kodlama, tags, status...)
templates/                      # Anki şablonu + CSS
scripts/next_batch.py           # sıradaki paketi work/batch.json'a çıkar
scripts/apply_batch.py          # doğrula + geri yaz (raw->cleaned->audited)
scripts/search.py               # ikiz kart arama
scripts/build.py                # .apkg üret (GUID korunur)
scripts/stats.py                # PROGRESS.md
```

## Lisans

Upstream içerik **CC BY-NC-SA 4.0**; bu türev de aynı lisansla, atıfla ve **ücretsiz** dağıtılır.
Ticari kullanım / paywall yasaktır.
