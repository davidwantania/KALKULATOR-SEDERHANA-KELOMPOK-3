"""Modul operasi lanjutan kalkulator.

Dikerjakan oleh: Prince Rafael Pilander (260211060080)
Branch        : fitur/operasi-lanjutan
"""
import math


def pangkat(basis, eksponen):
    """Mengembalikan basis ** eksponen.

    Raises:
        ValueError: jika hasil tidak terdefinisi (mis. akar bilangan negatif)
                    atau terlalu besar untuk dihitung.
    """
    try:
        return math.pow(basis, eksponen)
    except OverflowError:
        raise ValueError("Hasil terlalu besar untuk dihitung.")
    except ValueError:
        raise ValueError("Pangkat tidak terdefinisi untuk angka tersebut.")


def akar_kuadrat(x):
    """Mengembalikan akar kuadrat dari x.

    Raises:
        ValueError: jika x negatif.
    """
    if x < 0:
        raise ValueError("Akar kuadrat tidak bisa dihitung dari bilangan negatif.")
    return math.sqrt(x)


def modulus(a, b):
    """Mengembalikan sisa bagi a % b.

    Raises:
        ZeroDivisionError: jika b bernilai 0.
    """
    if b == 0:
        raise ZeroDivisionError("Modulus dengan nol tidak diperbolehkan.")
    return a % b


def persentase(nilai, persen):
    """Mengembalikan persen% dari nilai (mis. 20% dari 150 = 30)."""
    return nilai * persen / 100
