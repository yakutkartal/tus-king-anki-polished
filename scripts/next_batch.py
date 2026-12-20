#!/usr/bin/env python3
"""Sıradaki iş paketini work/ klasörüne çıkarır.

Temizleme paketi (varsayılan, 40 'raw' not):
    python3 scripts/next_batch.py
    python3 scripts/next_batch.py --size 30 --branch 04_Mikrobiyoloji

Üst model denetim paketi (200-300 'cleaned' not, orijinal hâlleriyle):
    python3 scripts/next_batch.py --status cleaned --size 250 --audit

Çıktı: work/batch.json  (düzenlenip scripts/apply_batch.py ile geri yazılır)
"""
import argparse
import json

from common import WORK, iter_files, load_file

EDIT_KEYS = ["id", "status", "text", "spot", "ayirici", "kodlama", "tags", "merged_into", "merged_from"]
CTX_KEYS = ["upstream_deck", "upstream_tags"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", type=int, default=40)
    ap.add_argument("--status", default="raw")
    ap.add_argument("--branch", default=None, help="örn. 04_Mikrobiyoloji")
    ap.add_argument("--skip-tag", default=None, help="bu etiketi taşıyan notları atla (örn. tus-king-polished::ortusme::yerel)")
    ap.add_argument("--only-tag", default=None, help="sadece bu etiketi taşıyan notları getir")
    ap.add_argument("--audit", action="store_true", help="orijinal (orig) hâli de ekle")
    a = ap.parse_args()
    batch = []
    for p in iter_files():
        if a.branch and p.parent.name != a.branch:
            continue
        for n in load_file(p):
            if n["status"] != a.status:
                continue
            ntags = n.get("tags") or []
            if a.skip_tag and a.skip_tag in ntags:
                continue
            if a.only_tag and a.only_tag not in ntags:
                continue
            item = {k: n.get(k) for k in EDIT_KEYS}
            item["_context"] = {k: n.get(k) for k in CTX_KEYS}
            if a.audit:
                item["_context"]["orig"] = n.get("orig")
                item["_context"]["log"] = n.get("log")
            batch.append(item)
            if len(batch) >= a.size:
                break
        if len(batch) >= a.size:
            break
    WORK.mkdir(exist_ok=True)
    out = WORK / "batch.json"
    with open(out, "w", encoding="utf-8") as fh:
        json.dump({"mode": "audit" if a.audit else "clean", "notes": batch}, fh, ensure_ascii=False, indent=1)
    print(f"{len(batch)} not -> {out}")
    if batch:
        print("İlk:", batch[0]["id"], "| Dosya bölümü:", batch[0]["_context"]["upstream_deck"])


if __name__ == "__main__":
    main()
