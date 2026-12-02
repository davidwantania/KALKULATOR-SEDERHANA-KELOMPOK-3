"""Modul fungsi ilmiah kalkulator (faktorial, logaritma, trigonometri).

Dikerjakan oleh: Adila Mishafarrin (260211060084)
Branch        : fitur/fungsi-ilmiah
"""
import math


def _rapikan(x):
    """Membulatkan galat floating point, mis. sin(180) -> 0 bukan 1.2e-16."""
    return round(x, 10) + 0.0


def faktorial(n):
    """Mengembalikan n! untuk bilangan bulat 0 sampai 170.

    Raises:
        ValueError: jika n bukan bilangan bulat, negatif, atau lebih dari 170.
    """
    if not float(n).is_integer() or n < 0:
        raise ValueError("Faktorial hanya untuk bilangan bulat tidak negatif.")
    if n > 170:
        raise ValueError("Angka terlalu besar (maksimal 170).")
    return float(math.factorial(int(n)))


def logaritma_10(x):
    """Mengembalikan logaritma basis 10 dari x (x harus positif)."""
    if x <= 0:
        raise ValueError("Logaritma hanya untuk bilangan positif.")
    return _rapikan(math.log10(x))


def logaritma_natural(x):
    """Mengembalikan logaritma natural (ln) dari x (x harus positif)."""
    if x <= 0:
        raise ValueError("Logaritma hanya untuk bilangan positif.")
    return _rapikan(math.log(x))


def sinus(derajat):
    """Mengembalikan sin dari sudut dalam derajat."""
    return _rapikan(math.sin(math.radians(derajat)))


def cosinus(derajat):
    """Mengembalikan cos dari sudut dalam derajat."""
    return _rapikan(math.cos(math.radians(derajat)))


def tangen(derajat):
    """Mengembalikan tan dari sudut dalam derajat.

    Raises:
        ValueError: jika sudut 90, 270, dst. (tan tidak terdefinisi).
    """
    if (derajat - 90) % 180 == 0:
        raise ValueError("Tangen tidak terdefinisi untuk sudut tersebut.")
    return _rapikan(math.tan(math.radians(derajat)))
