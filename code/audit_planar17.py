"""Independent integer audit of the width-17 grade-five certificate.

Requires Python 3.10+ and NumPy. Builds ternary words directly. For a
triple, tries all six orders with betweenness in the ordinary chart.
All translated groups are tested, with no symmetry reduction of the tests.
The final matrix uses int64 with a checked bound on intermediate values.
The underlying planar lift is a mathematical prerequisite.
"""
from itertools import combinations, permutations
from pathlib import Path
import numpy as np

P = 17
GAP = -1
FULL = (1 << P) - 1


def check(condition, what):
    if not condition:
        raise ValueError(what)


def legal(a, b):
    if a == GAP or b == GAP:
        return a != b
    return (a, b) == (1, 0)


def chart_sign(w, t):
    """Use the first present member of t,t+1 in the lifted sequence."""
    if w[t % P] == GAP:
        t += 1
    return w[t % P] ^ (t % 2)


def changes(w):
    return [t for t in range(P) if w[t] == GAP and w[t-1] != w[(t+1) % P]]


def words(prefix=()):
    if len(prefix) == P:
        if legal(prefix[-1], prefix[0]):
            jumps = changes(prefix)
            check(jumps == [t for t in range(P)
                            if chart_sign(prefix, t-1) != chart_sign(prefix, t)],
                  "incorrect determination of grade")
            if len(jumps) == 5:
                yield prefix
        return
    for a in (1, 0, GAP):
        if not prefix or legal(prefix[-1], a):
            yield from words(prefix + (a,))


def key(w):
    x = sum(chart_sign(w, i) << i for i in range(P))
    h = sum(1 << i for i in changes(w))
    g = sum(1 << i for i, a in enumerate(w) if a == GAP)
    b = sum(1 << i for i, a in enumerate(w) if a == 1)
    return x, h, g, b


def shift(w, s):
    return w[-s:] + w[:-s]


def candidates():
    all_words = sorted(words(), key=key)
    reps = [w for w in all_words if w == min((shift(w, s) for s in range(P)), key=key)]
    result = [shift(w, s) for s in range(P) for w in reps]
    check(len(reps) == 94 and len(result) == len(set(result)) == len(all_words) == 1598,
          "unexpected candidate or orbit count")
    check(set(result) == set(all_words), "orbit indexing misses a word")
    return result, len(reps)


def crossings(ws):
    """Entry i,j lists possible ticks for the pair if i starts below j.

    The lower site sends to the higher and ends above it. A site present
    alone is required to be below the other after even ticks and above
    the other after odd ticks. Each requirement therefore restricts the
    exchange to a prefix or a suffix of the 17-tick chart.
    """
    w = np.asarray(ws, dtype=np.int8)
    n = len(ws)
    valid = np.full((n, n), FULL, dtype=np.int32)
    sender = np.zeros_like(valid)
    for t in range(P):
        hit = w[:, t] != GAP
        role = w[:, t] ^ (t % 2)
        send = hit & (role == 1)
        receive = hit & (role == 0)
        sender[send[:, None] & receive[None, :]] |= 1 << t
        i_only = hit[:, None] & ~hit[None, :]
        through = (1 << (t+1)) - 1
        later = FULL ^ through
        valid[i_only] &= through if t % 2 else later
        valid[i_only.T] &= later if t % 2 else through
    labels = sender & valid
    good = (labels | labels.T) != 0
    count = int(np.count_nonzero(good))
    incompatible = (n*(n-1) - count) // 2
    check(incompatible == 251515 and not good.diagonal().any(), "pair count")
    print(f"All {n*(n-1)//2:,} unordered pairs classified, {incompatible:,} incompatible.")
    return labels, good


def read_groups(n, N):
    rows = []
    total = [0]*n
    for line in Path(__file__).with_name("groups17.txt").read_text().splitlines():
        i, weight, *group = map(int, line.split())
        check(0 <= i < n and weight >= 0, "anchor or coefficient")
        check(len(set(group)) == len(group) and all(0 <= j < N for j in group), "members")
        check(i not in group, "certificate requires non-anchor groups")
        rows.append((i, weight, group))
        total[i] += weight
    check(len(rows) == 23057, "group count")
    return rows, max(total)


def triples(rows, shifts, labels, good):
    """Check every pair in every conditional group, at every translation."""
    # Given a lower-middle-upper order, let A and B be the allowed label
    # sets of its short edges and C that of its long edge. For a in A,
    # b in B and a+2 <= b, choosing the least a and greatest b only enlarges
    # the permitted interval for c in C. Also test the opposite inequality.
    masks = range(FULL+1)
    first = np.array([(m & -m).bit_length()-1 if m else P for m in masks], dtype=np.int16)
    last = np.array([m.bit_length()-1 for m in masks], dtype=np.int16)
    suffix = FULL ^ ((np.int32(1) << first.astype(np.int32))-1)
    prefix = (np.int32(1) << (last.astype(np.int32)+1))-1

    def between(a, b, c):
        return (first[a]+2 <= last[b]) & ((suffix[a] & prefix[b] & c) != 0)

    count = sum(len(row)*(len(row)-1)//2 for _, _, row in rows)
    tests = np.array([(i, a, b) for i, _, row in rows for a, b in combinations(row, 2)],
                     dtype=np.int32).T.copy()
    check(tests.shape == (3, count), "missing triples")
    examined = 0
    for moved in shifts:
        u, v, w = moved[tests]
        active = good[u, v] & good[v, w] & good[u, w]
        examined += int(np.count_nonzero(active))
        for i, j, k in permutations((u[active], v[active], w[active])):
            a, b, c = labels[i, j], labels[j, k], labels[i, k]
            feasible = between(a, b, c) | between(b, a, c)
            if feasible.any():
                ix = np.flatnonzero(feasible)[0]
                raise ValueError(f"possible in order {(int(i[ix]), int(j[ix]), int(k[ix]))}")
    print(f"{len(rows):,} conditional groups, {len(shifts)*count:,} translated triple tests.")
    print(f"{examined:,} passed the pair test. None passed any of the six order tests.")


def evaluate(ws, n, rows, bound, shifts):
    N = len(ws)
    limit = 10**5
    raw = [list(map(int, line.split()))
           for line in Path(__file__).with_name("vectors17.txt").read_text().splitlines()]
    check(len(raw) == n and all(len(row) == N for row in raw), "vector dimensions")
    check(all(abs(x) <= limit for row in raw for x in row), "vector entries")
    # At a fixed anchor every group is used at most once. Its contribution
    # to any single entry is bounded by the nonnegative coefficient.
    check(N*limit**2 + 2*bound < 2**63, "int64 may overflow")
    basis = np.asarray(raw, dtype=np.int64)
    vectors = np.empty((N, N), dtype=np.int64)
    penalty = np.zeros((N, N), dtype=np.int64)
    anchors, members, coeff = np.array([(i, j, w) for i, w, group in rows
                                       for j in group] + [(i, i, -w) for i, w, _ in rows],
                                      dtype=np.int64).T
    for s, moved in enumerate(shifts):
        vectors[moved[:n]] = np.roll(basis, -s*n, axis=1)
        np.add.at(penalty, (moved[anchors], moved[members]), coeff)
    return vectors @ vectors.T - penalty - penalty.T



def adjust(A, shifts, good, group_bound):
    """Compute the bilinear form directly on translated indicator vectors."""
    r = 149
    N = len(A)
    n = N // len(shifts)
    raw = [list(map(int, line.split()))
           for line in Path(__file__).with_name("products17.txt").read_text().splitlines()]
    coeff = raw.pop(0)
    check(len(coeff) == n, "row count")
    m = 60
    groups, entries = raw[:m], raw[m:]
    check(len(groups) == m, "unconditional group count")
    for i, j, s, w in entries:
        check(0 <= i < m and 0 <= j < m and 0 <= s < P and w >= 0, "pair entry")
    mass = P * sum(row[3] for row in entries)
    # Every component of each indicator has magnitude at most r. The
    # following Python integer bound also covers both matrix products
    # and the row corrections in any order of summation.
    bound = N * 10**10 + 2 * group_bound + mass + (2*r+2) * max(map(abs, coeff))
    check(bound * r**2 < 2**63, "int64 may overflow in the adjustment")
    W = np.zeros((m*P, m*P), dtype=np.int64)
    B = np.full((m*P, N), -1, dtype=np.int64)
    u = np.zeros(N, dtype=np.int64)
    for t, perm in enumerate(shifts):
        u[perm[:n]] = coeff
        for i, j, s, w in entries:
            W[m*t+i, m*((t+s) % P)+j] += w
        for i, group in enumerate(groups):
            check(all(0 <= v < N for v in group) and len(set(group)) == len(group),
                  "invalid group")
            idx = perm[group]
            check(not good[np.ix_(idx, idx)].any(), "group contains a compatible pair")
            B[t*m+i, idx] += r
    check(np.array_equal(W, W.T) and int(W.sum()) == mass, "pair weights")
    print(f"Checked {m*P:,} translated groups and {P*len(entries):,} pair weights.")
    return r*r*(A + np.diag(2*r*u) - u[:, None] - u[None, :]) + B.T @ W @ B


def main():
    ws, n = candidates()
    labels, good = crossings(ws)
    idx = {w: i for i, w in enumerate(ws)}
    shifts = np.array([[idx[shift(w, s)] for w in ws] for s in range(P)], dtype=np.int32)
    rows, bound = read_groups(n, len(ws))
    triples(rows, shifts, labels, good)
    A = evaluate(ws, n, rows, bound, shifts)
    A = adjust(A, shifts, good, bound)
    check(np.array_equal(A, A.T), "adjusted matrix should be symmetric")
    L = int(A.diagonal().max())
    D = -int(A[good].max())
    print(f"Checked {len(ws):,} diagonals and {np.count_nonzero(good):,} directed compatible pairs.")
    print(f"L = {L:,}, D = {D:,}, 148 D - L = {148*D-L:,}.")
    check((L, D) == (3518705752395453, 23830541249999), "certificate constants changed")
    check(D > 0 and 148*D > L, "insufficient margin")
    print(f"Grade-five cap 148. The endpoint check is separate.")


if __name__ == "__main__":
    main()
