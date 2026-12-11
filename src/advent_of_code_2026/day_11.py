import operator
import os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

OPS = {
    '+': operator.add,
    '-': operator.sub,
    '<': operator.lt,
    '>': operator.gt,
}

LOW, HIGH = -6239292, 6239292


def parse_expr(text):
    """Parse 'x op y' once. Each side is either 'acc' or an int."""
    x, op, y = text.split()
    return (
        x == 'acc', None if x == 'acc' else int(x),
        OPS[op],
        y == 'acc', None if y == 'acc' else int(y),
    )


def evaluate(acc, expr):
    x_is_acc, x, op, y_is_acc, y = expr
    return op(acc if x_is_acc else x, acc if y_is_acc else y)


def parse_program(lines):
    program = []
    for line in lines:
        parts = line.split(' = ')[-1].split(' if ')
        if len(parts) == 2:
            program.append((parse_expr(parts[0]), parse_expr(parts[1])))
        else:
            program.append((parse_expr(parts[0]), None))
    return program


def run(program, acc):
    for instr, cond in program:
        if cond is None or evaluate(acc, cond):
            acc = evaluate(acc, instr)
    return acc


def solve_first_part(task_input, acc=2026):
    return run(parse_program(task_input), acc)


# --- Part 2, parallel ---

_PROGRAM = None  # set once per worker process


def _init_worker(lines):
    global _PROGRAM
    _PROGRAM = parse_program(lines)


def _count_chunk(bounds):
    lo, hi = bounds
    program = _PROGRAM
    return sum(1 for n in range(lo, hi) if run(program, n) == 2026)


def solve_second_part(task_input, workers=None):
    workers = workers or os.cpu_count() or 12
    # More chunks than workers keeps the cores busy if some chunks finish early.
    n_chunks = workers * 8
    total = HIGH - LOW
    step = -(-total // n_chunks)  # ceiling division
    bounds = [(lo, min(lo + step, HIGH)) for lo in range(LOW, HIGH, step)]

    with ProcessPoolExecutor(
        max_workers=workers,
        initializer=_init_worker,
        initargs=(task_input,),
    ) as ex:
        return sum(ex.map(_count_chunk, bounds))


if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
