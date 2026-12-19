"""Exact integer certificate for grade five in the n = 9 planar lift.

Run with CPython 3.10 or newer. No solver or third-party module is needed.
The two masks g,b mark absent ticks and normalized ones on present ticks.
See ../notes/PLANAR17.md for the mathematical assumptions and proof.
"""
from itertools import combinations
from operator import mul
from triples17 import possible
from pathlib import Path

P = 17
FULL = (1 << P) - 1


def forward(value):
    return ((value << 1) & FULL) | (value >> (P - 1))


def backward(value):
    return (value >> 1) | ((value & 1) << (P - 1))


def candidates(grade=5):
    for g in range(1 << P):
        if g & forward(g):
            continue
        # Every adjacent pair of present bits reads 10.
        ones = ~(g | backward(g)) & FULL
        zeros = ~(g | forward(g)) & FULL
        if ones & zeros:
            continue
        free = FULL ^ (ones | zeros | g)
        sub = free
        while True:
            b = ones | sub
            # Fill an absent tick with its successor's ordinary role.
            # Here FULL // 3 has ones on the odd ticks.
            x = (b | (g & ~backward(b))) ^ (FULL // 3)
            h = x ^ forward(x) ^ 1  # complement on wrapping
            if h.bit_count() == grade:
                yield x, h, g, b
            if sub == 0:
                break
            sub = (sub - 1) & free


def compatible(u, v):
    g, b = u
    f, a = v
    possible = (b ^ a) & ~(g | f)
    # A crossing at d must agree with the order just after each tick t
    # at which exactly one member is absent.
    for d in range(P):
        if (possible >> d) & 1:
            if all(((b >> d) & 1) == (((g >> t) & 1) ^ (((t-d) % P) % 2))
                   for t in range(P) if ((g ^ f) >> t) & 1):
                return True
    return False


def orbits():
    words = sorted(candidates())
    remaining = {(g, b) for _, _, g, b in words}
    if len(remaining) != len(words):
        raise ValueError("duplicate masks")
    result = []
    for _, _, g, b in words:
        if (g, b) in remaining:
            orbit = []
            for _ in range(P):
                remaining.remove((g, b))
                orbit.append((g, b))
                g, b = forward(g), forward(b)
            result.append(orbit)
    if remaining or len(result) != 94:
        raise ValueError("invalid orbit count")
    return result


TARGET = 149


def slack_adjustments(words, n):
    """Read unconditioned groups and a nonnegative symmetric multiplier matrix."""
    data = Path(__file__).with_name("products17.txt")
    rows = [list(map(int, line.split())) for line in data.read_text().splitlines()]
    shifts = rows[0]
    if len(shifts) != n:
        raise ValueError("wrong number of row corrections")
    base = rows[1:61]
    m = len(base)
    if m != 60:
        raise ValueError("wrong number of base groups")
    members = [[] for _ in words]
    for i, group in enumerate(base):
        if len(set(group)) != len(group) or not all(0 <= a < len(words) for a in group):
            raise ValueError("invalid group indices")
        if any(compatible(words[a], words[b]) for a, b in combinations(group, 2)):
            raise ValueError("group includes a compatible pair")
        for t in range(P):
            for a in group:
                members[(a + t*n) % len(words)].append(t*m+i)
    matrix = [[0] * (m*P) for _ in range(m*P)]
    for i, j, s, weight in rows[61:]:
        if not (0 <= i < m and 0 <= j < m and 0 <= s < P and weight >= 0):
            raise ValueError("invalid slack-pair multiplier")
        for t in range(P):
            matrix[t*m+i][((t+s) % P)*m+j] += weight
    if any(row != list(col) for row, col in zip(matrix, zip(*matrix))):
        raise ValueError("asymmetric slack-pair matrix")
    sums = list(map(sum, matrix))
    total = sum(sums)
    mass = [sum(sums[c] for c in group) for group in members]

    def adjustment(i, j):
        # Expand the products (r * 1[i in C] - 1)(r * 1[j in D] - 1).
        pair = sum(matrix[c][d] for c in members[i] for d in members[j])
        affine = 2 * TARGET * shifts[i] if i == j else 0
        affine -= shifts[i % n] + shifts[j % n]
        return ((pair + affine)*TARGET**2 - TARGET*(mass[i] + mass[j]) + total)

    return adjustment


def main():
    families = orbits()
    n = len(families)
    words = [families[j][s] for s in range(P) for j in range(n)]
    data = Path(__file__).with_name("vectors17.txt")
    vectors = [list(map(int, line.split())) for line in data.read_text().splitlines()]
    if len(vectors) != n or any(len(v) != n * P for v in vectors):
        raise ValueError("wrong dimensions")

    penalties = [[0] * (n * P) for _ in families]
    data = Path(__file__).with_name("groups17.txt")
    groups = data.read_text().splitlines()
    for line in groups:
        i, weight, *group = map(int, line.split())
        if not 0 <= i < n or weight < 0 or len(set(group)) != len(group):
            raise ValueError("invalid group")
        if not all(0 <= j < len(words) for j in group):
            raise ValueError("invalid word")
        for a, b in combinations(group, 2):
            if i in (a, b):
                conflict = not compatible(words[a], words[b])
            else:
                conflict = not possible(words[i], words[a], words[b])
            if not conflict:
                raise ValueError(f"group fails at {i}, {a}, {b}")
        for j in group:
            penalties[i][j] += weight
        penalties[i][i] -= weight
    print(f"{len(groups)} conditional inequalities checked")
    # Ring rotation moves the vector left by n entries. A simultaneous
    # rotation preserves the constraints and the adjusted inner products.
    adjust = slack_adjustments(words, n)
    L = max((sum(a*a for a in v) - 2 * penalties[i][i])*TARGET**2 + adjust(i, i)
            for i, v in enumerate(vectors))
    D = None
    count = 0
    for j, orbit in enumerate(families):
        v = vectors[j]
        for s, word in enumerate(orbit):
            shifted = v[s*n:] + v[:s*n]
            for i, other in enumerate(families):
                if compatible(other[0], word):
                    adjustment = penalties[i][s*n+j] + penalties[j][(-s % P)*n+i]
                    value = ((adjustment - sum(map(mul, vectors[i], shifted)))*TARGET**2
                             - adjust(i, s*n+j))
                    D = value if D is None else min(D, value)
                    count += 1
    print(f"{n} orbits, {n*P} masks, {count} ordered comparisons up to rotation")
    if count != 120528 or D is None or D <= 0:
        raise ValueError("unexpected graph or insufficient certificate")
    print(f"Adjusted diagonal at most {L}, compatible entries at most {-D}")
    if L >= (TARGET-1)*D:
        raise ValueError("insufficient margin")
    print(f"{TARGET-1} D - L = {(TARGET-1)*D-L}. "
          f"Grade five has at most {TARGET-1} copies.")


if __name__ == "__main__":
    main()
