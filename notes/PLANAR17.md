# A planar bound at n = 9

**Scope.** Assuming the December 17 written results of Hamilton et al., every planar set with all angles strictly below 8π/9 has at most **329 points**. Thus α(N) = 8π/9 for 330 ≤ N ≤ 512, using [Szekeres’s upper construction](https://github.com/metavert-io/erdos-504/blob/main/note/NOTE.md#2-what-theorem-1-rests-on). This argument leaves 321–329 open and does not establish the same cap for arbitrary direction labelings. It relies on the [written proofs in the archive][archive] and the integer check below. It has no end-to-end Lean certificate.

## Using one and the same planar lift

Set k = 8, M = 17, U = 64. We may assume at least three sites. Strictness excludes collinear triples. In [SplitCode §1][split] the successive crossing costs are d = ⌈g⌉−1 for gaps g in units of π/9. These are nonnegative, at least 1 at changes of role, antipodally symmetric, and sum to at most 17 on each simple circuit. [Dom][dom] gives at most 4U = 256 if no circuit is tight. Otherwise use its aligned [Front][front] labeling with increments Δ ≥ 2d. This uses only [Inner §§1–2][inner]. In each gap put all marks at offsets 2,4,…,2⌊Δ/2⌋−2. Complete the remaining gaps of three deterministically with the terminal role, as required by [Filter][filter]. The same labeling, all the marks and the full set of assignments are needed in every grade.

Each physical site contributes one copy per assignment of roles to its marks. [ParityLift][lift] gives total W\* ≥ W ≥ |Q|, partitioned by the odd grades 1, 3, 5, 7. The following three bounds apply to these exact copies.

* [SignStrips][sign] gives 17 copies of grade one, one for each possible even rise, with ordered endpoint function f.
* [ThirdLayer][third] applies to these copies using f, the physical order and single crossings. It gives 2 C(8,3) + C(7,2) = 133 at grade three.
* [TopEven][top] requires n = 2ℓ+1 ≥ 7 and this same full lift. Here ℓ = 4 and the penultimate grade is 7, giving 6ℓ−1 = 23.

## A finite test for grade five

The following encoding uses the same planar hypotheses. At tick t write `*` for absence, otherwise write the ordinary role (1 for sending) XOR the parity of t. The resulting word has period 17 because ordinary roles complement after 17 ticks. There are no adjacent absences and two adjacent present positions read 10 by [Filter][filter] and [Front][front]. The mask g records absences and b records present 1s.

Write x(t) for the ordinary role on the pair t,t+1 defined by either present member. This complements after 17 ticks. Let h consist of t where x(t−1) differs from x(t). Thus h is contained in g and the grade is |h|. This is the canonical role sequence in [ParityLift][lift] with its index shifted by one. Enumerate all g without adjacent absences, force adjacent present pairs to 10, then enumerate all remaining bits. Keeping |h| = 5 gives exactly 1,598 masks. Two distinct copies cannot have identical masks because they differ at a mutual crossing or at an assigned mark.

Two masks u,v need some jointly present tick d with opposite bits. At different sites use their actual crossing. At the same site use any separating mark. For different sites the order after d has the sender above the receiver, and this order persists until their next crossing at d+17. By [Front][front] and [Filter][filter] the present sites just after t occupy the initial ranks when read from below at even t and from above at odd t. Consequently, whenever just u is absent at t, bᵤ(d) must equal 1 if (t−d mod 17) is even and 0 if it is odd. When just v is absent the requirements reverse. Indeed, taking t in [d,d+16], u is above v precisely when u sends at d. For equal sites there are no differences in absence masks, so the test still applies. Reject pairs for which no d satisfies all these requirements. There are 251,515 rejected pairs.

## Checking an integer certificate

The compatibility rule is invariant under simultaneous cyclic shifts of the two normalized masks. The 1,598 candidates split into 94 orbits of size 17. Sort the tuples (x,h,g,b) as nonnegative integers with tick 0 the least significant bit. Choose the first tuple in each orbit, in that order. Only g and b are needed after this.

[The certificate](../code/gram17.txt) has one integer vector of length 1,598 for each representative. Advancing both masks of a word by one tick advances its vector by a cyclic left shift of 94 entries. This is consistent after 17 shifts. Inner products are invariant under simultaneous shifts, so it suffices to compare each representative with every compatible word. [The checker](../code/verify_gram17.py) uses Python integer arithmetic and no external libraries. It verifies the following inequalities over all 120,528 ordered compatible pairs up to rotation.

* Every squared norm is at most L = 10,435,569,536.
* Every compatible pair has inner product at most −D = −66,920,281.

For a family of r distinct copies the squared norm of the sum of their vectors is therefore at most rL − r(r−1)D. It is nonnegative, and 156D − L = 3,994,300 > 0. Hence r ≤ 156. This gives the asserted total bound 17+133+156+23 = 329.

The vectors were found by a numerical semidefinite optimization with cyclic symmetry, followed by rounding a matrix square root. No assertion about convergence or numerical precision is needed to check the inequalities. Run from `code/` with Python 3.10 or newer.

```sh
python3 -B verify_gram17.py
```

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
