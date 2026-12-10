from collections import deque
from math import isqrt
from pathlib import Path


def parse(lines: list[str]) -> dict[int, set[int]]:
    """Zamienia linie instrukcji na graf nieskierowany (ID -> zbiór sąsiadów)."""
    graph: dict[int, set[int]] = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        left, right = line.split("-")
        a = int(left)
        graph.setdefault(a, set())
        for b_str in right.split(","):
            b = int(b_str)
            graph[a].add(b)
            graph.setdefault(b, set()).add(a)  # połączenia są dwukierunkowe
    return graph


def bfs_distances(graph: dict[int, set[int]], start: int) -> dict[int, int]:
    """Liczba przewodów od `start` do każdej lampy."""
    dist = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def grid_coordinates(graph: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    """Przypisuje każdej lampie współrzędne (wiersz, kolumna) w siatce.

    Wynik jest poprawny z dokładnością do obrotu i odbicia siatki.
    """
    total = len(graph)
    n = isqrt(total)
    if n * n != total or n % 2 == 0:
        raise ValueError("Oczekiwano kwadratowej siatki o nieparzystym boku")

    corners = [v for v, nbrs in graph.items() if len(nbrs) == 2]
    a = corners[0]
    dist_a = bfs_distances(graph, a)
    b = next(c for c in corners if c != a and dist_a[c] == n - 1)
    dist_b = bfs_distances(graph, b)

    # Przyjmujemy a = (0, 0) i b = (0, n-1), więc:
    # dist_a = r + c oraz dist_b = r + (n-1-c)
    coords = {}
    for v in graph:
        r = (dist_a[v] + dist_b[v] - (n - 1)) // 2
        c = dist_a[v] - r
        coords[v] = (r, c)
    return coords


def solve_first_part(lines: list[str]) -> int:
    """Zwraca ID lampy dokładnie w środku kwadratowej siatki."""
    graph = parse(lines)
    coords = grid_coordinates(graph)
    n = isqrt(len(graph))
    middle = (n - 1) // 2
    for v, pos in coords.items():
        if pos == (middle, middle):
            return v
    raise ValueError("Nie znaleziono środka siatki")


def place(coords: dict[int, tuple[int, int]], light: int,
          swap: bool, sign_r: int, sign_c: int) -> tuple[int, int]:
    """Przekształca współrzędne lampy jednym z 8 ustawień siatki (bez przesunięcia)."""
    r, c = coords[light]
    if swap:
        r, c = c, r
    return sign_r * r, sign_c * c


def solve_second_part(lines: list[str],
                      targets: dict[int, tuple[int, int]] | None = None) -> tuple[int, int]:
    """Zwraca współrzędne lampy 2026 po ustawieniu siatki zgodnie z `targets`."""
    if targets is None:
        targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    graph = parse(lines)
    coords = grid_coordinates(graph)

    for swap in (False, True):
        for sign_r in (1, -1):
            for sign_c in (1, -1):
                # Przesunięcie wyznaczamy z lampy 1
                x1, y1 = place(coords, 1, swap, sign_r, sign_c)
                tx = targets[1][0] - x1
                ty = targets[1][1] - y1

                def fits(light: int) -> bool:
                    x, y = place(coords, light, swap, sign_r, sign_c)
                    return (x + tx, y + ty) == targets[light]

                if all(fits(light) for light in targets):
                    x, y = place(coords, 2026, swap, sign_r, sign_c)
                    return x + tx, y + ty

    raise ValueError("Nie znaleziono orientacji pasującej do podanych współrzędnych")


if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
