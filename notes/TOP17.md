# The joint bound on grades five and seven at n = 9

The [sweep](SWEEP17.md) gives one word per site in the tight case. We prove G₇ ≤ 23. If G₇ = 23 we also prove G₅ ≤ 147. Thus G₇ + G₅ ≤ 170, using the [integer certificate](PLANAR17.md) when G₇ ≤ 22. This provides a second way to exclude a total of 321, independent of the special grade-three endpoint exclusion. The top-layer cap agrees with the k = 8 case of [Hamilton et al., TopEven][top].

## Candidate words

Use the normalized words of [PLANAR17](PLANAR17.md). The crossing, separation and ordering properties follow from [the sweep](SWEEP17.md).

Write x(t) for the ordinary role at the first present member of t,t+1,
reading on the integer lift. Thus x(t+17) = 1−x(t). A flip at t means
x(t−1) ≠ x(t), and the grade counts the flips in one period. Direct
enumeration of all cyclic words using these adjacency rules gives
170 candidates of grade seven and 1,598 of grade five.

## The pair and triple tests

Order the sites from bottom to top just before tick 0. For two words u,v let E(u,v) consist of possible
crossing ticks d between 0 and 16 if u starts below v. At d both words
must be present, u sending and v receiving. In this order u lies above
v just after tick t exactly when t ≥ d. Whenever only one is present,
that one is below the other at even t and above it at odd t. This
gives a lower or upper bound on d for each such t.

Join two words when at least one of E(u,v) and E(v,u) is nonempty.
Every actual family is a clique. For three words test all six possible
orders. In order u,v,w we require a ∈ E(u,v), b ∈ E(v,w), c ∈ E(u,w)
with |a−b| ≥ 2 and c between a and b inclusively. These are necessary by
the opposite roles at v and betweenness in the sweep. For a+2 ≤ b,
it suffices to try the smallest a and the largest b, since that only
widens the permitted interval for c. Exchange the two short edges
for b+2 ≤ a. The test allows different orders in different triples.

## Enumerating the top layer

To find all 23-cliques of grade seven, extend a partial clique by r
further vertices. Greedily assign candidates to r−1 independent sets,
leaving out a vertex if it fits none. Any successful extension uses
at least one of the omitted vertices. Branch on those choices in
reverse list order, retaining just the neighbors of the chosen vertex
and excluding the choices of all earlier branches. This covers every
extension exactly once.

The checker finds **1,823,029** labeled 23-cliques. For each it checks
that no grade-seven vertex is adjacent to all 23, proving the cap.
For the remaining tests one may take the lexicographically first
clique in each orbit under rotation by two ticks. This is a change of
chart by an even number of ticks. The checker verifies that every pair
domain rotates accordingly, with reversed edges at the seam. In the
full system modulo 34 all directed crossing labels increase by two.
The input conditions therefore hold for a correspondingly rotated
family. One can also run the entire check without using any symmetry.

There are 107,237 cyclic representatives. Of these, 41,690 pass the
triple test on all triples of grade seven. For each such clique keep
only the grade-five candidates that pass the triple test with every
pair from the clique. Denote the surviving set by S.

## Bounding grade five inside S

Use 68 fixed colorings. For each tick t and each of the four functions
d from {0,1} to {0,1}, compute a word's color as follows.

1. Record c = x(t) and whether there is a flip at t+d(c).
2. Take u = t+d(c) if there is no flip and u = t+1−d(c) otherwise.
   Then u is a nonflip because flips cannot be adjacent.
3. Record which of the eight pairs (u+1,u+2), …, (u+15,u+16)
   meet the flip set.

Each coloring has 182 distinct colors. The checker directly tests
every pair of words sharing a color and verifies it is a nonedge.
Hence a clique uses each color at most once in each coloring.

All but 3,384 of the surviving representatives have fewer than 148
colors on S for at least one coloring. For the rest, consider each
v in the current S. A clique containing v lies entirely in v together
with its neighbors in S. If this set has fewer than 148 colors in any
coloring, delete v. The deletion preserves every possible clique of
size 148. Repeating this rule leaves fewer than 148 candidates in
every case. This proves the conditional cap of 147.

## Reproduction

The [checker](../code/verify_top17.cpp) uses C++17 with no external inputs. See the [output](../code/top17.log). From the repository root, compile as shown below.
Run either command after compilation. The second invocation tests
every labeled clique without dividing by rotations. That [full run](../code/top17_full.log) leaves 708,730 cliques after the triple test, of which 57,528 need neighborhood deletion. All are excluded from simultaneous equality.

```sh
out=$(mktemp -d)
c++ -O3 -std=c++17 code/verify_top17.cpp -o "$out/verify_top17"
"$out/verify_top17"
"$out/verify_top17" --all
```

[top]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/TopEven/statement.md
