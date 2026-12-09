# Judul Program
# Kalkulator Python Kolaborasi

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)

Kalkulator berbasis terminal yang dikembangkan bersama menggunakan Git dan GitHub.


## Pendahuluan
Kalkulator Python Kolaborasi adalah aplikasi kalkulator berbasis terminal (command line) yang ditulis dengan bahasa Python. Program ini membantu pengguna melakukan perhitungan sehari-hari, mulai dari operasi dasar hingga fungsi ilmiah, serta menyimpan riwayat perhitungannya.

Proyek ini dibuat oleh tujuh mahasiswa sebagai tugas mata kuliah sekaligus sarana belajar berkolaborasi dengan Git dan GitHub. Setiap anggota mengerjakan satu modul pada branch tersendiri, lalu menggabungkannya ke branch `main` melalui Pull Request. Program hanya memakai pustaka standar Python, sehingga tidak memerlukan instalasi library tambahan.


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
**Prasyarat**
- Python 3.8 atau lebih baru (cek dengan `python --version`)
- Git (cek dengan `git --version`)

**Langkah instalasi**

1. Unduh (clone) repository:
   ```bash
   git clone https://github.com/davidwantania/kalkulator-kolaborasi.git
   ```
2. Masuk ke folder proyek:
   ```bash
   cd kalkulator-kolaborasi
   ```
3. Tidak ada library tambahan yang perlu dipasang karena program hanya memakai pustaka standar Python, jadi tidak perlu `pip install`.

Alternatif tanpa Git: klik tombol **Code → Download ZIP** di halaman repository, lalu ekstrak file ZIP tersebut.


## Panduan Menjalankan
Jalankan perintah berikut di dalam folder proyek:

```bash
python main.py
```

Di Mac atau Linux, gunakan `python3 main.py` jika perintah di atas tidak dikenali.

**Cara menggunakan**
1. Ketik nomor menu (0-12), lalu tekan Enter.
2. Masukkan angka sesuai permintaan di layar.
3. Hasil ditampilkan dan otomatis dicatat ke riwayat.
4. Ketik `0` untuk keluar.

**Contoh sesi**

```
Pilih menu (0-12): 1

-- Penjumlahan --
Angka pertama : 12
Angka kedua   : 8
Hasil: 12 + 8 = 20
```

**Menjalankan unit test**

```bash
python -m unittest -v
```


## Dokumentasi Teknis

### Flowchart
Diagram alur program utama (dirender otomatis oleh GitHub):

```mermaid
flowchart TD
    A(["Mulai"]) --> B["Tampilkan banner dan menu utama"]
    B --> C["Pengguna memasukkan pilihan menu 0-12"]
    C --> D{"Pilihan valid?"}
    D -->|"Tidak"| C
    D -->|"Ya"| E{"Pilihan = 0?"}
    E -->|"Ya"| Z(["Selesai"])
    E -->|"Tidak"| F{"Jenis menu"}
    F -->|"1-9 Perhitungan"| G["Pengguna memasukkan angka (divalidasi)"]
    F -->|"10-12 Riwayat"| K["Lihat, simpan, atau hapus riwayat"]
    G --> H{"Perhitungan berhasil?"}
    H -->|"Ya"| I["Tampilkan hasil dan catat ke riwayat"]
    H -->|"Tidak"| J["Tampilkan pesan error"]
    I --> B
    J --> B
    K --> B
```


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
