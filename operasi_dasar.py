"""Modul operasi dasar kalkulator.

Dikerjakan oleh: Nathalia Caroline Lowongan (260211060078)
Branch        : fitur/operasi-dasar
"""


def tambah(a, b):
    """Mengembalikan hasil a + b."""
    return a + b


def kurang(a, b):
    """Mengembalikan hasil a - b."""
    return a - b


def kali(a, b):
    """Mengembalikan hasil a * b."""
    return a * b


def bagi(a, b):
    """Mengembalikan hasil a / b.

    Raises:
        ZeroDivisionError: jika b bernilai 0.
    """
    if b == 0:
        raise ZeroDivisionError("Tidak bisa membagi dengan nol.")
    return a / b
