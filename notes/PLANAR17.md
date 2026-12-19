# The second band at n = 9

Assuming the December 17 written results of Hamilton et al., every planar set with all angles strictly below 8π/9 has at most **321 points**. Thus α(N) = 8π/9 for 322 ≤ N ≤ 512, using [Szekeres’s upper construction](https://github.com/metavert-io/erdos-504/blob/main/note/NOTE.md#2-what-theorem-1-rests-on). In the second band at n = 9, only N = 321 remains open. A strict set of that size would have to give exactly 17, 133, 148 and 23 copies, respectively, in grades 1, 3, 5 and 7. Since each site contributes at least one copy, equality would also force exactly one copy per site. The argument requires the geometric lift and does not establish the same cap for arbitrary direction labelings. It relies on the [off-Lean archive][archive] and the integer check below. It has no end-to-end Lean certificate.

## Using one and the same planar lift

Set k = 8, M = 17, U = 64. We may assume at least three sites. Strictness excludes collinear triples. In [SplitCode §1][split] the successive crossing costs are d = ⌈g⌉−1 for gaps g in units of π/9. These are nonnegative, at least 1 at changes of role, antipodally symmetric, and sum to at most 17 on each simple circuit. [Dom][dom] gives at most 4U = 256 if no circuit is tight. Otherwise use its aligned [Front][front] labeling with increments Δ ≥ 2d. This uses only [Inner §§1–2][inner]. In each gap put all marks at offsets 2,4,…,2⌊Δ/2⌋−2. Complete the remaining gaps of three deterministically with the terminal role, as required by [Filter][filter]. Use this labeling with every mark and every assignment throughout.

Each physical site contributes one copy per assignment of roles to its marks. [ParityLift][lift] gives total W* ≥ W ≥ |Q|, partitioned by the odd grades 1, 3, 5, 7. The following three bounds apply to these exact copies.

* [SignStrips][sign] gives 17 copies of grade one, one for each possible even rise, with ordered endpoint function f.
* [ThirdLayer][third] applies to these copies using f, the physical order and single crossings. It gives 2 C(8,3) + C(7,2) = 133 at grade three.
* [TopEven][top] requires n = 2ℓ+1 ≥ 7 and this same full lift. Here ℓ = 4 and the penultimate grade is 7, giving 6ℓ−1 = 23.

## A finite test for grade five

The following encoding uses the same planar hypotheses. At tick t write * for absence, otherwise write the ordinary role (1 for sending) XOR the parity of t. The resulting word has period 17 because ordinary roles complement after 17 ticks. There are no adjacent absences and two adjacent present positions read 10 by [Filter][filter] and [Front][front]. The mask g records absences and b records present 1s.

Write x(t) for the ordinary role on the pair t,t+1 defined by either present member. This complements after 17 ticks. Let h consist of t where x(t−1) differs from x(t). Thus h is contained in g and the grade is |h|. This is the canonical role sequence in [ParityLift][lift] with its index shifted by one. Enumerate all g without adjacent absences, force adjacent present pairs to 10, then enumerate all remaining bits. Keeping |h| = 5 gives exactly 1,598 masks. Two distinct copies cannot have identical masks because they differ at a mutual crossing or at an assigned mark.

Two masks u,v need some jointly present tick d with opposite bits. At different sites use their actual crossing. At the same site use any separating mark. For different sites the order after d has the sender above the receiver, and this order persists until their next crossing at d+17. By [Front][front] and [Filter][filter] the present sites just after t occupy the initial ranks when read from below at even t and from above at odd t. Consequently, whenever just u is absent at t, bᵤ(d) must equal 1 if (t−d mod 17) is even and 0 if it is odd. When just v is absent the requirements reverse. Indeed, taking t in [d,d+16], u is above v precisely when u sends at d. For equal sites there are no differences in absence masks, so the test still applies. Reject pairs for which no d satisfies all these requirements. There are 251,515 rejected pairs.

## Testing triples of copies

[ParityLift][lift] also orders all the copies just before tick 0. Within one site it orders assignments as binary integers, with the earliest mark the least significant bit, and takes a crossing at the greatest bit where two assignments differ. Thus copies from the same site have actual pair labels too. In the resulting order, the lower of any two sends at their crossing in the half-turn 0 through 16. For three in order the successive labels x,y and the long label z satisfy min(x,y) ≤ z ≤ max(x,y). Moreover, at a copy any two labels with opposite roles are separated by at least two ticks on the full circle of length 34.

For a directed pair u,v take the possible crossings d from the pair test above. Record d if u sends there and d+17 if u receives there. For a directed cycle of three copies take one such label on each edge. For at least one choice, the three successive differences modulo 34, including the wrap, must all belong to [2,17] or all belong to [17,32]. Indeed, in the order just described the cycle has labels x,y,z+17. If x < y, all differences are in [1,17] by betweenness and none can be 1 by separation of opposite roles at the intermediate copy. If x > y, the reversed cycle gives the previous case. Equality x = y violates the opposite role condition. Rotating a cycle permutes the differences and reversing it negates and permutes them. Shifting all normalized words by one tick adds 18 modulo 34 to each directed label, so this test is invariant under shifts.

## An integer certificate with conditional inequalities

The compatibility rule is invariant under simultaneous cyclic shifts of the two normalized masks. The 1,598 candidates split into 94 orbits of size 17. Sort the tuples (x,h,g,b) as nonnegative integers with tick 0 the least significant bit. Choose the first tuple in each orbit, in that order. Let index 94s+i denote representative i shifted forward by s ticks, starting at i = s = 0.

Suppose there are at least 149 copies of grade five. Retain a subset S of exactly r = 149 of them. We build a symmetric integer matrix A such that its sum over S × S must be nonnegative.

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

Consequently 0 ≤ ∑_{a,b∈S} A(a,b) ≤ rL − r(r−1)D. This is impossible because 148D − L = 8,214,352,604,399 > 0. Hence grade five contributes at most 148 copies, giving 17+133+148+23 = 321.

The vectors were found using semidefinite optimization with cyclic symmetry, followed by rounding. No assertion about convergence or numerical precision is needed. Run this command from the repository root with Python 3.10 or newer. It needs only the standard library.

```sh
python3 -B code/verify_planar17.py
```

For a second check, run `python3 -B code/audit_planar17.py` with NumPy installed. The [independent checker](../code/audit_planar17.py) enumerates ternary words directly and tries all six site orders for triples that pass the pair test. It verifies every translated group and the full matrix. It checks an upper bound on all intermediate integer magnitudes before constructing the signed 64-bit matrix. See the [audit log](../code/audit17.log).

[archive]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/INDEX.md
[split]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/SplitCode/proof.md
[dom]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign3/claims/Dom/proof.md
[front]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/Front/proof.md
[inner]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/Inner/SCOPE_NOTE.md
[filter]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/Filter/proof.md
[lift]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/ParityLift/proof.md
[sign]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/SignStrips/proof.md
[third]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign5/e2/ThirdLayer/proof.md
[top]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/TopEven/statement.md
