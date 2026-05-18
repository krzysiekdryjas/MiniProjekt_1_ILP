# MiniProjekt 1 — Zadanie 13
## Programowanie liniowe / całkowitoliczbowe w Pythonie

### Autorzy
- Krzysztof Dryjas
- Michał Janusz

---

# Opis projektu

Projekt przedstawia rozwiązanie problemu optymalizacji produkcji obuwia przy użyciu programowania liniowego całkowitoliczbowego.

Program został napisany w języku Python z wykorzystaniem biblioteki PuLP oraz solvera CBC.

Celem programu jest wyznaczenie optymalnej liczby produkowanych par butów tak, aby:
- zmaksymalizować zysk,
- nie przekroczyć dostępnych materiałów,
- uwzględnić ograniczenia popytu.

---

# Wykorzystane technologie

- Python 3
- PuLP
- CBC Solver
- NumPy
- SciPy

---

# Zastosowana metoda

Problem został rozwiązany jako:

```text
Integer Linear Programming (ILP)
```

czyli programowanie liniowe całkowitoliczbowe.

Model zawiera:
- zmienne decyzyjne,
- funkcję celu,
- ograniczenia liniowe.

Solver CBC wykorzystuje metody:
- Branch and Bound,
- Branch and Cut.

Dodatkowo przygotowano drugą wersję rozwiązania
przy użyciu biblioteki `scipy.optimize.linprog`,
w której model został zapisany w postaci macierzowej.

---

# Instalacja

```bash
pip install pulp scipy numpy
```

---

# Uruchomienie programu

Wersja PuLP:

```bash
python main.py
```

Wersja SciPy:

```bash
python scipy_version.py
```

---

# Funkcja celu

Maksymalizacja całkowitego zysku:

```text
100 * Walker_m
+ 150 * Walker_k
+ 200 * Hiker_m
+ 300 * Hiker_k
+ 400 * Alpinist
```

---

# Ograniczenia

Program uwzględnia:
- ograniczenia materiałów,
- ograniczenia popytu,
- całkowitoliczbowe zmienne decyzyjne.

---

# Wynik programu

Optymalne rozwiązanie:

```text
Walker męski: 0
Walker damski: 950
Hiker męski: 0
Hiker damski: 200
Alpinist: 0
```

Maksymalny zysk:

```text
202500 PLN
```

Obie implementacje zwracają identyczny wynik.

---

# Wnioski

Program poprawnie wyznaczył optymalny plan produkcji spełniający wszystkie ograniczenia.

Najbardziej opłacalna okazała się produkcja:
- Walker damskich,
- Hiker damskich.

Solver automatycznie dobrał rozwiązanie maksymalizujące zysk przy zachowaniu wszystkich ograniczeń.

---

# Struktura projektu

```text
MiniProjekt_1/
│
├── main.py
├── scipy_version.py
├── README.md
└── .gitignore
```

---

# Bibliografia

- https://coin-or.github.io/pulp/
- https://github.com/coin-or/Cbc
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linprog.html