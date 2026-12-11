import sys
from itertools import combinations
from pathlib import Path

from pysat.solvers import Glucose4

DEBUG = True  # ustaw False, żeby wyłączyć komunikaty diagnostyczne


def dbg(*args):
    if DEBUG:
        print("[debug]", *args, file=sys.stderr)


DIRS = {'N': (-1, 0), 'S': (1, 0), 'E': (0, 1), 'W': (0, -1)}
OPPOSITE = {'N': 'S', 'S': 'N', 'E': 'W', 'W': 'E'}
PIPES = {'|': {'N', 'S'}, '-': {'E', 'W'}, 'F': {'S', 'E'},
         '7': {'S', 'W'}, 'L': {'N', 'E'}, 'J': {'N', 'W'}}
COST = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
SHAPES = list(PIPES)


def solve_first_part(lines):
    cands = {}
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch != '#':
                cands[(r, c)] = set(SHAPES) if ch == '.' else {ch}

    def ok(shape, pos, d):
        nxt = (pos[0] + DIRS[d][0], pos[1] + DIRS[d][1])
        connects = d in PIPES[shape]
        if nxt not in cands:
            return not connects
        return any(connects == (OPPOSITE[d] in PIPES[o]) for o in cands[nxt])

    changed = True
    while changed:
        changed = False
        for pos, opts in cands.items():
            allowed = {s for s in opts if all(ok(s, pos, d) for d in DIRS)}
            if allowed != opts:
                cands[pos] = allowed
                changed = True
    return sum(COST[next(iter(o))] * (1 + p[0] + 1000 * p[1])
               for p, o in cands.items() if len(o) == 1)


def solve_second_part(lines):
    cells = {}
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch != '#':
                cells[(r, c)] = ch
    cell_set = set(cells)

    # Zmienna var[p, s] = "w komórce p jest kształt s"
    var = {}
    for p in cells:
        for s in SHAPES:
            var[p, s] = len(var) + 1
    clauses = []

    for p, ch in cells.items():
        # Dokładnie jeden kształt w każdej komórce
        clauses.append([var[p, s] for s in SHAPES])
        for a, b in combinations(SHAPES, 2):
            clauses.append([-var[p, a], -var[p, b]])
        # Ustalone elementy (nie-uszkodzone) muszą mieć dany kształt
        if ch != '.':
            clauses.append([var[p, ch]])

    # Zgodność sąsiadów
    for p in cells:
        for d, (dr, dc) in DIRS.items():
            q = (p[0] + dr, p[1] + dc)
            for s in SHAPES:
                if q not in cell_set:
                    # przeszkoda albo krawędź: nie wolno łączyć się w tę stronę
                    if d in PIPES[s]:
                        clauses.append([-var[p, s]])
                    continue
                for t in SHAPES:
                    if (d in PIPES[s]) != (OPPOSITE[d] in PIPES[t]):
                        clauses.append([-var[p, s], -var[q, t]])

    dbg("plansza:", len(lines), "wierszy,", len(cells), "ścieżek,", len(clauses), "klauzul")
    solver = Glucose4(bootstrap_with=clauses)

    iterations = 0
    while True:
        iterations += 1
        if not solver.solve():
            dbg("brak rozwiązania")
            return None
        model = set(l for l in solver.get_model() if l > 0)
        shape = {p: next(s for s in SHAPES if var[p, s] in model) for p in cells}

        # Znajdź składowe grafu połączeń (każda składowa to pętla)
        unseen = set(cells)
        cycles = []
        while unseen:
            start = unseen.pop()
            comp, stack = {start}, [start]
            while stack:
                pos = stack.pop()
                for d in PIPES[shape[pos]]:
                    nb = (pos[0] + DIRS[d][0], pos[1] + DIRS[d][1])
                    if nb not in comp:
                        comp.add(nb)
                        stack.append(nb)
            unseen -= comp
            cycles.append(comp)

        if len(cycles) == 1:
            dbg(f"znaleziono jedną pętlę po {iterations} iteracjach SAT")
            return sum(COST[s] * (1 + p[0] + 1000 * p[1]) for p, s in shape.items())

        # Zabroń każdej podpętli w dokładnie tej postaci i szukaj dalej
        for comp in cycles:
            solver.add_clause([-var[p, shape[p]] for p in comp])
        if iterations % 50 == 0:
            dbg(f"iteracja={iterations} podpętli w ostatnim rozwiązaniu={len(cycles)}")


if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
