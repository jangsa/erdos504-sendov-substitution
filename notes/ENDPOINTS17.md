# Equality in grades three and five is impossible

Use the words and notation of [the width-17 argument](PLANAR17.md), one per site. We prove

    G₁ ≤ 17,    G₃ ≤ 133,    and    G₅ = 148  implies  G₃ ≤ 132.

The graph, threshold choices and segment count come from [Hamilton et al., ThirdLayer][statement], its [proof][third] and [SignStrips][sign]. Here we check the required graph properties directly, including the existence of threshold choices. All finite tests appear in [verify_endpoints17.py](../code/verify_endpoints17.py). There is no SAT solver.

## 1. Two edges excluded by grade five

All slots are modulo 17. Slot s denotes the even tick 2s on the doubled cycle. For a normalized word with flips h, a flip at t−1 forces that tick to be absent, with ticks t−2 and t present. It gives an even rise or fall at slot 9t, since 9 is the inverse of 2 modulo 17. The bit at t is present, and is 1 for a rise or 0 for a fall. This convention also works when t is odd since moving to the even lift complements the ordinary role.

In grade one the checker finds one rise per word. Words with the same rise are incompatible by direct pair tests. This gives G₁ ≤ 17.

The ThirdLayer graph has triples of slots whose three cyclic gaps are at most 8. A triple is interior if its gaps are all strictly less than 8. A line (a,d), for 2 ≤ d ≤ 7, is the path on

    {a, a+d, a+8+j},   j = 1, …, d.

A grade-three word gives either a selected interior vertex at its three even rises, or a selected edge j to j+1 on (a,d) with even rises a and a+d and even fall a+j. The code enumerates all 1,666 grade-three words, checks this classification and verifies by the pair test that each of the 442 objects can occur at most once.

Suppose G₅ = 148. Neither end edge on any line (a,7) can be selected. By translation it suffices to take a = 0 and j = 1 or 6. Enumerating the words as in the grade-five certificate, with three flips, gives one word for each such edge. In tick order starting at 0, the two words are `1*0*0*0*0*0*0*10*` and `1*1*1*1*1*1*0*10*`.

For either word, exactly 1,222 grade-five words pass the necessary pair test against it. The following partition of these words has 147 classes. Choose t = 15 for j = 1 and t = 14 for j = 6. For each grade-five word use its x and h as in [the pair test](PLANAR17.md). Set z equal to 1 if t belongs to h, otherwise 0. Put u = t+z. Record x(t), z and the subset of the eight pairs (u+1,u+2), …, (u+15,u+16) that meet h. The checker directly verifies pairwise incompatibility inside every class, so at most 147 words could coexist with that end edge.

## 2. The number of internal segments

We check the following conditions directly. For every excluded pair of objects, every two words representing those objects fail the necessary pair test.

* A selected vertex is on no selected edge. Meeting selected edges belong to the same line.
* Two selected interior vertices cannot admit a matching of their slots with all three displacements in {8,9} modulo 17.
* In the boundary notation below, a selected last edge requiring bit 1 at (c,t) and a selected first edge requiring bit 0 at (c,u) cannot coexist when u ≤ t.

On each line take the maximal consecutive runs of selected edges. An internal segment is a run touching neither boundary endpoint. Also count each unused interior vertex as one internal segment consisting of that vertex alone. Such a vertex lies on some line, since all its gaps lie between 3 and 7. Let L count these segments and H count complete lines, where every edge is selected. A run meeting both ends contributes one more edge than its number of interior vertices. A run meeting one end contributes the same number. An internal segment contributes one less. The disjointness rules and the 85 interior vertices therefore give

    G₃ = 85 + H − L.

The boundary vertices that lie on lines are B(c,t) = {c,c+t,c+t+8}, for 2 ≤ t ≤ 7. At each such vertex choose either the line (c,t) ending there (bit 1) or the line (c+t+8,9−t) starting there (bit 0). Respect any incident selected edge. By the last exclusion above, all required ones in a row precede all required zeros. We can therefore choose the bits in row c to be 1 exactly for t ≤ h_c, with 1 ≤ h_c ≤ 7. These thresholds are unrelated to the flip mask h.

The line starting at B(c,t) ends at the cell

    S(c,t) = (c+t+8, 9−t).

It is chosen by both ends precisely on a transition 01, and by exactly one end when the two bits agree. Let E be the number of equal transitions. Among the 102 choices at most (102−E)/2 lines are chosen by both ends. All complete lines need both choices. Consequently G₃ ≥ 133 would imply

    48 ≤ H − L ≤ (102 − E)/2 − L,    hence E + 2L ≤ 6.

## 3. Two reasons the outer columns can be fixed

Since S² advances c by 8, each pair of columns t and 9−t forms one cycle of length 34. In either of the two cases below we may take **2 ≤ h_c ≤ 6**, so that columns 2 and 7 alternate and contribute no equal transitions.

* If G₃ ≥ 134, the same count gives E + 2L ≤ 4. Each cycle has an even number of equal transitions since its length is even. Thus one of the three cycles has no equal transitions. Its bits alternate, so S² makes the bits in each of its two columns constant. By nesting, the smaller column has all ones and the larger all zeros. Hence column 2 is all ones and column 7 all zeros.
* If G₃ ≥ 133 and G₅ = 148, Section 1 excludes both end edges of every line of parameter 7. Thus t = 2 never requires a zero and t = 7 never requires a one. Clip the thresholds to [2,6] before counting. The inequality E + 2L ≤ 6 holds for this choice.

## 4. A finite covering test

Let e and f′ count the equal transitions in column pairs (3,6) and (4,5). Each count is even. The checker enumerates even e,f′ with e+f′ ≤ 6. It chooses the positions of the equal transitions on each cycle and the first bit, and retains only rows of threshold form. If f′ = 0, alternation forces every threshold to be 4 and hence e = 0. When a count is positive, translation lets us put an equal transition of the first such pair at a cell in row zero. This normalization can count a profile more than once.

Remove from consideration all interior vertices on any line chosen by at least one endpoint. In particular this removes the interiors of all runs meeting a boundary. Lines of parameter 2 have no interior vertices and those of parameter 7 are never chosen. Among the remaining vertices, every vertex is selected or covered by an internal segment. Thus for each forbidden matching pair at least one member must be covered. We may enlarge each internal segment to a whole line for this necessary test. The checker takes one conflicting pair, tries each line through either endpoint, deletes that line and repeats with one less unit of budget. If the pair set becomes empty the profile survives. If there is still a conflict with budget zero the branch fails. This tests every possible cover with at most 3−(e+f′)/2 lines.

The [replay](../code/endpoints17.log) checks 158,585 profiles, including repeated representatives. None survives. This proves the claim.

```sh
python3 -B code/verify_endpoints17.py
```

[statement]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign5/e2/ThirdLayer/statement.md
[third]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign5/e2/ThirdLayer/proof.md
[sign]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/SignStrips/proof.md
