#!/usr/bin/env python3
"""data/notes/ -> dist/tus-king-polished_<sürüm>.apkg

    python3 scripts/build.py --version v0.1                 # tüm aktif notlar
    python3 scripts/build.py --version v0.1 --min-status audited

* 'merged' notlar pakete girmez.
* Upstream GUID korunur -> Anki'de aynı notun üzerine güncellenir (öğrenme geçmişi silinmez).
* Tüm kartlar tek destede: 'tus-king-polished'. Düzen etiketlerle sağlanır.
* Her nota otomatik eklenen etiketler: tus-king-polished::durum::<status>
"""
import argparse
import html
from pathlib import Path

import warnings

import genanki

warnings.filterwarnings("ignore", module="genanki")

from common import ROOT, ROOT_TAG, STATUSES, iter_files, load_file

MODEL_ID = 1794900000001  # SABİT — asla değiştirme
DECK_ID = 1794900000002   # SABİT — asla değiştirme

CSS = (ROOT / "templates" / "style.css").read_text(encoding="utf-8")
FRONT = (ROOT / "templates" / "front.html").read_text(encoding="utf-8")
BACK = (ROOT / "templates" / "back.html").read_text(encoding="utf-8")

MODEL = genanki.Model(
    MODEL_ID,
    "TUS_King_Polished_Cloze",
    fields=[{"name": n} for n in
            ["Text", "Spot", "Ayirici", "Kodlama", "Gorsel", "Kisisel_Notlar", "Kart_Kodu"]],
    templates=[{"name": "Cloze", "qfmt": FRONT, "afmt": BACK}],
    css=CSS,
    model_type=genanki.Model.CLOZE,
    sort_field_index=0,
)


def render_ayirici(items):
    if not items:
        return ""
    lis = []
    for it in items:
        t, d = it.get("terim", ""), it.get("aciklama", "")
        lis.append(f"<li><b>{t}:</b> {d}</li>" if t else f"<li>{d}</li>")
    return "<ul>" + "".join(lis) + "</ul>"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True)
    ap.add_argument("--min-status", default="raw", choices=STATUSES[:4])
    ap.add_argument("--deck-root", default=ROOT_TAG, help="Deste adı (ör. tus-king-polished veya TUS_Ana_Deste::02_tus-king-polished)")
    ap.add_argument("--public", action="store_true", help="Kişisel/dahili ortusme etiketlerini temizle (dış paylaşım için)")
    a = ap.parse_args()
    min_i = STATUSES.index(a.min_status)
    deck = genanki.Deck(DECK_ID, a.deck_root)
    count = 0
    for p in iter_files():
        for n in load_file(p):
            if n.get("merged_into") or n["status"] == "merged":
                continue
            if STATUSES.index(n["status"]) < min_i:
                continue
            tags = list(n.get("tags") or [])
            if a.public:
                tags = [t for t in tags if "::ortusme::" not in t]
            if n["status"] == "raw" and not [t for t in tags if "::konu::" in t]:
                # henüz işlenmemiş: upstream konusunu geçici etiketle
                up = n["upstream_deck"].split("::")[1:]
                tags.append(f"{ROOT_TAG}::upstream::" + "::".join(s.replace(" ", "_") for s in up))
            tags.append(f"{ROOT_TAG}::durum::{n['status']}")
            fields = [
                n["text"], n.get("spot", ""), render_ayirici(n.get("ayirici")),
                n.get("kodlama", ""), n.get("gorsel", ""), n.get("kisisel", ""), html.escape(n["id"]),
            ]
            deck.add_note(genanki.Note(model=MODEL, fields=fields, tags=[t.replace(" ", "_") for t in tags],
                                       guid=n["anki_guid"]))
            count += 1
    out = ROOT / "dist" / f"{ROOT_TAG}_{a.version}.apkg"
    out.parent.mkdir(exist_ok=True)
    genanki.Package(deck).write_to_file(str(out))
    print(f"{count} not -> {out}")


if __name__ == "__main__":
    main()
