#!/usr/bin/env python3
"""Tüm destede metin arar — ikiz/benzer kartları bulmak (birleştirme) için.

    python3 scripts/search.py "dipikolin"
    python3 scripts/search.py "botulinum" "asetilkolin"     # hepsini içerenler
"""
import re
import sys

from common import iter_files, load_file


def plain(s):
    return re.sub(r"\{\{c\d+::(.+?)(?:::.+?)?\}\}", r"[\1]", s)


def main():
    terms = [t.lower() for t in sys.argv[1:]]
    hits = 0
    for p in iter_files():
        for n in load_file(p):
            blob = (n["text"] + " " + n.get("spot", "")).lower()
            if all(t in blob for t in terms):
                hits += 1
                print(f"{n['id']:22s} [{n['status']:8s}] {p.parent.name}/{p.stem[:40]}\n    {plain(n['text'])[:220]}")
    print(f"--- {hits} sonuç")


if __name__ == "__main__":
    main()
