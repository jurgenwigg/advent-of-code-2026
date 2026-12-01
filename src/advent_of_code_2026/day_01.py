from pathlib import Path

DAY = Path(__file__).stem

PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()

def solve_first_part(task_input):
    keys = set(task_input)
    result = {}
    for key in keys:
        result[key] = task_input.count(key)
    result = sorted(result.items(), key=lambda x: x[1])
    result = [int(v[0]) for v in result[-3:]]
    a,b,c = result
    result = a*b*c
    return result


def solve_second_part(task_input):
    keys = set(task_input)
    result = {}
    for key in keys:
        result[key] = task_input.count(key)
    result = sorted(result.items(), key=lambda x: x[1])
    result = [int(v[0]) for v in result[:3]]
    a,b,c = result
    result = a*b*c
    return result

if __name__ == "__main__":
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
