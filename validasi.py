"""Modul validasi input pengguna.

Dikerjakan oleh: David Rafael Wantania (260211060082)
Branch        : fitur/validasi-input
"""
import math


def minta_angka(pesan):
    """Meminta angka dari pengguna sampai input valid.

    Mendukung koma sebagai pemisah desimal (3,5) dan menolak nan/inf.
    """
    while True:
        teks = input(pesan).strip().replace(",", ".")
        try:
            angka = float(teks)
        except ValueError:
            print("  Input tidak valid. Masukkan angka, contoh: 12 atau 3.5")
            continue
        if not math.isfinite(angka):
            print("  Angka tidak valid. Masukkan angka biasa.")
            continue
        return angka


def minta_pilihan(pesan, pilihan_valid):
    """Meminta pilihan menu sampai termasuk dalam pilihan_valid."""
    pilihan_valid = list(pilihan_valid)
    while True:
        pilihan = input(pesan).strip()
        if pilihan in pilihan_valid:
            return pilihan
        print("  Pilihan tidak tersedia. Coba lagi.")
