"""Ortak yardımcılar: not dosyalarını yükleme/kaydetme, doğrulama."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "data" / "notes"
WORK = ROOT / "work"
ROOT_TAG = "tus-king-polished"

STATUSES = ["raw", "cleaned", "audited", "approved", "merged"]
YIELDS = {"high", "medium", "low"}
TIPS = {
    "tani_kriteri", "ilk_tercih_tedavi", "tedavi", "mekanizma", "en_sik", "yan_etki",
    "ayirici_tani", "anatomik_komsuluk", "innervasyon_kanlanma", "etiyoloji_etken",
    "patoloji_bulgu", "laboratuvar", "klinik_bulgu", "tanim", "siniflama", "genetik",
    "epidemiyoloji", "kontrendikasyon", "etkilesim", "komplikasyon", "embriyoloji",
    "fizyoloji", "sayisal_deger", "kilavuz",
}
QA = {"needs_visual", "fixed_medical", "fixed_format", "fixed_deck", "merged",
      "needs_guideline_check", "uncertain", "upstream_issue"}

CLOZE = re.compile(r"\{\{c(\d+)::(.+?)(?:::(.+?))?\}\}", re.S)


def iter_files():
    return sorted(NOTES.glob("*/*.json"))


def load_file(p):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def save_file(p, notes):
    with open(p, "w", encoding="utf-8") as fh:
        json.dump(notes, fh, ensure_ascii=False, indent=1)
        fh.write("\n")


def load_all():
    """{id: (path, index, note)}"""
    out = {}
    for p in iter_files():
        for i, n in enumerate(load_file(p)):
            out[n["id"]] = (p, i, n)
    return out


def validate(n):
    """Bir notun 'cleaned' veya üstü statüye geçebilmesi için kuralları kontrol eder. Hata listesi döner."""
    errs = []
    if n.get("status") == "merged" or n.get("merged_into"):
        if not n.get("merged_into"):
            errs.append("merged statüsünde merged_into boş")
        return errs
    text = n.get("text", "")
    cl = CLOZE.findall(text)
    if not cl:
        errs.append("cloze yok")
    if text.count("{{") != text.count("}}"):
        errs.append("süslü parantez dengesiz")
    nums = sorted({int(c[0]) for c in cl})
    if nums and nums != list(range(1, len(nums) + 1)):
        errs.append(f"cloze numaraları ardışık değil: {nums}")
    for num, ans, hint in cl:
        if hint and hint.strip() in {"Pediatrik sendrom / Bulgular", "Fizyolojik mekanizma / Yapı",
                                     "Klinik tanı / Belirteç / Tedavi", "İlaç / Reseptör / Etki",
                                     "Mikroorganizma / Virülans / Tanı", "Klinik spot kavram",
                                     "Patolojik bulgu / Gen / Tümör", "Cerrahi patoloji / Yaklaşım",
                                     "Obstetrik / Jinekolojik spot", "Enzim / Metabolit / Molekül"}:
            errs.append(f"jenerik şablon hint kaldı: c{num}='{hint}'")
    if "<" in text and re.search(r"<(?!/?(b|i|u|sub|sup|br)\b)[a-zA-Z/]", text):
        errs.append("ön yüzde izin verilmeyen HTML")
    tags = n.get("tags", [])
    if not any(t.startswith(f"{ROOT_TAG}::konu::") for t in tags):
        errs.append("konu etiketi yok")
    ys = [t for t in tags if t.startswith(f"{ROOT_TAG}::yield::")]
    if len(ys) != 1 or ys[0].split("::")[-1] not in YIELDS:
        errs.append("tam olarak bir geçerli yield etiketi gerekli")
    tips = [t for t in tags if t.startswith(f"{ROOT_TAG}::tip::")]
    if not tips:
        errs.append("en az bir tip etiketi gerekli")
    for t in tips:
        if t.split("::")[-1] not in TIPS:
            errs.append(f"bilinmeyen tip: {t} (docs/TAGS.md + scripts/common.py TIPS'e ekle)")
    for t in tags:
        if not t.startswith(ROOT_TAG + "::"):
            errs.append(f"etiket kök ile başlamıyor: {t}")
        if " " in t:
            errs.append(f"etikette boşluk: {t}")
        if t.startswith(f"{ROOT_TAG}::qa::") and t.split("::")[-1] not in QA:
            errs.append(f"bilinmeyen qa etiketi: {t}")
    if not n.get("spot"):
        errs.append("spot boş")
    return errs
