# The second band at n = 9

**Claim.** A planar point set with all angles strictly below 8π/9 has at most **320 points**. Consequently **α(N) = 8π/9 for 321 ≤ N ≤ 512**.

This is a proposed computer-assisted proof for the plane. It has not been formally verified in Lean. It uses the planar order, so the larger question about arbitrary discrete labelings at width 17 remains open here. The argument does not address the second band for n ≥ 10.

## Proof outline

The [geometric sweep](SWEEP17.md) gives either at most 256 points or one distinct word per site with the restrictions below. It specializes the arguments of Hamilton et al. from their [December 17 archive][archive]. We include the geometric argument, then check the finite bounds on the words directly. We use no weights. Write Gᵣ for the number of words of grade r.

| Grade | Bound | Proof |
|---|---:|---|
| 1 | 17 | [Compatibility of words with the same rise](ENDPOINTS17.md) |
| 3 | 133 | [Boundary choices in the triple graph](ENDPOINTS17.md) |
| 5 | 148 | Integer certificate below |
| 7 | 23 | [Clique enumeration](TOP17.md) |

If G₅ ≤ 147, the sum is at most 17 + 133 + 147 + 23 = 320. If G₅ = 148, [the endpoint argument](ENDPOINTS17.md) gives G₃ ≤ 132, so the sum is again at most 320. Independently, [the top layer check](TOP17.md) gives G₇ ≤ 22 in this latter case, which also suffices.

There is also a [separate argument for every k ≥ 6](THIRD_STRICT.md). A grade above its conjectured bound forces the third grade strictly below its bound. Here k = 8, so reaching 148 in grade five forces at most 132 in grade three. The finite checks below do not depend on this argument.

For completeness, [Szekeres’s upper construction](https://github.com/metavert-io/erdos-504/blob/main/note/NOTE.md#2-what-theorem-1-rests-on) can be used as follows. In the complex plane take the 512 sums

    ∑_{j=0}^8 bⱼ εʲ exp(iπj/9),    bⱼ ∈ {0,1}.

For sufficiently small positive ε the first differing digit determines the limiting direction of each difference, and all points are distinct. Two rays at one vertex whose first differing indices agree have the same leading sign and therefore limiting angle zero. With different indices their limiting lines are distinct multiples of π/9 apart, so the limiting angle is at most 8π/9. There are finitely many triples. Taking any N of these points and sending ε to zero bounds the infimum of the largest angle from above. The strict-set bound gives the matching lower bound for N ≥ 321.

## Sharpness of 320

The three-block example of [graded_blowup.py](../code/graded_blowup.py) has a direct planar realization in the limit. Measure bearings in units of θ = π/17. Place the block centers at (0,0), (1,0) and (1/2, tan(θ)/2). The first-to-second, first-to-third and second-to-third bearings are respectively 0, 1 and 16. Use the lists of internal directions

    (3,5,7,9,11,13,15),   (2,4,6,8,10,12,14),   (3,5,7,9,11,13).

Inside each block add all binary sums of its unit direction vectors with respective coefficients ε, ε², … as in the upper construction. There are 128 + 128 + 64 = 320 points. At each vertex the two external bearings approach the corresponding center bearings. The limiting internal lines are separated from each other and from the external lines by at least two units modulo 17. Two rays using the same internal line have the same leading sign, and two external rays approach angles at most 15 units apart. Thus every limiting angle is at most 15π/17, strictly below 8π/9. For example take ε = 1/1024. An internal difference has remainder at most 1/1023 times the leading length. For an external difference the perturbation is at most 2/1023 and the center separation is at least 1/2. Each ray is therefore within arcsin(4/1023) of its limiting bearing. Twice this is less than π/153, the margin between the two angle bounds. This gives a strict set of 320 points.

## Words and the pair test

At tick t write `*` for absence, otherwise write the ordinary role (1 for sending) XOR the parity of t. The resulting word has period 17 because ordinary roles complement after 17 ticks. There are no adjacent absences and two adjacent present positions read 10 by the [sweep](SWEEP17.md). The mask g records absences and b records present 1s.

Write x(t) for the ordinary role on the pair t,t+1 defined by either present member. This complements after 17 ticks. Let h consist of t where x(t−1) differs from x(t). Thus h is contained in g and the grade is |h|. The grade is odd because the role complements in a half turn. It is at most eight since h has no adjacent positions. This gives precisely the four possible grades above. The role sequence is the one in [ParityLift][lift] with its index shifted by one. Enumerate all g without adjacent absences, force adjacent present pairs to 10, then enumerate all remaining bits. Keeping |h| = 5 gives exactly 1,598 masks. Different sites have different masks because they disagree at their mutual crossing.

Two masks u,v need some jointly present tick d with opposite bits. Use their actual crossing. The order after d has the sender above the receiver, and this order persists until their next crossing at d+17. By [Front][front] and [Filter][filter] the present sites just after t occupy the initial ranks when read from below at even t and from above at odd t. Consequently, whenever just u is absent at t, bᵤ(d) must equal 1 if (t−d mod 17) is even and 0 if it is odd. When just v is absent the requirements reverse. Indeed, taking t in [d,d+16], u is above v precisely when u sends at d. Reject pairs for which no d satisfies all these requirements. There are 251,515 rejected pairs.

## Testing triples

Order the sites from bottom to top just before tick zero. As proved in [the sweep](SWEEP17.md), the lower of two sites sends at their crossing in ticks 0 through 16. For three sites in order, the successive labels x,y and the outer label z satisfy min(x,y) ≤ z ≤ max(x,y). At any site, two actual labels with opposite roles are separated by at least two ticks on the full circle of length 34.

For a directed pair u,v take the possible crossings d from the pair test above. Record d if u sends there and d+17 if u receives there. For a directed cycle of three sites take one such label on each edge. For at least one choice, the three successive differences modulo 34, including the wrap, must all belong to [2,17] or all belong to [17,32]. Indeed, in the order just described the cycle has labels x,y,z+17. If x < y, all differences are in [1,17] by betweenness and none can be 1 by separation of opposite roles at the intermediate site. If x > y, the reversed cycle gives the previous case. Equality x = y violates the opposite role condition. Rotating a cycle permutes the differences and reversing it negates and permutes them. Shifting all normalized words by one tick adds 18 modulo 34 to each directed label, so this test is invariant under shifts.

## An integer certificate with conditional inequalities

The compatibility rule is invariant under simultaneous cyclic shifts of the two normalized masks. The 1,598 candidates split into 94 orbits of size 17. Sort the tuples (x,h,g,b) as nonnegative integers with tick 0 the least significant bit. Choose the first tuple in each orbit, in that order. Let index 94s+i denote representative i shifted forward by s ticks, starting at i = s = 0.

Suppose there are at least 149 words of grade five. Retain a subset S of exactly r = 149 of them. We build a symmetric integer matrix A such that its sum over S × S must be nonnegative.

* [The vector file](../code/vectors17.txt) gives a vector v of length 1,598 for each representative i. Advancing a word one tick shifts its vector cyclically left by 94 entries.
* [The conditional inequalities](../code/groups17.txt) list rows consisting of an anchor i, a nonnegative integer weight w, and a group C of indices. For each row the [checker](../code/verify_planar17.py) verifies that if i is selected then at most one member of C may be selected. For any two members of C distinct from i, the [triple test](../code/triples17.py) must exclude that pair together with i. For a pair including i, the pair test must exclude the pair.

For a = 94s+i, write C+s for the set of indices obtained by rotating each member of C by s ticks. Define

    P(a,b) = ∑_{rows of i} w (1[b ∈ C+s] − 1[b = a]).

For each a in S, summing P(a,b) over b ∈ S gives a nonpositive value since each translated group associated to a meets S at most once.

[The remaining data](../code/products17.txt) start with one signed integer e per representative, extended by e(94s+i) = e(i). The next 60 lines list groups C of indices. The checker directly verifies that every such group has no compatible pair. Hence each translate C+t also meets S in at most one member. Take the list of all 1,020 translated groups. For groups B,C from this list the remaining rows specify a symmetric nonnegative matrix F. A row i,j,s,w adds w to F on group i translated by t and group j translated by t+s for every t modulo 17. Group indices start at zero.

Set u(B,a) = r·1[a ∈ B] − 1. Its sum over a ∈ S is nonpositive. Thus each product u(B,a)u(C,b) has nonnegative sum over S × S. Finally the sum of 2r·e(a)·1[a=b] − e(a) − e(b) over S × S is exactly zero. Together these give the desired matrix

    A(a,b) = r² (⟨v(a),v(b)⟩ − P(a,b) − P(b,a)
                 + 2r·e(a)·1[a=b] − e(a) − e(b))
             + ∑_{B,C} F(B,C) u(B,a) u(C,b).

Its sum over S × S is at least r² times the squared norm of the sum of the vectors. Entries are invariant under simultaneous shifts. The [integer check](../code/planar17.log) tests all 23,057 conditional inequalities, every diagonal orbit and all 120,528 ordered compatible pairs up to rotation.

* Each diagonal entry is at most L = 3,518,705,752,395,453.
* Each compatible entry is at most −D = −23,830,541,249,999.

Consequently 0 ≤ ∑_{a,b∈S} A(a,b) ≤ rL − r(r−1)D. This is impossible because 148D − L = 8,214,352,604,399 > 0. Hence grade five contributes at most 148 words, giving the third row of the table.

The vectors were found using semidefinite optimization with cyclic symmetry, followed by rounding. No assertion about convergence or numerical precision is needed.

## Reproduction

Run the following from the repository root. Python 3.10 or newer and a C++17 compiler suffice. The two Python checks use the standard library. The C++ checker takes no input files.

```sh
python3 -B code/verify_planar17.py
python3 -B code/verify_endpoints17.py
out=$(mktemp -d)
c++ -std=c++17 -O3 code/verify_top17.cpp -o "$out/verify_top17"
"$out/verify_top17"
```

The first check proves G₅ ≤ 148. The second bounds grades one and three, including the stronger bound when G₅ = 148. The third bounds grade seven and tests simultaneous equality with grade five. See the [integer](../code/planar17.log), [endpoint](../code/endpoints17.log) and [top layer](../code/top17.log) logs.

For an independent check of the grade-five certificate, run `python3 -B code/audit_planar17.py` with NumPy installed. The [independent checker](../code/audit_planar17.py) enumerates ternary words directly and tries all six site orders for triples that pass the pair test. It verifies every translated group and the full matrix. It checks an upper bound on all intermediate integer magnitudes before constructing the signed 64-bit matrix. See the [audit log](../code/audit17.log).

[archive]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/INDEX.md
[front]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/Front/proof.md
[filter]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/Filter/proof.md
[lift]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/ParityLift/proof.md
