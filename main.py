# Import biblioteki PuLP do programowania liniowego i całkowitoliczbowego
import pulp

# Utworzenie modelu optymalizacyjnego
# LpMaximize oznacza maksymalizację funkcji celu
model = pulp.LpProblem("Produkcja_butow", pulp.LpMaximize)

# =========================
# ZMIENNE DECYZYJNE
# =========================

# Zmienne określają liczbę produkowanych par butów
# lowBound=0 -> wartości nieujemne
# cat="Integer" -> wartości całkowite

walker_m = pulp.LpVariable("Walker_meski", lowBound=0, cat="Integer")
walker_k = pulp.LpVariable("Walker_damski", lowBound=0, cat="Integer")
hiker_m = pulp.LpVariable("Hiker_meski", lowBound=0, cat="Integer")
hiker_k = pulp.LpVariable("Hiker_damski", lowBound=0, cat="Integer")
alpinist = pulp.LpVariable("Alpinist", lowBound=0, cat="Integer")

# =========================
# FUNKCJA CELU
# =========================

# Maksymalizacja całkowitego zysku firmy
# Współczynniki oznaczają zysk z jednej pary danego typu obuwia

model += (
        100 * walker_m +
        150 * walker_k +
        200 * hiker_m +
        300 * hiker_k +
        400 * alpinist
)

# =========================
# OGRANICZENIA
# =========================

# Współczynniki przy zmiennych oznaczają zużycie danego materiału
# na jedną parę konkretnego typu obuwia

# Ograniczenie materiału do uszczelniania
model += (
        2 * walker_m +
        2 * walker_k +
        3 * hiker_m +
        3 * hiker_k +
        6 * alpinist <= 2500
)

# Ograniczenie materiału do ocieplania
model += (
        0.5 * walker_m +
        0.5 * walker_k +
        1 * hiker_m +
        1.5 * hiker_k +
        3 * alpinist <= 800
)

# Ograniczenie materiału na podeszwy
model += (
        3 * walker_m +
        3.5 * walker_k +
        4 * hiker_m +
        4 * hiker_k +
        5 * alpinist <= 5000
)

# =========================
# OGRANICZENIA POPYTU
# =========================

# Maksymalna liczba możliwych do sprzedania par

model += walker_m <= 1500
model += walker_k <= 1500
model += hiker_m <= 800
model += hiker_k <= 200
model += alpinist <= 200

# =========================
# ROZWIĄZANIE MODELU
# =========================

# solve() uruchamia solver CBC
# Solver znajduje najlepsze rozwiązanie
# spełniające wszystkie ograniczenia

model.solve()

# =========================
# WYNIKI
# =========================

# Wyświetlenie statusu rozwiązania
print("Status:", pulp.LpStatus[model.status])

# Wyświetlenie optymalnej liczby produkowanych butów
print("Walker męski:", walker_m.value())
print("Walker damski:", walker_k.value())
print("Hiker męski:", hiker_m.value())
print("Hiker damski:", hiker_k.value())
print("Alpinist:", alpinist.value())

# Wyświetlenie maksymalnego zysku
print("Maksymalny zysk:", pulp.value(model.objective), "PLN")

print("\nZużycie materiałów:")

uszczelnianie = (
    2 * walker_m.value() +
    2 * walker_k.value() +
    3 * hiker_m.value() +
    3 * hiker_k.value() +
    6 * alpinist.value()
)

ocieplanie = (
    0.5 * walker_m.value() +
    0.5 * walker_k.value() +
    1 * hiker_m.value() +
    1.5 * hiker_k.value() +
    3 * alpinist.value()
)

podeszwa = (
    3 * walker_m.value() +
    3.5 * walker_k.value() +
    4 * hiker_m.value() +
    4 * hiker_k.value() +
    5 * alpinist.value()
)

print("Uszczelnianie:", uszczelnianie, "/ 2500")
print("Ocieplanie:", ocieplanie, "/ 800")
print("Podeszwa:", podeszwa, "/ 5000")
