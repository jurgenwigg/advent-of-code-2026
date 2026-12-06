import math
from pathlib import Path

"""
Oto algorytm w kolejnych krokach:

1. Ustaw sumę na 0.
2. Dla każdej linii wejścia, pomijając puste linie, wykonaj kroki 3–5.
3. Zapisz długość kodu jako `n`.
4. Dla `p = 1, 2, …, n` sprawdź po kolei:
   a. Utwórz `p` grup, po jednej dla każdej reszty z dzielenia przez `p` (od `0` do `p-1`).
   b. Przejdź po wszystkich pozycjach `i` od `0` do `n-1`. Jeśli kolor na pozycji `i` nie jest `?`, dodaj go do grupy o numerze `i mod p`.
   c. Sprawdź każdą grupę. Grupa jest w porządku, jeśli zebrane w niej kolory są wszystkie takie same albo jej nie ma (same `?`). Grupa z dwoma różnymi kolorami powoduje odrzucenie tego `p`.
   d. Jeśli wszystkie grupy są w porządku, zapamiętaj `p` jako wynik dla tej linii i przerwij pętlę.
5. Dodaj wynik dla tej linii do sumy.
6. Gdy przetworzysz wszystkie linie, sumą jest odpowiedź.

Krok 4 zawsze się kończy, bo dla `p = n` każda grupa ma co najwyżej jedną pozycję, więc nie może zawierać dwóch różnych kolorów.
"""
def solve_first_part(task_input):
    total = 0
    for line in task_input:
        if len(set(line)) == 1:
            total += 1
            continue
        if len(set(line)) == 2 and "?" in line:
            total += 1
            continue
        n = len(line)
        for p in range(2,n+1):
            groups = {}
            ok = True
            for i, value in enumerate(line):
                if value == '?':
                    continue
                check = i%p
                if check in groups and groups[check] != value:
                    ok = False
                    break
                if groups.get(i % p, value) != value:
                    break
                groups[check] = value
            if ok:
                total += p
                break
    return total




def solve_second_part(task_input):
    corrected_task_input = [''.join(task_input)]
    return solve_first_part(corrected_task_input)

if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
