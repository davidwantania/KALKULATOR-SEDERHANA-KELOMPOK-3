"""Program utama: Kalkulator Python Kolaborasi.

Dikerjakan oleh: Indriani Datu Mangin (260211060061)
Branch        : fitur/menu-utama
"""
import fungsi_ilmiah
import operasi_dasar
import operasi_lanjutan
import tampilan
import validasi
from riwayat import Riwayat

# kode menu -> (simbol, nama operasi, fungsi)
OPERASI_BINER = {
    "1": ("+", "Penjumlahan", operasi_dasar.tambah),
    "2": ("-", "Pengurangan", operasi_dasar.kurang),
    "3": ("*", "Perkalian", operasi_dasar.kali),
    "4": ("/", "Pembagian", operasi_dasar.bagi),
    "5": ("^", "Pangkat", operasi_lanjutan.pangkat),
    "7": ("mod", "Modulus", operasi_lanjutan.modulus),
}

# kode menu -> (nama, teks permintaan input, format ekspresi, fungsi)
FUNGSI_ILMIAH = {
    "1": ("Faktorial", "Bilangan bulat : ", "{x}!", fungsi_ilmiah.faktorial),
    "2": ("Logaritma basis 10", "Angka          : ", "log10({x})", fungsi_ilmiah.logaritma_10),
    "3": ("Logaritma natural", "Angka          : ", "ln({x})", fungsi_ilmiah.logaritma_natural),
    "4": ("Sinus", "Sudut (derajat): ", "sin({x} derajat)", fungsi_ilmiah.sinus),
    "5": ("Cosinus", "Sudut (derajat): ", "cos({x} derajat)", fungsi_ilmiah.cosinus),
    "6": ("Tangen", "Sudut (derajat): ", "tan({x} derajat)", fungsi_ilmiah.tangen),
}


def catat(riwayat, ekspresi, hasil):
    """Menampilkan hasil dan menyimpannya ke riwayat."""
    teks_hasil = tampilan.format_angka(hasil)
    print(f"Hasil: {ekspresi} = {teks_hasil}")
    riwayat.tambah(ekspresi, teks_hasil)


def hitung_biner(kode, riwayat):
    simbol, nama, fungsi = OPERASI_BINER[kode]
    print(f"\n-- {nama} --")
    a = validasi.minta_angka("Angka pertama : ")
    b = validasi.minta_angka("Angka kedua   : ")
    try:
        hasil = fungsi(a, b)
    except (ValueError, ZeroDivisionError) as err:
        print(f"Error: {err}")
        return
    catat(riwayat, f"{tampilan.format_angka(a)} {simbol} {tampilan.format_angka(b)}", hasil)


def hitung_akar(riwayat):
    print("\n-- Akar Kuadrat --")
    x = validasi.minta_angka("Angka : ")
    try:
        hasil = operasi_lanjutan.akar_kuadrat(x)
    except ValueError as err:
        print(f"Error: {err}")
        return
    catat(riwayat, f"akar({tampilan.format_angka(x)})", hasil)


def hitung_persen(riwayat):
    print("\n-- Persentase --")
    persen = validasi.minta_angka("Berapa persen : ")
    nilai = validasi.minta_angka("Dari angka    : ")
    hasil = operasi_lanjutan.persentase(nilai, persen)
    catat(riwayat, f"{tampilan.format_angka(persen)}% dari {tampilan.format_angka(nilai)}", hasil)


def hitung_ilmiah(riwayat):
    tampilan.tampilkan_menu_ilmiah()
    kode = validasi.minta_pilihan("Pilih fungsi (1-6): ", FUNGSI_ILMIAH)
    nama, prompt, format_ekspresi, fungsi = FUNGSI_ILMIAH[kode]
    x = validasi.minta_angka(prompt)
    try:
        hasil = fungsi(x)
    except ValueError as err:
        print(f"Error: {err}")
        return
    catat(riwayat, format_ekspresi.format(x=tampilan.format_angka(x)), hasil)


def simpan_riwayat(riwayat):
    if riwayat.kosong():
        print("Riwayat masih kosong, tidak ada yang disimpan.")
        return
    jumlah = riwayat.simpan_ke_file()
    print(f"{jumlah} catatan disimpan ke riwayat_kalkulator.txt")


def main():
    riwayat = Riwayat()
    tampilan.tampilkan_banner()
    pilihan_menu = [str(i) for i in range(0, 13)]

    while True:
        tampilan.tampilkan_menu()
        pilihan = validasi.minta_pilihan("Pilih menu (0-12): ", pilihan_menu)

        if pilihan == "0":
            print("Terima kasih telah menggunakan kalkulator. Sampai jumpa!")
            break
        elif pilihan in OPERASI_BINER:
            hitung_biner(pilihan, riwayat)
        elif pilihan == "6":
            hitung_akar(riwayat)
        elif pilihan == "8":
            hitung_persen(riwayat)
        elif pilihan == "9":
            hitung_ilmiah(riwayat)
        elif pilihan == "10":
            print("\n-- Riwayat Perhitungan --")
            riwayat.tampilkan()
        elif pilihan == "11":
            simpan_riwayat(riwayat)
        elif pilihan == "12":
            riwayat.hapus()
            print("Riwayat dihapus.")


if __name__ == "__main__":
    main()
