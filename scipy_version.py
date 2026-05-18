# Import bibliotek:
# numpy - operacje na macierzach i wektorach
# linprog - solver programowania liniowego z biblioteki SciPy
import numpy as np
from scipy.optimize import linprog

# =========================
# ZMIENNE DECYZYJNE
# =========================

# Kolejność zmiennych w modelu:
# x0 - Walker męski
# x1 - Walker damski
# x2 - Hiker męski
# x3 - Hiker damski
# x4 - Alpinist

names = [
    "Walker męski",
    "Walker damski",
    "Hiker męski",
    "Hiker damski",
    "Alpinist"
]

# =========================
# FUNKCJA CELU
# =========================

# Wektor funkcji celu.
# Każda wartość oznacza zysk z jednej pary obuwia.

# linprog domyślnie MINIMALIZUJE funkcję celu,
# dlatego zyski zapisujemy jako wartości ujemne.

c = np.array([
    -100,
    -150,
    -200,
    -300,
    -400
])

# =========================
# OGRANICZENIA
# =========================

# A_ub - macierz współczynników ograniczeń
# Każdy wiersz oznacza jedno ograniczenie.

A_ub = np.array([

    # Ograniczenie materiału do uszczelniania
    [2, 2, 3, 3, 6],

    # Ograniczenie materiału do ocieplania
    [0.5, 0.5, 1, 1.5, 3],

    # Ograniczenie materiału na podeszwy
    [3, 3.5, 4, 4, 5]
])

# b_ub - prawa strona ograniczeń
# Odpowiada kolejnym ograniczeniom z macierzy A_ub

b_ub = np.array([
    2500,  # uszczelnianie
    800,  # ocieplanie
    5000  # podeszwy
])

# =========================
# ZAKRES ZMIENNYCH
# =========================

# Zakresy zmiennych:
# (dolna_granica, górna_granica)
# Dolna granica 0 oznacza, że produkcja nie może być ujemna.
# Górna granica oznacza maksymalny popyt na dany typ obuwia.
bounds = [
    (0, 1500),  # Walker męski
    (0, 1500),  # Walker damski
    (0, 800),  # Hiker męski
    (0, 200),  # Hiker damski
    (0, 200)  # Alpinist
]

# =========================
# CAŁKOWITOLICZBOWOŚĆ
# =========================

# np.ones(5) tworzy tablicę [1, 1, 1, 1, 1]
# W linprog wartość 1 oznacza zmienną całkowitą
integrality = np.ones(5)

# =========================
# ROZWIĄZANIE MODELU
# =========================

# Uruchomienie solvera HiGHS

result = linprog(
    c=c,
    A_ub=A_ub,
    b_ub=b_ub,
    bounds=bounds,
    integrality=integrality,
    method="highs"
)

# c              -> funkcja celu
# A_ub           -> lewa strona ograniczeń typu <=
# b_ub           -> prawa strona ograniczeń typu <=
# bounds         -> zakres zmiennych
# integrality    -> informacja, które zmienne są całkowite
# method="highs" -> użycie solvera HiGHS

# =========================
# WYNIKI
# =========================

# Informacja o statusie rozwiązania
print("Status:", result.message)

# Wyświetlenie optymalnej liczby produkowanych butów
for name, value in zip(names, result.x):
    print(name + ":", value)

# Funkcja celu była zapisana z minusem,
# dlatego końcowy wynik mnożymy przez -1

print("Maksymalny zysk:", -result.fun, "PLN")
