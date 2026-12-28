"""Uji extractor. Jalankan dari folder proyek: python -m unittest test_cases/test_extractor.py -v"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from extractor import JavaSyntaxError, ekstrak  # noqa: E402


class TestExtractor(unittest.TestCase):
    def test_bentuk_deklarasi_lain(self):
        kode = """record Titik(int px) { Titik { } }
@interface Info { String nilai(); }
class A {
  int a1, a2;
  <U> void f(int... angka) {
    for (String s1 : x) { }
    try (var r1 = y) { } catch (Exception e1) { }
    F g1 = z1 -> z1; F g2 = (z2, z3) -> z2;
    if (o instanceof String t1) { }
    if (o instanceof String) { }
    if (o instanceof Titik(int q1, var q2)) { }
    for (var _ : x) { }
  }
}"""
        hasil = [(n.teks, n.jenis, n.baris) for n in ekstrak(kode)]
        self.assertEqual(hasil, [
            ("Titik", "class", 1), ("px", "parameter", 1), ("Titik", "constructor", 1),
            ("Info", "interface", 2), ("nilai", "method", 2),
            ("A", "class", 3), ("a1", "field", 4), ("a2", "field", 4),
            ("U", "type_variable", 5), ("f", "method", 5), ("angka", "parameter", 5),
            ("s1", "local_variable", 6), ("r1", "local_variable", 7), ("e1", "parameter", 7),
            ("g1", "local_variable", 8), ("z1", "parameter", 8),
            ("g2", "local_variable", 8), ("z2", "parameter", 8), ("z3", "parameter", 8),
            ("t1", "local_variable", 9), ("q1", "local_variable", 11), ("q2", "local_variable", 11),
        ])

    def test_kode_java_rusak(self):
        with self.assertRaisesRegex(JavaSyntaxError, "baris 2"):
            ekstrak("class A {\n  int = 5;\n}")

    def test_ekspresi_panjang(self):
        kode = 'class A { String teks = "a"' + ' + "a"' * 5000 + "; }"
        self.assertEqual([n.teks for n in ekstrak(kode)], ["A", "teks"])


if __name__ == "__main__":
    unittest.main()
