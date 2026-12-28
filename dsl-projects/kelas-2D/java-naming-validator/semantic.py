"""Semantic analysis: memeriksa makna file DSL, lalu menilai nama Java.

Masukan dari parser DSL:
- pattern: nama, regex (tanpa garis miring pembatas), baris
- rule: id, targets, severity, message, baris, conditions
- conditions: daftar (jenis, nilai) dengan jenis match, forbid, min_length,
  allow, atau same_as_class. Nilai match/forbid adalah ("regex", teks) atau
  ("nama", nama pattern), nilai min_length angka, dan nilai allow daftar nama.
"""
import re

ID_SAH = {f"R{i:02d}" for i in range(1, 16)}


def periksa_dsl(patterns, rules):
    """Cari kesalahan yang lolos dari grammar. Hasilnya daftar pesan, kosong berarti sah."""
    salah = []

    def cek_regex(regex, baris):
        try:
            re.compile(regex)
        except re.error as e:
            salah.append(f"baris {baris}: regex /{regex}/ tidak sah ({e})")

    nama_pattern = set()
    for p in patterns:
        if p.nama in nama_pattern:
            salah.append(f"baris {p.baris}: pattern {p.nama} didefinisikan lebih dari sekali")
        nama_pattern.add(p.nama)
        cek_regex(p.regex, p.baris)

    id_dipakai = set()
    for r in rules:
        if r.id not in ID_SAH:
            salah.append(f"baris {r.baris}: ID rule {r.id} di luar R01-R15")
        if r.id in id_dipakai:
            salah.append(f"baris {r.baris}: ID rule {r.id} dipakai lebih dari sekali")
        id_dipakai.add(r.id)

        for jenis, nilai in r.conditions:
            if jenis in ("match", "forbid"):
                bentuk, isi = nilai
                if bentuk == "regex":
                    cek_regex(isi, r.baris)
                elif isi not in nama_pattern:
                    salah.append(f"baris {r.baris}: pattern {isi} pada {r.id} belum didefinisikan")
            elif jenis == "same_as_class" and r.targets != ["constructor"]:
                salah.append(f"baris {r.baris}: same_as class pada {r.id} hanya untuk constructor")
        if all(jenis == "allow" for jenis, _ in r.conditions):
            salah.append(f"baris {r.baris}: {r.id} hanya berisi allow, tidak ada yang diperiksa")
    return salah


def berlaku(rule, nama):
    """Target identifier berlaku untuk semua jenis nama."""
    return nama.jenis in rule.targets or "identifier" in rule.targets


def _terpenuhi(jenis, nilai, nama, regex):
    if jenis in ("match", "forbid"):
        bentuk, isi = nilai
        cocok = re.search(regex[isi] if bentuk == "nama" else isi, nama.teks) is not None
        return cocok == (jenis == "match")
    if jenis == "min_length":
        return len(nama.teks) >= nilai
    if jenis == "same_as_class":
        return nama.teks == nama.kelas
    return True  # allow sudah ditangani di nilai_nama


def nilai_nama(nama, patterns, rules):
    """Kembalikan daftar rule yang dilanggar oleh satu nama."""
    regex = {p.nama: p.regex for p in patterns}
    dilanggar = []
    for r in rules:
        if not berlaku(r, nama):
            continue
        if any(jenis == "allow" and nama.teks in nilai for jenis, nilai in r.conditions):
            continue  # nama dikecualikan dari rule ini
        if not all(_terpenuhi(jenis, nilai, nama, regex) for jenis, nilai in r.conditions):
            dilanggar.append(r)
    return dilanggar
