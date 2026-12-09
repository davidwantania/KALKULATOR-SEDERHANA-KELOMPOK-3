# Judul Program
# Kalkulator Python Kolaborasi

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)

Kalkulator berbasis terminal yang dikembangkan bersama menggunakan Git dan GitHub.


## Pendahuluan
_Belum diisi — bagian Indriani._

## Fitur Utama
- **Operasi dasar**: penjumlahan, pengurangan, perkalian, dan pembagian.
- **Operasi lanjutan**: pangkat, akar kuadrat, modulus (sisa bagi), dan persentase.
- **Fungsi ilmiah**: faktorial, logaritma (basis 10 dan natural), serta sinus, cosinus, dan tangen dengan sudut dalam derajat.
- **Riwayat perhitungan**: melihat, menyimpan ke file `riwayat_kalkulator.txt`, dan menghapus riwayat.
- **Validasi input**: hanya menerima angka, mendukung koma sebagai pemisah desimal, dan meminta ulang jika input salah.
- **Penanganan error**: pembagian dengan nol, akar bilangan negatif, logaritma dari nol atau negatif, dan tangen 90 derajat ditangani dengan pesan yang jelas.
- **Menu interaktif**: seluruh fitur dipilih lewat menu bernomor.
- **Unit test**: pengujian otomatis pada `test_kalkulator.py`.


## Panduan Instalasi
_Belum diisi — bagian Prince._

## Panduan Menjalankan
_Belum diisi — bagian Quentin._

## Dokumentasi Teknis

### Flowchart
_Belum diisi — bagian Adila._

### Penjelasan Flowchart dan Struktur Modul
**Penjelasan alur**

1. Program dimulai dengan menampilkan banner dan menu utama.
2. Pengguna memasukkan nomor menu. Jika bukan angka 0-12, program meminta input ulang.
3. Jika pilihan `0`, program berhenti.
4. Menu 1-9 adalah perhitungan (operasi dasar, lanjutan, persentase, dan fungsi ilmiah). Program meminta angka dan memvalidasinya.
5. Jika perhitungan berhasil, hasil ditampilkan lalu dicatat ke riwayat. Jika gagal (misalnya bagi nol), pesan error ditampilkan.
6. Menu 10-12 mengelola riwayat: melihat, menyimpan ke file, dan menghapus.
7. Setelah setiap proses selesai, program kembali ke menu utama.

**Struktur modul**

| File | Tanggung jawab |
|------|----------------|
| `main.py` | Program utama, menu, dan alur |
| `operasi_dasar.py` | Tambah, kurang, kali, bagi |
| `operasi_lanjutan.py` | Pangkat, akar kuadrat, modulus, persentase |
| `fungsi_ilmiah.py` | Faktorial, logaritma, sinus, cosinus, tangen |
| `riwayat.py` | Pencatatan dan penyimpanan riwayat |
| `validasi.py` | Validasi input pengguna |
| `tampilan.py` | Banner, menu, dan format angka |
| `test_kalkulator.py` | Unit test |

## Daftar Kontributor

| No | Nama Lengkap | NIM | Akun GitHub | Peran |
|----|--------------|-----|-------------|-------|
| 1 | David Rafael Wantania | 260211060082 | [davidwantania](https://github.com/davidwantania) | Project Maintainer |
| 2 | Indriani Datu Mangin | 260211060061 | [manginindrianiatu](https://github.com/manhinindrianidatu-lab) | Contributor |
| 3 | Nathalia Caroline Lowongan | 260211060078 | [nathaliacaroline](https://github.com/nathaliacaroline121209-dev) | Contributor |
| 4 | Prince Rafael Pilander | 260211060080 | [princepilander](https://github.com/princepilander026-coder) | Contributor |
| 5 | Quentin Evander Londah | 260211060081 | [quentinlondah](https://github.com/quentinlondah026) | Contributor |
| 6 | Adila Mishafarrin | 260211060084 | [adilamishafarrin](https://github.com/gottofan-dotcom) | Contributor |
| 7 | Joenatan Josep Sarongsong | 260211060089 | [joenatansarongsong](https://github.com/natansarongsong-hub) | Contributor |
