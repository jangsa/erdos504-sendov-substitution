"""Bound grades one and three and exclude simultaneous equality with grade five.

Run with Python 3.10 or newer. See ../notes/ENDPOINTS17.md for the
ThirdLayer graph construction and the proof behind the enumeration.
"""
from collections import defaultdict
from functools import cache
from itertools import combinations, product

from verify_planar17 import P, candidates, compatible

SLOTS = range(P)


def rises_and_falls(h, b):
    """Tick 2s represents slot s. The inverse of 2 is 9 modulo 17."""
    up, down = [], []
    for t in SLOTS:
        if (h >> ((t-1) % P)) & 1:
            (up if (b >> t) & 1 else down).append((9*t) % P)
    return sorted(up), sorted(down)


def check_grade_one():
    groups = defaultdict(list)
    for _, h, g, b in candidates(1):
        up, down = rises_and_falls(h, b)
        if len(up) != 1 or down:
            raise ValueError("grade-one rise")
        groups[up[0]].append((g, b))
    if len(groups) != P:
        raise ValueError("grade-one classes")
    for group in groups.values():
        if any(compatible(a, b) for a, b in combinations(group, 2)):
            raise ValueError("repeated rise")
    print("Grade one has at most 17 words.")


def endpoint(h, b):
    up, down = rises_and_falls(h, b)
    if up == [0, 7] and down in ([1], [6]):
        return down[0]
    return None


def check_grade_three():
    """Verify every graph condition using the necessary pair test."""
    objects = defaultdict(list)
    at_vertex = defaultdict(list)
    left, right = {}, {}
    for _, h, g, b in candidates(3):
        up, down = rises_and_falls(h, b)
        if len(up) == 3:
            if tuple(up) not in INDEX:
                raise ValueError("rise triple outside the interior")
            key = ("vertex", INDEX[tuple(up)])
        else:
            if len(up) != 2 or len(down) != 1:
                raise ValueError("grade-three jumps")
            options = []
            for a, c in (up, up[::-1]):
                d, j = (c-a) % P, (down[0]-a) % P
                if 1 <= j < d <= 7:
                    options.append((a, d, j))
            if len(options) != 1:
                raise ValueError("edge assignment")
            key = ("edge", *options[0])
        objects[key].append((g, b))

    def exclude(x, y):
        for w in objects[x]:
            for v in objects[y]:
                if w != v and compatible(w, v):
                    raise ValueError(f"compatible representatives of {x} and {y}")

    for key in objects:
        exclude(key, key)
        if key[0] == "vertex":
            at_vertex[VERTICES[key[1]]].append(key)
        else:
            _, a, d, j = key
            for u in (j, j+1):
                v = tuple(sorted((a, (a+d) % P, (a+8+u) % P)))
                at_vertex[v].append(key)
            if j == d-1:
                left[a, d] = key
            if j == 1:
                # Invert S(c,t) = (c+t+8,9-t).
                right[(a+d) % P, 9-d] = key

    if len(objects) != 442 or len(left) != 102 or len(right) != 102:
        raise ValueError("graph dimensions")
    for keys in at_vertex.values():
        for x, y in combinations(keys, 2):
            if x[0] == "vertex" or y[0] == "vertex" or x[1:3] != y[1:3]:
                exclude(x, y)
    for i, mask in enumerate(FORBIDDEN):
        for j in range(len(VERTICES)):
            if (mask >> j) & 1:
                exclude(("vertex", i), ("vertex", j))
    for a in SLOTS:
        for t in range(2, 8):
            for u in range(2, t+1):
                exclude(left[a, t], right[a, u])
    print("Grade three maps to 85 vertices and 357 edges. All exclusions verified.")


def chart(x, h, t):
    jump = (h >> t) & 1
    u = (t+jump) % P
    pattern = tuple(j for j in range(8)
                    if (h >> ((u+2*j+1) % P) | h >> ((u+2*j+2) % P)) & 1)
    return (x >> t) & 1, jump, pattern


def check_endpoints():
    counts = []
    five = list(candidates(5))
    for _, h3, g3, b3 in candidates(3):
        j = endpoint(h3, b3)
        if j is None:
            continue
        t = {1: 15, 6: 14}[j]
        groups = defaultdict(list)
        for x, h, g, b in five:
            if compatible((g3, b3), (g, b)):
                groups[chart(x, h, t)].append((g, b))
        if len(groups) > 147:
            raise ValueError("too many classes")
        for group in groups.values():
            if any(compatible(a, b) for a, b in combinations(group, 2)):
                raise ValueError("pair not excluded")
        counts.append((j, sum(map(len, groups.values())), len(groups)))
    if sorted(counts) != [(1, 1222, 147), (6, 1222, 147)]:
        raise ValueError("unexpected endpoint candidates")
    print("Each end edge leaves 1,222 grade-five words in 147 incompatible classes.")


def interior():
    vertices = [v for v in combinations(SLOTS, 3)
                if max(v[1]-v[0], v[2]-v[1], P+v[0]-v[2]) < 8]
    if len(vertices) != 85:
        raise ValueError("interior vertex count")
    index = {v: i for i, v in enumerate(vertices)}
    lines = {}
    through = [[] for _ in vertices]
    forbidden = []
    for a in SLOTS:
        for d in range(2, 8):
            # Delete the two boundary vertices of the line.
            row = [tuple(sorted((a, (a+d) % P, (a+8+j) % P))) for j in range(2, d)]
            mask = sum(1 << index[v] for v in row)
            lines[a, d] = mask
            for v in row:
                through[index[v]].append(mask)
    for v in vertices:
        neighbors = 0
        for delta in product((8, 9), repeat=3):
            w = tuple(sorted((a+s) % P for a, s in zip(v, delta)))
            if w in index and w != v:
                neighbors |= 1 << index[w]
        forbidden.append(neighbors)
    return lines, through, forbidden, vertices, index


LINES, THROUGH, FORBIDDEN, VERTICES, INDEX = interior()
ALL = (1 << len(FORBIDDEN)) - 1


def can_cover(left, budget):
    """Remove at most 'budget' whole lines to cover all conflicting pairs."""
    scan = left
    while scan:
        bit = scan & -scan
        scan ^= bit
        i = bit.bit_length()-1
        conflict = FORBIDDEN[i] & left
        if conflict:
            j = (conflict & -conflict).bit_length()-1
            return budget > 0 and any(can_cover(left & ~line, budget-1)
                                      for line in THROUGH[i] + THROUGH[j])
    return True


@cache
def choices(t, e, fix_row):
    """Left-choice masks of columns t and 9-t, and all reachable vertices."""
    cycle = []
    a, d = 0, t
    while (a, d) not in cycle:
        cycle.append((a, d))
        a, d = (a+d+8) % P, 9-d
    if (a, d) != (0, t) or len(cycle) != 2*P:
        raise ValueError("wrong successor cycle")
    result = []
    for same in combinations(range(2*P), e):
        if fix_row and not any(cycle[j][0] == 0 for j in same):
            continue
        for start in (0, 1):
            b = start
            lower = upper = reachable = 0
            for j, (a, d) in enumerate(cycle):
                if b:
                    if d == t:
                        lower |= 1 << a
                    else:
                        upper |= 1 << a
                # The line ending here is chosen at its end if b=1,
                # or at its start if the preceding bit was zero.
                if b or (j-1) % (2*P) in same:
                    reachable |= LINES[a, d]
                if j not in same:
                    b ^= 1
            if b != start:
                raise ValueError("parity")
            if not upper & ~lower:
                result.append((lower, upper, reachable))
    return result


def check_profiles():
    total = 0
    for e in range(0, 7, 2):
        for f in range(0, 7-e, 2):
            # Alternation on columns 4 and 5 forces every threshold to 4.
            if e and not f:
                continue
            count = 0
            for b3, b6, v in choices(3, e, e > 0):
                for b4, b5, w in choices(4, f, e == 0 and f > 0):
                    if b4 & ~b3 or b6 & ~b5:
                        continue
                    count += 1
                    if can_cover(ALL & ~(v | w), 3-(e+f)//2):
                        raise ValueError(f"surviving choices {b3, b4, b5, b6}")
            print(f"e = {e}, f = {f}, checked {count:,}")
            total += count
    if total != 158585:
        raise ValueError("profile count")
    print(f"All {total:,} profiles excluded. Grade three <= 133 and <= 132 if grade five is 148.")


if __name__ == "__main__":
    check_grade_one()
    check_grade_three()
    check_endpoints()
    check_profiles()
