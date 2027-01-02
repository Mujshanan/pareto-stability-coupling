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

The accompanying standard-library script enumerates all 15 four-machine coalitions and every replacement tuple from the 21-state set, retaining exactly those that preserve both resource totals. It verifies:

- the two disjoint triple moves and their exact gain vectors;
- the explicit four-machine blocker;
- 16,651 legal four-machine replacement tuples in total;
- 3,724 Pareto-positive four-machine replacement tuples.

The per-coalition counts are printed by the script. This is a finite check of this one configuration, not an exhaustive classification of all six-machine configurations or all positive weights.

Run:
\[
\texttt{python3 verification/fixed\_h\_disjoint\_pair\_example.py}
\]

**Conclusion:** the example confirms that disjoint opposing triple improvements can occur under the fixed payoff, but this particular instance is blocked by a four-machine reallocation. It therefore supports the need to test the four-machine blocking condition; it does not refute the disjoint-triple stability implication.
