"""Exact integer certificate for grade five in the n = 9 planar lift.

Run with CPython 3.10 or newer. No solver or third-party module is needed.
The two masks g,b mark absent ticks and normalized ones on present ticks.
See notes/PLANAR17.md for the mathematical assumptions and proof.
"""
from operator import mul
from pathlib import Path

P = 17
FULL = (1 << P) - 1


def forward(value):
    return ((value << 1) & FULL) | (value >> (P - 1))


def backward(value):
    return (value >> 1) | ((value & 1) << (P - 1))


def candidates():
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
            if h.bit_count() == 5:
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


def main():
    families = orbits()
    n = len(families)
    data = Path(__file__).with_name("gram17.txt")
    vectors = [list(map(int, line.split())) for line in data.read_text().splitlines()]
    if len(vectors) != n or any(len(v) != n * P for v in vectors):
        raise ValueError("wrong dimensions")

    # Rotation of a mask advances its vector by a left shift of n entries.
    # Simultaneous rotations preserve compatibility and dot products.
    L = max(sum(a*a for a in v) for v in vectors)
    D = None
    count = 0
    for j, orbit in enumerate(families):
        v = vectors[j]
        for s, word in enumerate(orbit):
            shifted = v[s*n:] + v[:s*n]
            for i, other in enumerate(families):
                if compatible(other[0], word):
                    value = -sum(map(mul, vectors[i], shifted))
                    D = value if D is None else min(D, value)
                    count += 1
    print(f"{n} orbits, {n*P} masks, {count} ordered comparisons up to rotation")
    if count != 120528 or D is None or D <= 0:
        raise ValueError("unexpected graph or nonnegative inner product")
    print(f"Squared norms at most {L}, compatible inner products at most {-D}")
    if L >= 156 * D:
        raise ValueError("insufficient margin")
    print(f"156 D - L = {156*D-L}. Grade five has at most {1 + L//D} copies.")


if __name__ == "__main__":
    main()
