# METADANE

**Dziedzina:** Fizyka (elektryczność) + podstawy analizy danych

**Sektor:** Elektronika użytkowa

**Poziom trudności:** Podstawowy

**Maksymalna liczba punktów:** 35 pkt

---

# Treść zadania

Producent powerbanków testuje nowy akumulator litowo-jonowy. Podczas rozładowywania napięcie akumulatora stopniowo spada.

Przybliżony model napięcia opisuje funkcja:
$$U(t)=5-0.15t$$

gdzie:

* (U(t)) — napięcie [V],
* (t) — czas pracy [h].

Model jest ważny dla:

[
0 \le t \le 20
]

---

## Zadanie 1 — Obliczenia manualne (10 pkt)

1. Oblicz napięcie po:

   * 2 h,
   * 5 h,
   * 10 h,
   * 15 h.

2. Wyznacz czas, po którym napięcie spadnie do:

   * 4 V,
   * 3 V.

3. Oblicz średni spadek napięcia na godzinę.

---

## Zadanie 2 — NumPy + Matplotlib (10 pkt)

1. Wygeneruj za pomocą NumPy wektor czasu od 0 do 20 h.

2. Oblicz wartości napięcia dla każdego punktu.

3. Narysuj wykres napięcia w funkcji czasu.

4. Oznacz:

   * punkt początkowy,
   * punkt końcowy,
   * moment osiągnięcia 4 V.

5. Dodaj:

   * siatkę,
   * legendę,
   * opisy osi.

---

## Zadanie 3 — SciPy i analiza danych (15 pkt)

Podczas eksperymentu wykonano rzeczywiste pomiary:

| Czas [h] | Napięcie [V] |
| -------- | ------------ |
| 0        | 5.0          |
| 4        | 4.42         |
| 8        | 3.85         |
| 12       | 3.21         |
| 16       | 2.68         |
| 20       | 2.02         |

1. Wczytaj dane do tablic NumPy.
2. Użyj funkcji interpolacji z SciPy, aby utworzyć ciągły model danych.
3. Narysuj:

   * punkty pomiarowe,
   * krzywą interpolacji.
4. Porównaj model teoretyczny z pomiarami.
5. Oblicz największą różnicę między modelem a danymi pomiarowymi.

---

## Zadanie 4 — Manim Community Edition (opcjonalne) (5 pkt bonusowych)

Stwórz animację przedstawiającą rozładowywanie akumulatora.

### Animacja powinna zawierać:

1. Ikonę baterii.
2. Dynamicznie zmniejszający się poziom naładowania.
3. Wykres napięcia rysowany w czasie.
4. Aktualnie wyświetlane:

   * napięcie,
   * czas pracy.

### Dodatkowo

* Zaznacz moment osiągnięcia 4 V.
* Wyświetl końcowe podsumowanie:

  * napięcie początkowe,
  * napięcie końcowe,
  * całkowity spadek napięcia.

---

# Umiejętności sprawdzane

* Podstawowe przekształcanie wzorów
* Rozwiązywanie prostych równań liniowych
* Interpretacja wykresów
* NumPy (tablice i operacje na danych)
* Matplotlib (podstawowe wykresy)
* SciPy (interpolacja danych)
* Analiza danych pomiarowych
* Tworzenie prostych animacji naukowych w Manim Community Edition
* Łączenie matematyki, fizyki i programowania naukowego w praktycznym problemie inżynierskim

Generated task with ChatGPT based on the provided task scheme.