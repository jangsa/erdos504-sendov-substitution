"""Necessary conditions for three copies of the planar lift at width 17."""
from functools import lru_cache
from itertools import product

P = 17


@lru_cache(maxsize=262144)
def directions(u, v):
    """Possible directed labels of the crossing, read from u to v."""
    g, b = u
    f, a = v
    labels = []
    for d in range(P):
        if not (((b ^ a) & ~(g | f)) >> d & 1):
            continue
        bit = (b >> d) & 1
        if any(bit != (((g >> t) & 1) ^ (((t-d) % P) % 2))
               for t in range(P) if ((g ^ f) >> t) & 1):
            continue
        sender = bit ^ (d % 2)
        labels.append(d if sender else d + P)
    return tuple(labels)


def possible(u, v, w):
    """A necessary test, with the three words in any order."""
    yz = directions(v, w)
    if not yz:
        return False
    for a, b, c in product(directions(u, v), yz, directions(w, u)):
        turns = ((b-a) % (2*P), (c-b) % (2*P), (a-c) % (2*P))
        if all(2 <= t <= P for t in turns) or all(P <= t <= 2*P-2 for t in turns):
            return True
    return False
