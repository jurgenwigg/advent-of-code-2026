import re
from pathlib import Path

import numpy as np

AT_RE      = re.compile(r"(\w+) is at (-?\d+),(-?\d+)$")
OFFSET_RE  = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$")
BETWEEN_RE = re.compile(r"(\w+) is between (\w+) and (\w+)$")

EXAMPLE = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


def parse_rules(lines: list[str]) -> list[tuple]:
    """Zamienia linie na reguły. Linie nieistotne są pomijane."""
    rules = []
    for line in lines:
        line = line.strip()
        if m := AT_RE.match(line):
            name, x, y = m.groups()
            rules.append(("at", name, (int(x), int(y))))
        elif m := OFFSET_RE.match(line):
            name, dx, dy, ref = m.groups()
            rules.append(("offset", name, ref, (int(dx), int(dy))))
        elif m := BETWEEN_RE.match(line):
            rules.append(("between", *m.groups()))
    return rules


def rule_names(rule: tuple) -> list[str]:
    kind = rule[0]
    if kind == "at":
        return [rule[1]]
    if kind == "offset":
        return [rule[1], rule[2]]
    return [rule[1], rule[2], rule[3]]


def build_system(rules: list[tuple]):
    """
    Buduje układ A·p = b dla każdej współrzędnej osobno.
    Każda reguła to jedno równanie liniowe:
      at:      Z = (x, y)
      offset:  Y - X = (dx, dy)
      between: 2·Z - A - B = 0
    """
    names = sorted({n for r in rules for n in rule_names(r)})
    idx = {n: i for i, n in enumerate(names)}

    A = np.zeros((len(rules), len(names)))
    bx = np.zeros(len(rules))
    by = np.zeros(len(rules))

    for row, rule in enumerate(rules):
        kind = rule[0]
        if kind == "at":
            _, n, (x, y) = rule
            A[row, idx[n]] = 1
            bx[row], by[row] = x, y
        elif kind == "offset":
            _, n, ref, (dx, dy) = rule
            A[row, idx[n]] += 1
            A[row, idx[ref]] -= 1
            bx[row], by[row] = dx, dy
        else:  # between
            _, z, a, b = rule
            A[row, idx[z]] += 2
            A[row, idx[a]] -= 1
            A[row, idx[b]] -= 1

    return idx, A, bx, by


def find_location(lines: list[str], target: str) -> tuple[int, int]:
    rules = parse_rules(lines)
    idx, A, bx, by = build_system(rules)

    if target not in idx:
        raise ValueError(f"{target} nie występuje w danych.")

    # 1. Czy target jest jednoznacznie wyznaczony?
    # Przestrzeń zerowa A zawiera wektory, które można dodać do rozwiązania
    # bez zmiany żadnego równania. Jeśli którykolwiek ma niezerową
    # składową na pozycji targetu, target nie jest wyznaczony.
    _, s, vt = np.linalg.svd(A, full_matrices=True)
    rank = int(np.sum(s > 1e-9))
    null_space = vt[rank:]
    t = idx[target]
    if null_space.size and np.max(np.abs(null_space[:, t])) > 1e-9:
        raise ValueError(f"{target} nie jest jednoznacznie wyznaczony przez dane.")

    # 2. Rozwiązanie najmniejszą normą (dla wyznaczonego targetu to wartość jednoznaczna)
    sol_x, *_ = np.linalg.lstsq(A, bx, rcond=None)
    sol_y, *_ = np.linalg.lstsq(A, by, rcond=None)

    # 3. Czy układ jest sprzeczny?
    if np.linalg.norm(A @ sol_x - bx) > 1e-6 or np.linalg.norm(A @ sol_y - by) > 1e-6:
        raise ValueError("Reguły są sprzeczne. Sprawdź dane wejściowe.")

    # 4. Współrzędne mają być całkowite; odchylenie oznacza błąd numeryczny lub błąd danych
    x, y = sol_x[t], sol_y[t]
    rx, ry = round(x), round(y)
    if abs(x - rx) > 1e-6 or abs(y - ry) > 1e-6:
        raise ValueError(f"Wynik nie jest całkowity: ({x}, {y}).")

    return rx, ry


def solve_first_part(lines: list[str]) -> tuple[int, int]:
    return find_location(lines, "SHOVEL")


def solve_second_part(lines: list[str]) -> tuple[int, int]:
    return find_location(lines, "X")


def test_example() -> None:
    assert find_location(EXAMPLE.strip().splitlines(), "SHOVEL") == (10185, 13797)


if __name__ == "__main__":
    test_example()

    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f"./puzzles/{DAY}.txt").read_text().splitlines()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
