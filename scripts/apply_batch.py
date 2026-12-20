#!/usr/bin/env python3
"""Düzenlenmiş work/batch.json'u doğrular ve data/notes/ içine geri yazar.

    python3 scripts/apply_batch.py                      # temizleme: raw -> cleaned
    python3 scripts/apply_batch.py --set-status audited # üst model denetimi sonrası
    python3 scripts/apply_batch.py --dry-run            # sadece doğrula

Kurallar:
  * Doğrulamadan geçmeyen tek bir not bile varsa HİÇBİR ŞEY yazılmaz.
  * İlk değişiklikte notun upstream hâli 'orig' alanına bir kez kaydedilir (diff/denetim için).
  * Birleştirme: kaybolan nota "merged_into": "<hedef id>" yazılır, hedef nota
    "merged_from": [...] eklenir; hedef not da aynı pakette olmalı ya da zaten dosyada bulunmalı.
  * Her not "log" alanına kısa bir değişiklik notu alır (batch içindeki "_change" alanından).
"""
import argparse
import datetime
import json
import sys

from common import ROOT_TAG, WORK, load_all, save_file, validate

EDITABLE = ["text", "spot", "ayirici", "kodlama", "tags", "merged_into", "merged_from"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default=str(WORK / "batch.json"))
    ap.add_argument("--set-status", default="cleaned", choices=["cleaned", "audited", "approved"])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    batch = json.load(open(a.file, encoding="utf-8"))["notes"]
    db = load_all()
    errors = {}
    for item in batch:
        if item["id"] not in db:
            errors[item["id"]] = ["veritabanında yok"]
            continue
        cand = dict(db[item["id"]][2])
        for k in EDITABLE:
            if k in item:
                cand[k] = item[k]
        if cand.get("merged_into"):
            cand["status"] = "merged"
            if cand["merged_into"] not in db:
                errors.setdefault(item["id"], []).append("merged_into hedefi bulunamadı")
        e = validate(cand)
        if e:
            errors.setdefault(item["id"], []).extend(e)
    if errors:
        print(f"DOĞRULAMA HATASI ({len(errors)} not) — hiçbir şey yazılmadı:")
        for k, v in errors.items():
            print(f"  {k}: {'; '.join(v)}")
        sys.exit(1)
    if a.dry_run:
        print(f"OK — {len(batch)} not geçerli (dry-run).")
        return
    today = datetime.date.today().isoformat()
    touched = {}
    for item in batch:
        p, i, n = db[item["id"]]
        if "orig" not in n:
            n["orig"] = {k: n.get(k) for k in ["text", "spot", "ayirici", "kodlama"]}
        for k in EDITABLE:
            if k in item:
                n[k] = item[k]
        n["status"] = "merged" if n.get("merged_into") else a.set_status
        if n["status"] == "merged":
            n["tags"] = sorted(set(n.get("tags", [])) | {f"{ROOT_TAG}::qa::merged"})
        n.setdefault("log", []).append({"date": today, "status": n["status"],
                                        "change": item.get("_change", "")})
        touched.setdefault(p, None)
    # dosyaları yeniden yazmak için tümünü tekrar grupla
    by_file = {}
    for nid, (p, i, n) in db.items():
        by_file.setdefault(p, []).append((i, n))
    for p in touched:
        save_file(p, [n for i, n in sorted(by_file[p], key=lambda x: x[0])])
    print(f"Yazıldı: {len(batch)} not -> statü '{a.set_status}' ({len(touched)} dosya).")


if __name__ == "__main__":
    main()
