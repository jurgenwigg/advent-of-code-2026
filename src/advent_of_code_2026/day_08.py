import math
from pathlib import Path


def solve_first_part(seed, start_pos, pass_len):
    pass_string = seed
    curr_pos = 0
    elems = 1
    while len(pass_string)<(start_pos+pass_len+1):
        pass_string += ''.join(list(reversed(pass_string[curr_pos:(2*curr_pos)+1])))
        curr_pos+=1
        elems+=1
    return pass_string[start_pos-1:(start_pos-1)+pass_len]

def step_of_letter(added_number: int) -> int:
    """Return the extension step that appended the added_number-th added letter (1-based).

    Step N appends exactly N letters, so after step N the string gained
    N*(N+1)/2 letters in total — here we just invert that triangular number.
    math.isqrt is used instead of round(sqrt()) to stay exact for huge inputs.
    """
    step = (math.isqrt(8 * added_number - 7) - 1) // 2
    while step * (step + 1) // 2 < added_number:  # fix rounding, at most one pass
        step += 1
    return step


def solve_password(seed: str, start_pos: int, pass_len: int) -> str:
    """Read the password from the extended seed without building the whole long string.

    start_pos is 1-based, exactly as in the task description.

    Two facts make this fast for huge start positions:
    1. Letters are only ever appended, so the front of the string is finished
       early and never changes again.
    2. Every appended letter is copied (reversed) from near the front, so we
       only need the first ~2*last_step letters — about sqrt(2 * start_pos).
    """
    seed_len = len(seed)
    last_pos = start_pos - 1 + pass_len      # last 1-based position we need
    last_added = last_pos - seed_len         # how many letters get appended in total

    # Step N copies from positions N .. 2N-1 (1-based), so the deepest source
    # we will ever read is letter 2*last_step - 1. Grow the seed only that far.
    last_step = step_of_letter(last_added)
    front_needed = max(seed_len, 2 * last_step - 1)

    front = bytearray(seed, "ascii")         # bytearray: cheap, in-place appends
    step = 1
    while len(front) < front_needed:
        copied = front[step - 1 : 2 * step - 1]  # letters this step copies...
        front.extend(copied[::-1])               # ...reversed, onto the end
        step += 1

    # Pick the password letter by letter. Each letter either already sits in
    # the seed, or was appended by some step, copied reversed from the front.
    password = []
    for pos in range(start_pos - 1, last_pos):   # 0-based positions
        if pos < seed_len:
            password.append(seed[pos])
            continue
        added_number = pos - seed_len + 1                    # which added letter?
        step = step_of_letter(added_number)
        offset_in_chunk = pos - (seed_len + step * (step - 1) // 2)
        source_index = 2 * step - 2 - offset_in_chunk        # reversed => mirror it
        password.append(chr(front[source_index]))

    return "".join(password)

if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()
    seed, start_pos, pass_len = [e.split()[-1] for e in PUZZLE_INPUT]
    print(solve_first_part(seed, int(start_pos), int(pass_len)))
    print(solve_password(seed, 100000000000000+int(start_pos), int(pass_len)))
