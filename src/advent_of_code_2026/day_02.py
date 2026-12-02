from pathlib import Path

PATTERN:str = "roygbvroygbv"

def solve_first_part(program):
    curr_pos = 0
    distance = 0

    # Starting pattern is `roygbvr` for vases when first program character is `r`
    waypoints = 2*PATTERN

    for point in program:
        # if point is the same as the first character, look for next appearance
        if waypoints.find(point) == 0:
            curr_pos = waypoints.find(point,1)
        else:
            curr_pos = waypoints.find(point)
        distance += curr_pos
        waypoints = ''.join([*waypoints[curr_pos:],*PATTERN])
        print(f"{distance=}")
        print(f"{waypoints}")
    result = distance
    return result

def solve_second_part(task_input):
    distance = 0
    program = {point: task_input.count(point) for point in PATTERN}
    points = [point for point, count in program.items() if count != 0]
    counts = [program[point] for point in points]

    # powtórki wewnątrz bloków
    for count in counts:
        distance += (count - 1) * 6

    # przejścia między blokami, kolory jako indeksy 0-5
    remaining = {PATTERN.index(point) for point in points}
    position = 0
    while remaining:
        nxt = max(remaining, key=lambda t: (t - position) % 6 or 6)
        distance += (nxt - position) % 6 or 6
        remaining.remove(nxt)
        position = nxt

    return distance

if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().strip()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
