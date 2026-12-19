# A strict third-grade bound for every $k\ge6$

Consider the planar word families described below. Put $p=2k+1$, $U=2^{k-2}$, $k\ge6$. Assume that for each tick residue at least one word has an even fall there (the pattern $1{*}0$ ending there). We prove
$$
             N_3 \le 2\binom{k}{3}+\binom{k-1}{2}-1.       \tag{A}
$$
In particular $N_3\le132$ for $k=8$.

If any odd grade r exceeds
$$
                 Q_r=2\binom{k}{r}+\binom{k-1}{r-1},
$$
then every tick has an even fall. In particular the strict bound (A) is necessary in a counterexample of size greater than $5U$, since the $Q_r$ sum to $5U$. Since $N_1$ is at most $Q_1$ by the jump count below, the grades from five onward would have to exceed their combined allowance by at least two. Bounding all remaining grades when every fall occurs is still open.

The graph, segment count, threshold choices, marks and layer tests below come from [SignStrips](https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/SignStrips/proof.md) and [ThirdLayer](https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign5/e2/ThirdLayer/proof.md). We give the details to specify the equality case being excluded. The new steps exclude the end edges of the longest lines, propagate forced choices between rows, forbid adjacent good rows and locate many marks in two rows.

## Input from the planar lift

The [sweep](SWEEP17.md) works unchanged for strict angles below $k\pi/(k+1)$. Use angle unit $\pi/(k+1)$, angular period $2k+2=p+1$ and half-turn of $k+1$ angle units. A simple circuit has integer cost at most p. In the tight case take label period $2p$, with antipodal shift p. This gives one word per site satisfying the following hypotheses. In the non-tight case take antipodal shift $2k$ and use k pairs of ticks to get at most $2^k$ sites. The same word hypotheses also apply to the expanded copies in [ParityLift](https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign4/claims/ParityLift/proof.md), [OddTransfer](https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign5/e2/OddTransfer/proof.md) and SignStrips.

* Each site is represented by one or more copies. Each copy is a periodic word on p ticks with letters $0,1,*$. A star means absence. There are no adjacent stars. Two adjacent present letters must read 10. In what follows a letter means the normalized role. The ordinary role is that letter at even ticks and its complement at odd ticks. Ordinary role 1 sends and role 0 receives.
* Distinct copies disagree at a jointly present tick. Copies of one site have identical activity. At distinct sites the pair crosses exactly once in every p consecutive ticks, with both present and the lower one sending to the higher one. This reverses their order, which stays fixed between their crossings. Just after an even tick every present site lies below every absent one. Just after an odd tick every present site lies above every absent one.
* Even slot j is tick $2j$ modulo p. We use no endpoint function from grade one.

All slot indices are cyclic modulo p. We lift to integers in the indicated cyclic order whenever comparing endpoints. For ordinary roles one full turn is $2p$ ticks, since translation by p complements each ordinary role.

## Jumps and their parity

Let $w(t)$ be the ordinary role on the pair $t-1,t$, using the present member or their common role. There is a jump into t exactly when $w(t-1)\ne w(t)$, so $t-1$ must be absent and $t-2,t$ must be present with different letters. Consecutive jumps are impossible. Since $w(t+p)=1-w(t)$, the number r of jumps per p ticks is odd, and $r\le k$. This is the grade. A jump on the even lift is a rise for $0{*}1$ and a fall for $1{*}0$. Each jump modulo p has exactly one even lift modulo $2p$, with its opposite jump at the antipode. Thus an even fall into an odd tick residue means that the pattern is $1{*}0$ when read in normalized letters.

The active slots of a copy form q nonempty maximal cyclic intervals. There is at least one absent slot since three present ticks in succession are impossible. Each interval starts with 0 and ends with 1. At its start the preceding even slot is absent, so the intervening odd tick is present and its adjacent pair reads 10. At the end the following even slot is absent and the same rule applies. Conversely a pair of adjacent present ticks, lifted with its first tick even, forces the following tick absent, so corresponds to an interval end. If there are m active slots, there are $p-m$ isolated absences in tick order, hence $m-(p-m)=q$ adjacent present pairs. Thus $m=(p+q)/2$.

Within each active interval, changes between consecutive slots are precisely the even jumps, and rises exceed falls by one. Thus their totals are $(r+q)/2$ and $(r-q)/2$. In grade one there is a unique even rise. Its position specifies the whole role sequence w, since the only other jump in a full turn is the antipodal fall. Thus two words with the same rise could not disagree at a joint contact. This proves $N_1\le p=Q_1$. In grade three, either $q=3$ with three even rises, or $q=1$ with two even rises and one even fall.

## Why a missing fall suffices

We include the counting argument of [EndRise](https://github.com/hamiltoneyeinc/erdos504-lean/blob/a0f6c9d307c52d201c2ae660c332c254412e5a05/advancements-202612/campaign5/e3/EndRise/proof.md). Rotate by an even shift to put the missing fall at tick zero. In grade r fix the sign $c=w(0)$. For words with no jump into zero, record the k pair roles
$$
 w(0), w(2),\ldots,w(2k-2)
$$
and append $1-c$. This is the role $w(2k)$ since $w(-1)=w(0)$. The record specifies the signs wherever present on ticks $-1,\ldots,2k-1$, so it is injective. Its k steps see exactly r changes since the jumps are isolated and the omitted step into zero is constant. This gives at most $\binom{k}{r}$ words per sign.

A word jumping into zero must have $c=1$, and it cannot jump into 1. Record $w(1), w(3),\ldots,w(2k-1)$ and append $w(2k+1)=1-c$. This time the record prescribes the signs on ticks 0 through $2k$. It starts with c and has r changes, one of them at the last step because of the jump at the antipode of zero. There are at most $\binom{k-1}{r-1}$ such words. This proves the assertion about $Q_r$. Henceforth assume all falls occur.

## The triple graph

Vertices are unordered triples of slots with all three cyclic gaps at most k. A vertex is interior if all gaps are strictly below k. The number of interior vertices is
$$
 I=\frac p3\binom{k-2}{2}.
$$
Indeed subtracting each of the three gaps from k gives a composition of $k-1$ into three positive parts. There are p starting slots and three descriptions of each triple. Each interior gap is at least 3 since the other two gaps sum to at most $2k-2$.

Each grade-three copy with $q=3$ selects the vertex of its three rise slots. The six ordinary jumps in $2p$ ticks alternate between rises and falls. Translation by p advances three jumps, so each rise is followed by the next rise at least two ticks before its antipodal fall. The gaps of the even rises are therefore even and at most $p-2$, hence at most $2k-2$ ticks. The selected vertex is interior.

For $q=1$ the active interval has $k+1$ slots. In order there are rises at $a,c=a+d$ separated by a fall at $b=a+j$, where $1\le j<d\le k-1$. The third ordinary rise in the full turn is the antipode of that fall, at tick $2(b+k)+1$. Define the line $(a,d)$ to be the path with successive vertices
$$
                   \{a,c,a+k+i\},\qquad 1\le i\le d .
$$
Its end vertices have a gap k and the others are interior. This copy selects the edge from index j to $j+1$.

The following exclusions will be used.

1. Distinct copies cannot have their three ordinary rises matched at tick displacements of absolute value at most one. Their falls then match in the same way by antipodality. Jump spacings of at least two preserve the order of matched jumps. The signs can differ only at the earlier tick of two jumps a tick apart, and that tick is absent in the copy with the later jump. This contradicts joint separation. Consequently no edge or selected vertex repeats. A selected vertex cannot lie on a selected edge, and selected edges meeting at a vertex must belong to the same line. Indeed for each edge its two fixed rises are exact at either endpoint, and its third rise differs by one tick from that endpoint's varying slot. At a meeting of different lines the varying slots are different, so corresponding rises are at most one tick apart.
2. Two distinct selected vertices cannot have a matching with every slot displacement k or $k+1$. The three absent ticks immediately preceding the rises of the first copy are $2a-1\bmod p$ at its three slots a. They have three odd cyclic gaps. In fact for each slot gap d the reverse tick distance is $p-2d>0$, and these three distances sum to p. A matching of the indicated kind moves each of these absent ticks by $-1$ or $+1$, forcing the second copy to be present at the original three ticks. The sites are distinct. Just after each such tick their ordinary order is determined by parity. Each successive odd gap forces a reversal, including the last gap up to the first tick translated by p. This requires at least three crossings in p ticks.

## The longest lines

No line with parameter $k-1$ has a chosen first or last edge. Translate its initial slot to 0. The active interval has $k+1$ slots and contains the changes at 0 and $k-1$, including their preceding slots. Thus it is $[-1,k-1]$. Its ticks in $[0,2k]$ are
$$
                       0,2,\ldots,2k-2,\quad 2k-1 .
$$
In particular slot $-1$ maps to tick $-2\equiv2k-1\bmod p$. Its normalized letter is 0. This gives an ordinary receipt at $-2$ and an ordinary send at $2k-1$.

For the first edge, the fall is at slot 1, so the copy receives on all even ticks 2 through $2k-4$. Compare a fall into $2k$, with letters $1{*}0$ ending there. It is absent at tick 0 since its letter at $2k$ is 0. Just after 0 the edge copy is lower. It has to send at the crossing in 1 through p. Its possible sends there are $2k-2$ and $2k-1$. At $2k-2$ both send, and at $2k-1$ the fall copy is absent.

For the last edge, the fall is at slot $k-2$, so the copy sends on all even ticks from 0 through $2k-6$ and again at $2k-2$. Compare a fall into $2k-1$. It is absent at $2k-2$, so the edge copy is lower then. At the crossing on $[-2,2k-2]$ the edge copy has to receive. Its only receipts there are at $-2$ and $2k-4$. Both receive at $-2$, and the fall copy is absent at $2k-4$ because it has letter 1 at $2k-3$.

## Segment count

Group the chosen edges of each line into maximal consecutive nonempty segments. Different segments have disjoint vertex sets by exclusion 1. Let H count complete lines, where a single segment reaches both boundary ends. Let L count internal segments, which reach neither end. Include in L each unused interior vertex as a singleton, where unused means neither selected nor on any chosen edge. Give each singleton any one incident line direction. This is possible since each cyclic gap of an interior vertex is between 3 and $k-1$, so fixing the ends of that gap gives a line through the vertex.

A segment with e edges has $e+1$ vertices. Its edge count minus its number of interior vertices is 1 for a complete line, 0 for a segment reaching one boundary, and $-1$ for an internal segment, including singletons. Each selected vertex contributes one to the score and uses one interior vertex. Thus
$$
  N_3=I+H-L,\qquad
  I+k(k-2)
     =\frac{(k-2)(2k^2+k-3)}{6}
     =2\binom{k}{3}+\binom{k-1}{2}.
$$
Assume for contradiction that $N_3\ge I+k(k-2)$, so $H-L\ge k(k-2)$.

## Boundary choices and marks

The end vertices of the lines are the cells
$$
          B(c,t)=\{c,c+t,c+t+k\},\qquad 2\le t\le k-1 .
$$
Each has exactly one gap k. At $B(c,t)$ the line $(c,t)$ ends and the line $(c+t+k,k+1-t)$ starts. Call choosing the former line left and the latter right. If an incident edge is selected, choose its line. The two possible edges cannot both be selected.

### Propagation of forced choices

A forced left choice at $(0,u)$ and a forced right choice at $(j,t)$ with $j\ge0$ imply $j+t>u$. Suppose instead that $j+t\le u$. The left edge has rises at 0 and u, with fall at $u-1$. Its active interval is $[v,v+k]$, where $u-k\le v\le-1$. The right edge has rises at $A=j+t-k-1$ and j, with fall at $A+1$. Its active interval is $[w,w+k]$, where $j-k\le w\le A-1$.

Now $A<v$ and $w+k\le j+t-2\le u-2$. The two intervals have total span at most $2k-1-j<p$ since their union lies in $[j-k,k-1]$. Thus there is no further overlap modulo p. On their common slots $[v,w+k]$, the only possible disagreements are at $0,\ldots,j-1$, where the left copy sends and the right receives. When $j=0$ this contradicts separation. Otherwise the sites are distinct since their activities differ. Their crossing, read at its even lift, must therefore be at some tick $2d$ with $0\le d<j$, leaving the left site above the right. But at $2(w+k+1)$ the left copy is present and the right absent, putting the left below. This later tick precedes $2d+p$ since $w+k+1\le u-1<k$, a contradiction.

Use this implication at every translate. Define
$$
 h_c=\max\left(\{2\}\cup
 \{u-j: j\ge0,\ (c-j,u)\text{ is forced left}\}\right).
$$
The maximum is attained since u is bounded and j is nonnegative. The longest-line exclusion rules out a forced left at $u=k-1$ and a forced right at $t=2$. The choices left exactly at $t\le h_c$ therefore respect all forced incidences, and
$$
                    2\le h_c\le k-2,\qquad h_{c-1}\le h_c+1 .
$$
The last inequality follows by increasing j by one. This stronger control of consecutive thresholds will locate the marks in the final count.

### Counting marks

Write $S(c,t)=(c+t+k,k+1-t)$, so $S^2(c,t)=(c+k,t)$. A step of S joins the start and end cells of one line. The line is doubly chosen for a right-left step, singly chosen for two equal choices, and unchosen for a left-right step. Mark the departing cell of a left-left step and the arriving cell of a right-right step. A left cell can only be marked on departure and a right cell only on arrival. Thus there are E marked cells, where E counts singly chosen lines. There are $p(k-2)$ cell choices in total and each complete line is doubly chosen. Hence $2H+E\le p(k-2)$, and using $H-L\ge k(k-2)$ gives
$$
               E+2L\le (p-2k)(k-2)=k-2 .                 \tag{1}
$$

Let $D_t$ count cells in column t whose chosen line is not doubly chosen. Then $\sum_t D_t=E$. If $A_t$ counts the doubly chosen lines with parameter t, then
$$
              D_t=p-A_t-A_{k+1-t}=D_{k+1-t}.
$$
Indeed each doubly chosen line uses one cell in each partner column, or two in the same column when the partners coincide. If $D_t=0$, the two columns alternate along S, so each column is constant by $S^2(c,t)=(c+k,t)$ and $\gcd(k,p)=1$. The constants are opposite. This is impossible for a self-paired column. Conversely opposite constant choices give zero counts.

Put $s=\min(\min_c h_c,k-\max_c h_c)-1\ge1$. Exactly the s pairs with smaller column $2\le t\le s+1$ have opposite constant choices, by the threshold property. Consequently
$$
                      E\ge k-2-2s,\qquad L\le s.
$$

## The layer test

Fix $1\le l\le s$. In each row c consider the l entries
$$
     V(c,t,l)=\{c,a,b\},\qquad
     a=c+t,\qquad b=c+t+k-l,\qquad h_c<t\le h_c+l .
$$
Their gaps are $t,k-l,k+1+l-t$, all strictly below k since $s+1\le h_c\le k-s-1$. They are interior vertices. We count entries with their indicated starting slots, even when underlying triples coincide.

If such an entry lies on a selected segment reaching a boundary, the line of that segment fixes one of the three gaps. The possibilities are as follows.

* The line fixing the arc from c to a ends at $(c,t)$, which chose right. Therefore it can only reach its starting boundary, requiring a right choice at the preceding cell under S. This marks $(c,t)$ on arrival.
* The line fixing the arc from b to c starts at $(c,t-l)$, which chose left. It can only reach its ending boundary, requiring a left choice at the next cell under S. This marks $(c,t-l)$ on departure.
* The line fixing the arc from a to b ends at $(a,k-l)$ and starts at $(b,l+1)$. Since $k-l>h_a$ and $l+1\le h_b$, neither boundary chooses this line.

For fixed l each mark explains at most one entry. A right mark in row c fixes its column t, and a left mark fixes the column $t-l$. Thus at most E entries lie on segments reaching a boundary. In particular each such entry has a mark in its own row.

An internal segment whose fixed gap differs from $k-l$ hits at most two entries. Indeed, the designated arc $a$ to $b$ of length $k-l$ must be one of the other two arcs. Fixing which one determines the variable slot uniquely from one end of the fixed arc, and also specifies the starting slot c. This argument includes the assigned directions of singletons. Thus if no internal segment has fixed gap $k-l$, at most $E+2L$ entries can fail to be selected vertices.

Compare rows c and $c+k$ at each shared t. The number of shared values is at least $l-|h_c-h_{c+k}|$. A changed choice in column t between these rows uses a step between equal choices in the two steps under S. Each such step is used by at most two comparisons of cells. Summing over all rows and columns gives $\sum_c|h_c-h_{c+k}|\le2E$. Hence there are at least $pl-2E$ comparisons of entries. The compared triples are translates by k and are distinct because k generates the whole cycle. By exclusion 2 they cannot both be selected. Each entry occurs in at most two comparisons, so in the absence of an internal segment of fixed gap $k-l$ we have
$$
                     pl-2E\le2(E+2L).
$$
For $2\le l\le s$ this would imply $4k+2\le pl\le4E+4L\le4(k-2)$ by (1). Therefore each such l requires an internal segment with fixed gap $k-l$.

## Adjacencies in the first layer

Use adjacency in order $+k$ on the rows. In row c test the entry
$$
                  V_c=\{c,c+h_c+1,c+h_c+k\}.
$$
Call a row bad if it has any mark or this entry lies on an internal segment. Every other row has a selected entry by the same layer test.

Two adjacent good rows are impossible. If $h_{c+k}<h_c$, some column changes from left to right in two steps of S, marking either the first or last cell. An increase of 0 or 1 is also impossible, since the selected entries then match with all displacements k or $k+1$ and are distinct since slot $c+k$ is missing from the first triple. For an increase of at least 2 put $t=h_c+1$. The cell $(c,t)$ chooses right, so its predecessor $(c+t,k+1-t)$ must choose left to avoid a mark in row c. The cell $(c+k,t+1)$ chooses left, so its successor $(c+t,k-t)$ must choose right to avoid a mark in row $c+k$. This contradicts the threshold in row $c+t$.

Thus at least $k+1$ rows are bad. If no internal segment has fixed gap $k-1$, then at most $E+2L$ rows are bad, contrary to (1). Together with the required segments of gaps $k-l$, $2\le l\le s$, this proves
$$
              L=s,\qquad E=k-2-2s,\qquad D_t\in\{0,1\}.
$$
There is exactly one internal segment of each gap $k-l$, $1\le l\le s$.

## How the first-layer hits constrain the marks

Let the gap $k-1$ segment fix the arc from a to $a+k-1$. Index the rows by $c=a+ki$, and set $g_i=h_c$. Then $g_{i+2}\le g_i+1$. The three gaps of $V_c$ are $g_i+1,k-1,k+1-g_i$. Call a hit by the segment on the middle gap a main hit. Since $c+g_i+1=a$ for such a hit, its row index is
$$
                       i=2g_i+2 .
$$
The other gaps are at most $k-s$, so among internal segments only the segment of fixed gap $k-s$ can hit either of them. This gives at most two extra rows. When $s=1$ this is the same segment, and the two extra indices can only be 0 and 3, from $c=a$ or $c=a+k-1$.

Let m be the number of main hits. From $k+1\le E+m+2$ we get $m\ge2s+1\ge3$. Reading main indices in increasing order from 0 to $p-1$, their heights form a strictly increasing list
$$
                   x_1<\cdots<x_m.
$$
Let $D=x_m-x_1\ge m-1$. From $g_{2x_1+2}=x_1$ to $g_{2x_m+2}=x_m$ there are exactly D steps of size two in the index. Each increases the height by at most one. Since the total increase equals D, every step increases it by one. Thus $g_{2x+2}=x$ throughout $x_1\le x\le x_m$, whether or not that row is a hit.

For each $x_1<t\le x_m$, column t is right at row index $2t$ and left at index $2t+2$. It therefore changes from right to left at some step $q\to q+1$, with $q=2t$ or $2t+1$. Since two S steps implement this row change, the intermediate cell is marked. If it is right it is marked on arrival, and if left on departure. Its column is $k+1-t$ and its index is $q+1-2t$ since $k^{-1}=-2\bmod p$. Hence at least D different marks, with different columns, lie in rows 1 and 2.

## The final count

The m main rows meet at most $2m$ adjacencies in the cycle of row indices. The remaining $E-D$ marks outside the specified D marks meet at most $2(E-D)$. For $s=1$, rows 1 and 2 together with the possible extras 0 and 3 meet at most five adjacencies. The total covered is at most
$$
       2m+2(E-D)+5\le 2E+7<2E+4s+5=2k+1 .
$$
For $s\ge2$, rows 1 and 2 meet at most three adjacencies and the two extra rows meet at most four more. This gives
$$
       2m+2(E-D)+7\le 2E+9<2E+4s+5=2k+1 .
$$
Some adjacency has both rows good, contradicting the first-layer test. This proves (A).
