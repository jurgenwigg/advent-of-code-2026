from itertools import product
from pathlib import Path


def _get_result(instructions):
    result = '0'
    check = ('i',)
    if instructions == check:
        breakpoint()
    for instr in instructions:
        if instr.isdigit():
            if result == '0':
                result = instr
            else:
                if len(result) == 4:
                    continue
                result += instr
        if instr == 'bksp':
            result = ''.join(result[:-1])
            if result == '':
                result = '0'
        if '->' in instr:
            src, dest = instr.split('->')
            result = result.replace(src,dest)
            if instructions == check:
                breakpoint()
        if '*' in instr:
            temp_res = str(int(result)*int(instr[1]))
            if len(temp_res) > 4:
                continue
            result = temp_res
        if '/' in instr:
            result = str(int(result)//int(instr[1]))
        if instr == 'oct':
            temp_result = ''.join(str(oct(int(result)))[2:])
            if len(temp_result) > 4:
                continue
            result = temp_result
    if instructions == check:
        breakpoint()
    return int(result)

def solve_first_part(task_input, max_instr_len=3):
    numbers = []
    instruction_set = [val.strip("[]") for val in task_input.split()]
    for i in range(1,max_instr_len+1):
         for comb in product(instruction_set, repeat=i):
            result = _get_result(comb)
            if result not in numbers:
                numbers.append(result)
    numbers = sorted(list(set(numbers)))
    return sum(numbers)


def solve_second_part(task_input):
    instruction_set = [val.strip('[]') for val in task_input.split()]
    reached = {0: ()}      # wartość -> przykładowa sekwencja, która do niej prowadzi
    frontier = {0: ()}
    while frontier:
        next_frontier = {}
        for value, seq in frontier.items():
            for btn in instruction_set:
                candidate = _get_result(seq + (btn,))
                if candidate not in reached and candidate not in next_frontier:
                    next_frontier[candidate] = seq + (btn,)
        reached.update(next_frontier)
        frontier = next_frontier
    return sum(reached)


if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()[0]
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
