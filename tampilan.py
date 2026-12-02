"""Modul tampilan (banner, menu, dan format angka).

Dikerjakan oleh: Joenatan Josep Sarongsong (260211060089)
Branch        : fitur/tampilan
"""


def format_angka(x):
    """Memformat angka agar rapi: 5.0 -> '5', 0.1+0.2 -> '0.3'."""
    return f"{x:.10g}"


def tampilkan_banner():
    print("=" * 40)
    print("       KALKULATOR PYTHON KOLABORASI")
    print("=" * 40)


def tampilkan_menu():
    print("\n--- MENU UTAMA ---")
    print(" 1. Penjumlahan (+)")
    print(" 2. Pengurangan (-)")
    print(" 3. Perkalian (*)")
    print(" 4. Pembagian (/)")
    print(" 5. Pangkat")
    print(" 6. Akar kuadrat")
    print(" 7. Modulus (sisa bagi)")
    print(" 8. Persentase")
    print(" 9. Fungsi ilmiah")
    print("10. Lihat riwayat")
    print("11. Simpan riwayat ke file")
    print("12. Hapus riwayat")
    print(" 0. Keluar")


def tampilkan_menu_ilmiah():
    print("\n--- FUNGSI ILMIAH ---")
    print("1. Faktorial (n!)")
    print("2. Logaritma basis 10")
    print("3. Logaritma natural (ln)")
    print("4. Sinus (sudut dalam derajat)")
    print("5. Cosinus (sudut dalam derajat)")
    print("6. Tangen (sudut dalam derajat)")
