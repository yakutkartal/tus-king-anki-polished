#!/usr/bin/env python3
"""Upstream tus_king .apkg dosyasını yapılandırılmış JSON kaynak dosyalarına çevirir.

TEK SEFERLİK çalıştırılır (Aşama 0). Sonrasında tek doğruluk kaynağı data/notes/*.json dosyalarıdır.

Kullanım:
    python3 scripts/extract.py path/to/tus_king_15.11.26_v1.6.apkg

Yapılan otomatik temizlik (tıbbi içeriğe DOKUNMAZ):
  * Sıfır genişlikli görünmez Unicode filigran karakterleri silinir.
  * Inline style'lı Back Extra HTML'i ayrıştırılıp ayrı alanlara bölünür
    (spot / ayirici[] / kodlama). Stil artık şablonun CSS'indedir.
  * Lisans/bildirim footer'ı nottan çıkarılır, şablona sabit olarak taşınır.
"""
import json
import re
import sqlite3
import sys
import tempfile
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "notes"
ZW = re.compile(r"[\u200b\u200c\u200d\u2060\ufeff]")


def strip_zw(s: str) -> str:
    return ZW.sub("", s or "")


def slug(s: str) -> str:
    s = re.sub(r"[^\w]+", "_", s, flags=re.UNICODE).strip("_")
    return s


def parse_back(html: str):
    html = strip_zw(html)
    spot = ""
    m = re.search(r"🎯 TUS Mekanizma &(?:amp;)? Spot:</b>\s*(.*?)</div>", html, re.S)
    if m:
        spot = m.group(1).strip()
    ayirici = []
    m = re.search(r"🔍 360° Öncül &(?:amp;)? Çeldirici Ayırıcı Tanısı:</b>\s*(?:<br>)?(.*?)</div>", html, re.S)
    if m:
        for raw in re.split(r"<br\s*/?>", m.group(1)):
            raw = raw.strip()
            if not raw:
                continue
            raw = re.sub(r"^•\s*", "", raw)
            bm = re.match(r"^(?:<b>)?(.+?)(?::</b>|</b>:|:)\s*(.*)$", raw, re.S)
            if bm:
                term = re.sub(r"</?b>", "", bm.group(1)).strip()
                ayirici.append({"terim": term, "aciklama": bm.group(2).strip()})
            else:
                ayirici.append({"terim": "", "aciklama": raw})
    kodlama = ""
    m = re.search(r"🧠 Kodlama / İpucu:</b>\s*(.*?)</div>", html, re.S)
    if m:
        kodlama = m.group(1).strip()
    parsed_ok = bool(spot) or bool(ayirici)
    return spot, ayirici, kodlama, parsed_ok


def main(apkg: str):
    with tempfile.TemporaryDirectory() as td:
        with zipfile.ZipFile(apkg) as z:
            z.extractall(td)
        db = Path(td) / "collection.anki21"
        if not db.exists():
            db = Path(td) / "collection.anki2"
        con = sqlite3.connect(db)
        cur = con.cursor()
        decks = json.loads(cur.execute("select decks from col").fetchone()[0])
        # note -> deck (ilk kartın destesi)
        note_deck = {}
        for nid, did in cur.execute("select nid, did from cards order by ord"):
            note_deck.setdefault(nid, did)
        groups = defaultdict(list)
        unparsed = 0
        seen = set()
        for nid, guid, tags, flds in cur.execute("select id, guid, tags, flds from notes order by id"):
            f = flds.split("\x1f")
            text = strip_zw(f[0]).strip()
            back = f[1] if len(f) > 1 else ""
            kisisel = strip_zw(f[2]).strip() if len(f) > 2 else ""
            spot, ayirici, kodlama, ok = parse_back(back)
            code_m = re.search(r'data-os-id="([^"]+)"', back) or re.search(r"<code>([^<]+)</code>", f[3] if len(f) > 3 else "")
            code = code_m.group(1) if code_m else f"TK-NID-{nid}"
            if code in seen:
                code = f"{code}-{nid}"
            seen.add(code)
            deck = decks.get(str(note_deck.get(nid)), {}).get("name", "tus_king::_Atanmamis")
            note = {
                "id": code,
                "anki_guid": guid,
                "upstream_nid": nid,
                "status": "raw",
                "text": text,
                "spot": spot,
                "ayirici": ayirici,
                "kodlama": kodlama,
                "kisisel": kisisel,
                "tags": [],
                "upstream_deck": deck,
                "upstream_tags": [t for t in tags.split() if t],
                "merged_from": [],
                "merged_into": None,
                "log": [],
            }
            if not ok:
                note["back_raw_html"] = strip_zw(back)
                unparsed += 1
            parts = deck.split("::")
            branch = slug(parts[1]) if len(parts) > 1 else "00_Diger"
            sub = slug("__".join(parts[2:])) if len(parts) > 2 else "genel"
            groups[(branch, sub)].append(note)
        OUT.mkdir(parents=True, exist_ok=True)
        total = 0
        for (branch, sub), notes in sorted(groups.items()):
            d = OUT / branch
            d.mkdir(exist_ok=True)
            name = sub[:120] + ".json"
            with open(d / name, "w", encoding="utf-8") as fh:
                json.dump(notes, fh, ensure_ascii=False, indent=1)
            total += len(notes)
        print(f"{total} not, {len(groups)} dosya yazıldı. Back Extra ayrıştırılamayan: {unparsed}")


if __name__ == "__main__":
    main(sys.argv[1])
