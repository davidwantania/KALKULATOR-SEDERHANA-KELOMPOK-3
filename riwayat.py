"""Modul riwayat perhitungan.

Dikerjakan oleh: Quentin Evander Londah (260211060081)
Branch        : fitur/riwayat
"""
from datetime import datetime


class Riwayat:
    """Menyimpan daftar perhitungan selama program berjalan."""

    def __init__(self):
        self._data = []

    def tambah(self, ekspresi, hasil):
        """Menambah satu catatan, mis. tambah('2 + 3', '5')."""
        waktu = datetime.now().strftime("%H:%M:%S")
        self._data.append(f"[{waktu}] {ekspresi} = {hasil}")

    def semua(self):
        """Mengembalikan salinan daftar catatan."""
        return list(self._data)

    def kosong(self):
        return len(self._data) == 0

    def hapus(self):
        """Menghapus seluruh catatan."""
        self._data.clear()

    def tampilkan(self):
        """Mencetak seluruh catatan ke layar."""
        if self.kosong():
            print("Riwayat masih kosong.")
            return
        for nomor, baris in enumerate(self._data, start=1):
            print(f"{nomor:>2}. {baris}")

    def simpan_ke_file(self, nama_file="riwayat_kalkulator.txt"):
        """Menyimpan riwayat ke file teks. Mengembalikan jumlah baris tersimpan."""
        with open(nama_file, "w", encoding="utf-8") as f:
            for baris in self._data:
                f.write(baris + "\n")
        return len(self._data)
