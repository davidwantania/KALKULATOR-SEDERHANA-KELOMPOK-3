"""Unit test untuk Kalkulator Python Kolaborasi.

Dikerjakan oleh: Joenatan Josep Sarongsong (260211060089)
Branch        : fitur/tampilan
Jalankan dengan: python -m unittest -v
"""
import os
import tempfile
import unittest

import fungsi_ilmiah
import operasi_dasar
import operasi_lanjutan
import tampilan
from riwayat import Riwayat


class TestOperasiDasar(unittest.TestCase):
    def test_empat_operasi(self):
        self.assertEqual(operasi_dasar.tambah(2, 3), 5)
        self.assertEqual(operasi_dasar.kurang(5, 8), -3)
        self.assertEqual(operasi_dasar.kali(4, 2.5), 10)
        self.assertEqual(operasi_dasar.bagi(9, 3), 3)

    def test_bagi_nol(self):
        with self.assertRaises(ZeroDivisionError):
            operasi_dasar.bagi(1, 0)


class TestOperasiLanjutan(unittest.TestCase):
    def test_pangkat(self):
        self.assertEqual(operasi_lanjutan.pangkat(2, 10), 1024)

    def test_pangkat_tidak_valid(self):
        with self.assertRaises(ValueError):
            operasi_lanjutan.pangkat(-8, 0.5)
        with self.assertRaises(ValueError):
            operasi_lanjutan.pangkat(10, 10000)

    def test_akar(self):
        self.assertEqual(operasi_lanjutan.akar_kuadrat(144), 12)
        with self.assertRaises(ValueError):
            operasi_lanjutan.akar_kuadrat(-1)

    def test_modulus(self):
        self.assertEqual(operasi_lanjutan.modulus(10, 3), 1)
        with self.assertRaises(ZeroDivisionError):
            operasi_lanjutan.modulus(5, 0)

    def test_persentase(self):
        self.assertEqual(operasi_lanjutan.persentase(150, 20), 30)


class TestFungsiIlmiah(unittest.TestCase):
    def test_faktorial(self):
        self.assertEqual(fungsi_ilmiah.faktorial(0), 1)
        self.assertEqual(fungsi_ilmiah.faktorial(5), 120)

    def test_faktorial_tidak_valid(self):
        for angka in (-1, 2.5, 171):
            with self.assertRaises(ValueError):
                fungsi_ilmiah.faktorial(angka)

    def test_logaritma(self):
        self.assertEqual(fungsi_ilmiah.logaritma_10(1000), 3)
        self.assertEqual(fungsi_ilmiah.logaritma_natural(1), 0)
        with self.assertRaises(ValueError):
            fungsi_ilmiah.logaritma_10(0)
        with self.assertRaises(ValueError):
            fungsi_ilmiah.logaritma_natural(-5)

    def test_trigonometri(self):
        self.assertEqual(fungsi_ilmiah.sinus(30), 0.5)
        self.assertEqual(fungsi_ilmiah.cosinus(60), 0.5)
        self.assertEqual(fungsi_ilmiah.sinus(180), 0)
        self.assertEqual(fungsi_ilmiah.tangen(45), 1)

    def test_tangen_tidak_terdefinisi(self):
        for sudut in (90, 270, -90):
            with self.assertRaises(ValueError):
                fungsi_ilmiah.tangen(sudut)


class TestRiwayat(unittest.TestCase):
    def test_tambah_dan_hapus(self):
        r = Riwayat()
        self.assertTrue(r.kosong())
        r.tambah("2 + 3", "5")
        self.assertEqual(len(r.semua()), 1)
        self.assertIn("2 + 3 = 5", r.semua()[0])
        r.hapus()
        self.assertTrue(r.kosong())

    def test_simpan_ke_file(self):
        r = Riwayat()
        r.tambah("1 + 1", "2")
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "tes.txt")
            self.assertEqual(r.simpan_ke_file(path), 1)
            with open(path, encoding="utf-8") as f:
                self.assertIn("1 + 1 = 2", f.read())


class TestTampilan(unittest.TestCase):
    def test_format_angka(self):
        self.assertEqual(tampilan.format_angka(5.0), "5")
        self.assertEqual(tampilan.format_angka(0.1 + 0.2), "0.3")
        self.assertEqual(tampilan.format_angka(2.5), "2.5")


if __name__ == "__main__":
    unittest.main()
