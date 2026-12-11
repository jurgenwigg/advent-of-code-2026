from pathlib import Path

TARGET = 2026
LOW, HIGH = -565602249366400000, 565602249366400000
BIG = 10**40  # stands in for "unbounded"


def parse(line):
    parts = line.split(' = ')[-1].split(' if ')
    instr = tuple(parts[0].split())                    # (x, op, y)
    cond = tuple(parts[1].split()) if len(parts) == 2 else None
    return instr, cond


def affine(tok):
    """Represent an operand as (p, q) meaning p*acc + q."""
    return (1, 0) if tok == 'acc' else (0, int(tok))


def normalize(intervals):
    """Sort and merge overlapping or adjacent integer intervals."""
    intervals = sorted((l, h) for l, h in intervals if l <= h)
    out = []
    for l, h in intervals:
        if out and l <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], h))
        else:
            out.append((l, h))
    return out


def cond_interval(cond):
    """Integers acc for which the condition holds, as one interval (lo, hi)."""
    x, op, y = cond
    X, Y = affine(x), affine(y)
    if op == '>':
        X, Y = Y, X                      # x > y  <=>  y < x
    p, q = X[0] - Y[0], X[1] - Y[1]      # holds when p*acc + q < 0
    if p == 0:
        return (-BIG, BIG) if q < 0 else (1, 0)   # (1, 0) = empty
    if p > 0:
        return (-BIG, (-q - 1) // p)
    return (q // (-p) + 1, BIG)


def preimage(S, p, q):
    """All acc with p*acc + q inside some interval of S."""
    out = []
    for l, h in S:
        if p == 0:
            if l <= q <= h:
                out.append((-BIG, BIG))
            continue
        if p > 0:
            lo_v, hi_v = l, h
        else:
            lo_v, hi_v = h, l
        # ceil((lo_v - q) / p) and floor((hi_v - q) / p), valid for either sign of p
        lo = -((-(lo_v - q)) // p)
        hi = (hi_v - q) // p
        out.append((lo, hi))
    return out


def intersect(S, lo, hi):
    out = []
    for l, h in S:
        nl, nh = max(l, lo), min(h, hi)
        if nl <= nh:
            out.append((nl, nh))
    return out


def subtract(S, lo, hi):
    """S with the interval [lo, hi] removed."""
    out = []
    for l, h in S:
        if l <= min(h, lo - 1):
            out.append((l, min(h, lo - 1)))
        if max(l, hi + 1) <= h:
            out.append((max(l, hi + 1), h))
    return out


def back(S, instr, cond):
    """Turn 'acc values after this line' into 'acc values before this line'."""
    x, op, y = instr
    X, Y = affine(x), affine(y)
    s = 1 if op == '+' else -1
    p, q = X[0] + s * Y[0], X[1] + s * Y[1]   # the instruction is acc -> p*acc + q
    pre = preimage(S, p, q)                   # acc values whose instruction result lies in S
    if cond is None:
        return normalize(pre)
    lo, hi = cond_interval(cond)
    taken = intersect(pre, lo, hi)            # condition true: instruction ran
    not_taken = subtract(S, lo, hi)           # condition false: acc unchanged, must already be in S
    return normalize(taken + not_taken)


def solve_second_part(lines, lo=LOW, hi=HIGH):
    S = [(TARGET, TARGET)]
    for line in reversed(lines):
        S = back(S, *parse(line))
    return sum(max(0, min(h, hi) - max(l, lo) + 1) for l, h in S)


def val(tok, acc):
    return acc if tok == 'acc' else int(tok)


def solve_first_part(lines, acc=2026):
    for line in lines:
        (x, op, y), cond = parse(line)
        if cond is not None:
            cl, co, cr = cond
            a, b = val(cl, acc), val(cr, acc)
            if not (a < b if co == '<' else a > b):
                continue
        a, b = val(x, acc), val(y, acc)
        acc = a + b if op == '+' else a - b
    return acc


if __name__ == "__main__":
    DAY = Path(__file__).stem
    PUZZLE_INPUT = Path(f'./puzzles/{DAY}.txt').read_text().splitlines()
    print(solve_first_part(PUZZLE_INPUT))
    print(solve_second_part(PUZZLE_INPUT))
