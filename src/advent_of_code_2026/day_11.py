from pathlib import Path

def if_exec(acc, cond):
    x, instr, y = cond.split()
    if x == 'acc':
        x = acc
        y = int(y)
    if y == 'acc':
        y = acc
        x = int(x)
    if instr == "<":
        return bool(x < y)
    if instr == ">":
        return bool(x > y)

def get_acc(acc, instr):
    x, instr, y = instr.split()
    if x == 'acc':
        x = acc
        y = int(y)
    if y == 'acc':
        y = acc
        x = int(x)
    if instr == "+":
        return x + y
    if instr == "-":
        return x - y

def solve_first_part(task_input, acc=2026):
    for line in task_input:
        if len(elems:=line.split(' = ')[-1].split(' if ')) == 2:
            instr, cond = elems
            if if_exec(acc, cond):
                acc = get_acc(acc, instr)
        else:
            instr = line.split(' = ')[-1]
            acc = get_acc(acc, instr)
        if acc == 2026:
            print(f"ping")
    return acc

def solve_second_part(task_input):
    ids = 0
    for n in range(-6239292,6239292):
        if solve_first_part(task_input, acc=n) == 2026:
            ids += 1
            print(f"{n=}")
    return ids

if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
