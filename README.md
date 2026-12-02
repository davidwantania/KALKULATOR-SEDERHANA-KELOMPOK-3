# Kalkulator Python Kolaborasi

Program kalkulator berbasis terminal (CLI) yang dikembangkan secara kolaboratif
menggunakan Git dan GitHub untuk tugas mata kuliah.

## Fitur
- Operasi dasar: tambah, kurang, kali, bagi
- Operasi lanjutan: pangkat, akar kuadrat, modulus, persentase
- Fungsi ilmiah: faktorial, logaritma (basis 10 dan natural), sinus, cosinus, tangen
- Riwayat perhitungan (dapat disimpan ke file teks)
- Validasi input dan penanganan error (mis. bagi nol)

## Cara Menjalankan
Prasyarat: Python 3.8 atau lebih baru.

```bash
git clone https://github.com/davidwantania/kalkulator-kolaborasi.git
cd kalkulator-kolaborasi
python main.py
```

Menjalankan unit test:

```bash
python -m unittest -v
```

## Struktur Proyek

| File | Fungsi | Pengerjaan |
|------|--------|-----------|
| `main.py` | Program utama & menu | Indriani Datu Mangin |
| `operasi_dasar.py` | + - * / | Nathalia Caroline Lowongan |
| `operasi_lanjutan.py` | pangkat, akar, modulus, persen | Prince Rafael Pilander |
| `riwayat.py` | riwayat perhitungan | Quentin Evander Londah |
| `validasi.py` | validasi input | David Rafael Wantania |
| `fungsi_ilmiah.py` | faktorial, logaritma, trigonometri | Adila Mishafarrin |
| `tampilan.py`, `test_kalkulator.py` | tampilan menu & unit test | Joenatan Josep Sarongsong |

## Anggota Kelompok

| Nama | NIM | Peran |
|------|-----|-------|
| David Rafael Wantania | 260211060082 | Project Maintainer |
| Indriani Datu Mangin | 260211060061 | Contributor |
| Nathalia Caroline Lowongan | 260211060078 | Contributor |
| Prince Rafael Pilander | 260211060080 | Contributor |
| Quentin Evander Londah | 260211060081 | Contributor |
| Adila Mishafarrin | 260211060084 | Contributor |
| Joenatan Josep Sarongsong | 260211060089 | Contributor |

## Alur Kolaborasi
Setiap fitur dikerjakan di branch terpisah (`fitur/...`), lalu digabungkan ke
branch `main` melalui Pull Request yang ditinjau oleh Project Maintainer.
