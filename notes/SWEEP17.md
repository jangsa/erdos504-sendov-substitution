# From a strict planar set to words on 17 ticks

This is a specialization of the geometric arguments of Hamilton et al. in [SplitCode §1][split], [Inner §§1–2][inner], [Front][front] and [Filter][filter]. We give the argument here to specify all inputs to the finite checks. We only need one word per physical site. Extra copies and weights from the full [ParityLift][lift] construction are unnecessary for this application.

Let Q be a finite set of at least three distinct points, with all angles strictly below 8π/9. We show that either |Q| ≤ 256 or the sites give distinct words satisfying the pair and triple tests of [PLANAR17](PLANAR17.md). This is a written proof.

## A rotating order and integer times

Use π/9 as the angle unit. With e(θ) the unit vector of bearing θ, sort the sites by height det(e(θ),P). For sites P and R, the crossing P → R occurs when e(θ) points from P to R. The sender P goes from below to above the receiver R, as is seen by taking the sign of det(e(θ),R−P) on either side. No three sites are collinear. Simultaneous crossings therefore involve disjoint pairs, at distinct heights.

On the cylinder of period 18 take the crossings as vertices. The arcs on a site go from each crossing to its next one as θ increases. A gap g lies strictly between 0 and 9 since antipodes occur and a site sees at least two distinct lines. Give the arc cost d = ⌈g⌉−1. Thus 0 ≤ d < g, unchanged by the antipodal shift of 9. A change of role at the site gives two rays making angle 9−g in these units. Hence g > 1 and d ≥ 1 in this case.

Every simple directed circuit winds once. In fact a circuit that winds w times is a continuous height graph H over a lifted interval of length 18w, with equal endpoint heights. If w ≥ 2, the continuous function H(t+18)−H(t) must vanish somewhere. Its values at the w consecutive turn starts sum to zero. The two visits would be to the same point of the cylinder. At a crossing that repeats a vertex, and elsewhere it repeats an open arc, both impossible for a simple circuit. Thus the total integer cost is strictly less than 18 and is at most 17.

Use M = 17 if some simple circuit reaches 17 and M = 16 otherwise. For each vertex choose an angle in [0,18). Subtract M from the cost of any arc that wraps through zero. All circuits have nonpositive adjusted cost by decomposition into simple ones. The maximum adjusted cost of a walk ending at any vertex exists, since removing cycles cannot hurt and we allow a walk of length zero. Call this potential p and extend it to lifted crossings by adding M on each full turn. Its increase along an arc is at least d. For a crossing v at time θ set

    r(v,θ) = p(v,θ) + p(reverse v,θ+9).

These integer labels increase by at least 2d on each arc, and increase by M at the antipode. In particular, opposite roles at one site require labels at distance at least two on the circle of length 2M. Along either path between those incidences there must be a change of role.

If M = 16, in ticks 0 through 15 each pair has one mutual crossing by antipodality. On each of the eight consecutive disjoint pairs of ticks record the role of the site where defined, choosing either bit if absent from both ticks. This is consistent by role separation. Two sites differ at the pair containing their meeting. Thus |Q| ≤ 2⁸.

## Aligning parity when M = 17

An arc is exact if its label increment equals twice its cost. Every cost-17 simple circuit is exact by summation. Conversely every simple circuit of exact arcs reaches 17, and parity is constant along exact arcs. We may speak of parity at a vertex since one full turn adds 34.

Consider the strongly connected components of the exact arcs that contain a circuit. Distinct such components are disjoint as subsets of the cylinder since any contact would share a vertex or an open arc. They are vertically ordered. To see this, take a simple circuit in each. They are disjoint graphs over a single turn, and each connected component must stay on one side of the other circuit. Every vertex and every internal exact arc in either component belongs to some simple circuit there. Comparing those circuits in turn proves the same order for all their points over each angular slice.

Antipodes reverse the order and change parity. Hence there is an even number of these components, with the lower half paired to the upper half. No exact path can go between the halves in either direction. Such a path would have to meet simple circuits from both middle components, which have opposite parity. If it starts or ends in a middle component, choose a circuit through the corresponding endpoint. A meeting with such a circuit forces its parity on the path.

Starting from odd components in the lower half and even components in the upper half, mark every vertex reachable by exact arcs. This set is antipodally invariant and includes no other cyclic component, by the separation and parity just proved. Increase r by one at marked vertices. Only arcs leaving the marked set lose slack and these had slack at least one. All cost-17 circuits remain exact. Every cost-17 circuit in the lower half is now even and every such circuit in the upper half is odd.

After that adjustment write the slack of an arc as its increment minus 2d. Give each vertex v the shortest total slack D(v) of a directed path from a cost-17 circuit to v. The values are finite since each site forms a directed cycle and every two sites meet. They are zero on those circuits and agree at antipodes. Replace r by r−D. The shortest-path inequalities keep every slack nonnegative. Shortest paths are now exact throughout. The cost-17 circuits are unchanged and every vertex has an exact predecessor, with an exact history going arbitrarily far back on a starting circuit.

## The order at label time

Rescale actual time to a = 17θ/9 and interpolate each lifted event time to (1−λ)a + λr for 0 ≤ λ < 1. The times stay strictly increasing along each site, and antipodal times differ by 17. Any two of the three pairs on a triple share a site. Thus on each triple the event order is unchanged. At a slice between events the most recent swap of each pair gives a transitive order on every triple, hence a total order. Each event swaps neighbors, as no third site changes its relation to either at the swap. Disjoint simultaneous events do not affect this argument. At a fixed nonintegral label slice the order for λ sufficiently close to 1 is exactly that specified by the labels. There are only finitely many event times per period.

An even cost-17 circuit stays below an odd one throughout interpolation. At a fixed λ the circuits cannot reverse order without sharing a swap or a site segment. The order is locally constant in λ as well, by evaluating at a slice away from all events. At λ = 0 the required order was established above.

For λ < 1, just between events, color each site by the parity of its last event. **All even sites lie below all odd sites.** To see this, trace the exact histories of two last events of opposite colors backwards. While both histories are defined they cannot meet. Successive events on each site stay strictly ordered, so two histories on that site at the same time between swaps would share an open arc. Swapping their ranks would require a shared event. Either kind of meeting would force equal parity. Their order far enough back is that of their starting circuits. From the earlier last event up to the later one the earlier site is stationary in the order and the other history cannot pass it. Neither site moves again before the slice. This proves the claim for interpolated orders and thus also at nonintegral label slices.

At a swap its new parity agrees with at least one participant's previous color by exact reachability. If a color changes, the ascending sender was even and the descending receiver odd. A change to even can therefore only occur at the receiver, and a change to odd only at the sender. Equivalently, an odd label increment at a site ends in reception if the new tick is even and in sending if odd. The assertion concerns the original consecutive events along that site, so it survives ties in integer time.

## Completing the words

Mark every actual event as present. If several events have equal label at one site they have the same role. In every gap of positive increment Δ after label t, make t+2, t+4, … present as long as the offset is strictly less than Δ. Use the terminal event's role for these extra positions. Do this antipodally. There are no adjacent absences. A pair of consecutive present ticks arises only at the end of an odd gap. Their roles agree by construction, or by role separation if Δ = 1. By the color change rule this pair sends when the earlier tick is even and receives when it is odd. Thus the role XOR tick parity reads 10 on every adjacent present pair.

A site is present at t exactly when the parity of its most recent actual event after processing tick t matches t. Hence the present sites form an initial segment from below at even ticks and from above at odd ticks. The normalized word repeats after 17 ticks. Every two sites have opposite bits at their actual crossing, so all words are distinct.

The actual crossings on ticks 0 through 16 give the required witnesses. The lower site at the initial slice sends at its unique crossing with the upper site. In a triple ordered at that slice, write x,y for the labels of the two neighboring pairs and z for that of the outer pair. If z were strictly earlier than both, immediately after z only the outer pair would have reversed. If strictly later than both, immediately before z only the outer pair would still have its initial order. Both violate transitivity. Thus z lies between x and y, including ties, and |x−y| ≥ 2 by opposite roles at the middle site. This gives the triple rule. The initial segment property above gives the pair rule at each tick with exactly one site absent. These arguments work at every choice of the initial even tick. Every residue modulo 17 has a unique even lift modulo 34.

[split]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/SplitCode/proof.md
[inner]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/Inner/proof.md
[front]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/Front/proof.md
[filter]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign2/claims/Filter/proof.md
[lift]: https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/ParityLift/proof.md
