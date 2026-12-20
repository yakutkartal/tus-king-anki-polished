#!/usr/bin/env python3
"""İlerleme durumunu hesaplar ve PROGRESS.md dosyasını yeniden yazar.

    python3 scripts/stats.py
"""
from collections import Counter, defaultdict

from common import ROOT, STATUSES, iter_files, load_file


def main():
    per = defaultdict(Counter)
    total = Counter()
    yields = Counter()
    for p in iter_files():
        for n in load_file(p):
            per[p.parent.name][n["status"]] += 1
            total[n["status"]] += 1
            for t in n.get("tags", []):
                if "::yield::" in t:
                    yields[t.split("::")[-1]] += 1
    allc = sum(total.values())
    done = allc - total["raw"]
    lines = ["# İlerleme (otomatik — `python3 scripts/stats.py`)", "",
             f"**Toplam:** {allc} not · **İşlenen:** {done} (%{done / allc * 100:.1f})", "",
             "| Ders | " + " | ".join(STATUSES) + " |", "|---|" + "---:|" * len(STATUSES)]
    for b in sorted(per):
        lines.append(f"| {b} | " + " | ".join(str(per[b][s]) for s in STATUSES) + " |")
    lines.append("| **TOPLAM** | " + " | ".join(f"**{total[s]}**" for s in STATUSES) + " |")
    lines += ["", f"**Yield dağılımı:** high={yields['high']} · medium={yields['medium']} · low={yields['low']}", ""]
    (ROOT / "PROGRESS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
