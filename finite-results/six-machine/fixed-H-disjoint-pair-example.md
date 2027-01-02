# Fixed-payoff disjoint opposing-pair example

**Model:** \(S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\}\), fixed payoff
\[
H=(0,0,3,4,6,7).
\]
**Status:** exact example replay PASS; it is not a 4-stable counterexample and does not prove the universal six-machine theorem.

## Configuration and weights

\[
C=((1,5),(1,5),(0,3),(3,5),(0,3),(5,5)),
\qquad
\lambda=(3,4,3,2,1,4).
\]
All six states are admissible and all weights are strictly positive.

## Disjoint opposing triple moves

For \(A=\{0,1,3\}\), the replacement is
\[
((1,5),(1,5),(3,5))
\longrightarrow
((0,5),(5,5),(0,5)).
\]
The old and new first-coordinate sums are both \(5\), and the second-coordinate sums are both \(15\). Since \(H(0)=H(1)=0\), \(H(3)=4\), and \(H(5)=7\), the weighted gain is
\[
G_A^0
=3(0-0)+4(7-0)+2(0-4)=20,
\qquad
G_A^1=0.
\]

For the complementary triple \(B=\{2,4,5\}\), take
\[
((0,3),(0,3),(5,5))
\longrightarrow
((0,4),(0,2),(5,5)).
\]
The first-coordinate sum remains \(5\), and the second-coordinate sum remains \(11\). The gain is
\[
G_B^0=0,
\qquad
G_B^1=3(6-4)+1(3-4)+4(7-7)=5.
\]
Thus the configuration has disjoint complementary triple moves with gains \((20,0)\) and \((0,5)\), using the same positive weight vector.

## Full triple-candidate enumeration

For each of the 20 triples \(T\), the replay enumerates every replacement tuple in \(S^3\) preserving both resource totals. The table reports the number of legal replacement tuples, the number with \(G_T^0>0\), the number with \(G_T^1>0\), and the separate coordinate maxima.

| Triple | Legal moves | \(G^0>0\) | \(G^1>0\) | max \(G^0\) | max \(G^1\) |
|---|---:|---:|---:|---:|---:|
| 012 | 36 | 18 | 18 | 12 | 3 |
| 013 | 21 | 20 | 0 | 20 | 0 |
| 014 | 36 | 18 | 0 | 12 | 0 |
| 015 | 27 | 22 | 0 | 12 | 0 |
| 023 | 87 | 69 | 59 | 10 | 4 |
| 024 | 45 | 0 | 12 | 0 | 5 |
| 025 | 123 | 26 | 63 | 5 | 3 |
| 034 | 87 | 46 | 0 | 10 | 0 |
| 035 | 25 | 14 | 0 | 10 | 0 |
| 045 | 123 | 10 | 0 | 5 | 0 |
| 123 | 87 | 69 | 59 | 16 | 4 |
| 124 | 45 | 0 | 12 | 0 | 5 |
| 125 | 123 | 42 | 63 | 8 | 2 |
| 134 | 87 | 46 | 0 | 16 | 0 |
| 135 | 25 | 19 | 0 | 16 | 0 |
| 145 | 123 | 16 | 0 | 8 | 0 |
| 234 | 135 | 40 | 73 | 4 | 6 |
| 235 | 111 | 18 | 75 | 6 | 4 |
| 245 | 210 | 0 | 55 | 0 | 5 |
| 345 | 111 | 0 | 0 | 0 | 0 |
| **Total** | **1,667** |  |  |  |  |

Among the 10 unordered partitions into complementary triples, exactly nine admit at least one orientation with a positive \(G_A^0\) move on \(A\) and a positive \(G_B^1\) move on \(B\). The table lists all qualifying **oriented** pairs:

| \(A\) (positive \(G^0\)) | \(B\) (positive \(G^1\)) | # \(G_A^0>0\) moves | # \(G_B^1>0\) moves | max \(G_A^0\) | max \(G_B^1\) |
|---|---|---:|---:|---:|---:|
| 013 | 245 | 20 | 55 | 20 | 5 |
| 014 | 235 | 18 | 75 | 12 | 4 |
| 015 | 234 | 22 | 73 | 12 | 6 |
| 145 | 023 | 16 | 59 | 8 | 4 |
| 135 | 024 | 19 | 12 | 16 | 5 |
| 134 | 025 | 46 | 63 | 16 | 3 |
| 034 | 125 | 46 | 63 | 10 | 2 |
| 035 | 124 | 14 | 12 | 10 | 5 |
| 045 | 123 | 10 | 59 | 5 | 4 |

The only unordered partition with no opposing orientation is \(012\mid345\). The counts concern distinct replacement tuples, not distinct gain vectors. The coordinate maxima are separate maxima and need not be attained by the same move. The table is for this one configuration and this one weight vector only.

The counts concern distinct replacement tuples, not distinct gain vectors. The coordinate maxima are separate maxima and need not be attained by the same move. The table is for this one configuration and this one weight vector only.

## Exact four-machine blocker

The coalition \(\{0,1,2,4\}\) starts at
\[
((1,5),(1,5),(0,3),(0,3))
\]
and can move to
\[
((0,4),(0,4),(1,4),(1,4)).
\]
Both resource sums are preserved:
\[
1+1+0+0=0+0+1+1=2,
\qquad
5+5+3+3=4+4+4+4=16.
\]
The first-coordinate gain is zero because all involved first-coordinate values are 0 or 1 and \(H(0)=H(1)=0\). The second-coordinate gain is
\[
3(6-7)+4(6-7)+3(6-4)+1(6-4)
=-3-4+6+2=1.
\]
Therefore this is a Pareto-positive four-machine move with gain \((0,1)\). The configuration is **not 4-stable**.

## Exhaustive local replay

The accompanying standard-library script enumerates all 20 triples and both orientations of all 10 complementary partitions, then all 15 four-machine coalitions and every replacement tuple from the 21-state set, retaining exactly those that preserve both resource totals. It verifies:

- all 1,667 legal triple replacement tuples, the 20 triple sign counts, and the six opposing complementary partitions;
- the two displayed disjoint triple moves and their exact gain vectors;
- the explicit four-machine blocker;
- 16,651 legal four-machine replacement tuples in total;
- 3,724 Pareto-positive four-machine replacement tuples.

The complete four-machine enumeration by coalition is:

| Coalition | Legal moves | Pareto-positive |
|---|---:|---:|
| 0123 | 532 | 465 |
| 0124 | 346 | 87 |
| 0125 | 904 | 518 |
| 0134 | 532 | 87 |
| 0135 | 146 | 126 |
| 0145 | 904 | 34 |
| 0234 | 1,113 | 418 |
| 0235 | 1,076 | 521 |
| 0245 | 2,100 | 76 |
| 0345 | 1,076 | 47 |
| 1234 | 1,113 | 358 |
| 1235 | 1,076 | 639 |
| 1245 | 2,100 | 136 |
| 1345 | 1,076 | 79 |
| 2345 | 2,557 | 133 |
| **Total** | **16,651** | **3,724** |

Every four-machine coalition has at least one Pareto-positive replacement in this configuration; the minimum count is 34 for coalition 0145. This is stronger than the single explicit blocker needed to reject 4-stability here.

This is a finite check of this one configuration, not an exhaustive classification of all six-machine configurations or all positive weights.

Run:
\[
\texttt{python3 verification/fixed\_h\_disjoint\_pair\_example.py}
\]

**Conclusion:** the example confirms that disjoint opposing triple improvements can occur under the fixed payoff, but this particular instance is blocked by a four-machine reallocation. It therefore supports the need to test the four-machine blocking condition; it does not refute the disjoint-triple stability implication.
