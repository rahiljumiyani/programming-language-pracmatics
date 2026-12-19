import csv
import sys
from pathlib import Path

from lark import Lark
from lark.exceptions import LarkError

# Kolom yang dikenal DSL beserta tipenya
KOLOM = {"nama": "teks", "umur": "angka", "email": "teks"}

GRAMMAR = Path(__file__).with_name("grammar.lark").read_text(encoding="utf-8")
parser = Lark(GRAMMAR, parser="lalr")


def cek_semantik(pohon):
    """Cek apakah perintah masuk akal (susunannya sudah dicek grammar)."""
    errors = []
    for p in pohon.children:
        kolom = str(p.children[0])
        if kolom not in KOLOM:
            errors.append(f"Kolom '{kolom}' tidak dikenal")
        elif p.data == "between":
            bawah, atas = int(p.children[1]), int(p.children[2])
            if KOLOM[kolom] != "angka":
                errors.append(f"BETWEEN hanya untuk angka, '{kolom}' bertipe teks")
            if bawah > atas:
                errors.append(f"Batas BETWEEN terbalik: {bawah} AND {atas}")
        elif KOLOM[kolom] != "teks":
            nama_perintah = "CONTAINS" if p.data == "contains" else str(p.children[1])
            errors.append(f"{nama_perintah} hanya untuk teks, '{kolom}' bertipe angka")
    return errors


def jalankan(pohon, baris):
    """Jalankan semua perintah pada satu baris data, sesuai urutan penulisan."""
    hasil = dict(baris)
    errors = []
    for p in pohon.children:
        kolom = str(p.children[0])
        nilai = hasil.get(kolom) or ""
        if p.data == "transform":
            if p.children[1] == "TRIM":
                hasil[kolom] = nilai.strip()
            else:
                hasil[kolom] = nilai.title()
        elif p.data == "between":
            bawah, atas = int(p.children[1]), int(p.children[2])
            try:
                lolos = bawah <= int(nilai) <= atas
            except ValueError:
                lolos = False
            if not lolos:
                errors.append(f"{kolom} '{nilai}' harus antara {bawah} dan {atas}")
        else:
            cari = p.children[1][1:-1]  # buang tanda kutip
            if cari not in nilai:
                errors.append(f"{kolom} '{nilai}' harus mengandung '{cari}'")
    return hasil, errors


def main():
    if len(sys.argv) != 3:
        sys.exit("Cara pakai: python main.py aturan.dsl data.csv")

    try:
        pohon = parser.parse(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except LarkError as e:
        sys.exit(f"SYNTAX ERROR:\n{e}")

    errors = cek_semantik(pohon)
    if errors:
        sys.exit("SEMANTIC ERROR:\n" + "\n".join(errors))

    with open(sys.argv[2], newline="", encoding="utf-8") as f:
        for nomor, baris in enumerate(csv.DictReader(f), start=1):
            hasil, errors = jalankan(pohon, baris)
            status = "DITOLAK" if errors else "LOLOS"
            print(f"Baris {nomor}: {status} {hasil}")
            for e in errors:
                print(f"  - {e}")


if __name__ == "__main__":
    main()
