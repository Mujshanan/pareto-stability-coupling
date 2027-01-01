# Separation Conjecture: exact six-machine statement

**Status:** the theorem statement is frozen; the unrestricted lower bound remains OPEN / ABSTAIN.

This note fixes the model, quantifiers, Pareto cone, and threshold target. It deliberately distinguishes the established upper witness and restricted core exclusions from the unresolved global lower bound.

## 1. State space and payoff family

There are exactly six labelled machines. Each machine has a state
\[
S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le 5\}.
\]
A configuration is
\[
x=(x_1,\ldots,x_6)\in S^6,
\qquad x_i=(r_i,s_i).
\]

For a parameter \(a>1\), the payoff profile is
\[
H_a=(H_a(0),\ldots,H_a(5))
=(0,a,a+1,a+3,a+6,a+10).
\]
Thus \(H_a\) is strictly increasing on the declared parameter domain.

Weights are arbitrary and strictly positive:
\[
\lambda=(\lambda_1,\ldots,\lambda_6)\in\mathbb R_{>0}^6.
\]
No equality, integrality, rationality, ordering, or bounded-ratio condition is imposed on the weights in the global conjecture.

## 2. Feasible coalition moves and gains

For a coalition \(Q\subseteq\{1,\ldots,6\}\), a replacement is a family
\(y=(y_i)_{i\in Q}\in S^Q\), where \(y_i=(r_i',s_i')\). It is resource-preserving from \(x\) when
\[
\sum_{i\in Q}r_i'=\sum_{i\in Q}r_i,
\qquad
\sum_{i\in Q}s_i'=\sum_{i\in Q}s_i.
\]
For coordinate \(c\in\{0,1\}\), write \(x_i^0=r_i\), \(x_i^1=s_i\), and similarly for \(y_i^c\). The weighted coordinate gain is
\[
G_c(Q;x,y,\lambda,a)
=\sum_{i\in Q}\lambda_i
  \bigl(H_a(y_i^c)-H_a(x_i^c)\bigr).
\]

The Pareto-positive cone is
\[
\mathcal P
=\{(g_0,g_1)\in\mathbb R^2:
      g_0\ge0,\ g_1\ge0,\ g_0+g_1>0\}.
\]
The strictness condition is important: a move with gains \((0,0)\) is not blocking.

## 3. Four-stability

A configuration \(x\) is **4-stable** at \((a,\lambda)\) when
\[
\forall Q\subseteq\{1,\ldots,6\},\ |Q|=4,\quad
\forall y\in S^Q,
\]
if \(y\) is resource-preserving from \(x\) on \(Q\), then
\[
\bigl(G_0(Q;x,y,\lambda,a),
      G_1(Q;x,y,\lambda,a)\bigr)\notin\mathcal P.
\]
The coalition has exactly four indices, but may leave any of them unchanged. Consequently every feasible move on a coalition of size at most four is included by extending it with unchanged machines.

## 4. Opposing disjoint triple pair

An **opposing pair** at \((x,\lambda,a)\) consists of a partition
\[
\{1,\ldots,6\}=A\sqcup B,
\qquad |A|=|B|=3,
\]
and two resource-preserving replacements \(y\in S^A\) and \(z\in S^B\), such that for two distinct coordinates \(c,d\in\{0,1\}\),
\[
G_c(A;x,y,\lambda,a)>0,
\qquad
G_d(B;x,z,\lambda,a)>0.
\]
The two moves are disjoint and are tested against the same initial configuration and the same weight vector. No sign requirement is imposed on the unused coordinate of either move. Either orientation \((c,d)=(0,1)\) or \((1,0)\) is allowed.

Define the parameter set
\[
\mathcal A
=\left\{a>1:
\begin{array}{l}
\exists x\in S^6,\ \exists\lambda\in\mathbb R_{>0}^6,\ x
\text{ is 4-stable at }(a,\lambda),\\
\text{and }(x,\lambda,a)\text{ admits an opposing pair}
\end{array}\right\}.
\]
Its critical value is the infimum
\[
a_{\mathrm{opp}}:=\inf\mathcal A,
\]
with \(\inf\varnothing:=+\infty\).

## 5. Global conjecture

**Separation Conjecture (corrected Pareto-cone form).**
\[
\boxed{\inf\mathcal A=\frac52.}
\]
Equivalently, the global lower-bound obligation is
\[
\mathcal A\cap(1,5/2)=\varnothing,
\]
while the upper-bound obligation is to exhibit opposing, 4-stable configurations for parameters arbitrarily close to \(5/2\) from above.

The infimum statement does not by itself decide whether \(5/2\in\mathcal A\). Endpoint non-attainment is a separate question and must not be silently folded into the infimum definition.

## 6. Established partial results

### 6.1 Exact upper witness

For
\[
C=((0,0),(1,1),(1,4),(2,5),(5,5),(5,5)),
\qquad
\lambda_i=\frac16,
\]
there are two disjoint resource-preserving triple moves:

- On indices \(A=(0,3,4)\):
  \[
  ((0,0),(2,5),(5,5))
  \longrightarrow
  ((1,1),(1,4),(5,5)).
  \]
  Both resource totals are \((7,10)\), and the first-coordinate weighted gain is \((a-1)/6\).

- On indices \(B=(1,2,5)\):
  \[
  ((1,1),(1,4),(5,5))
  \longrightarrow
  ((0,0),(2,5),(5,5)).
  \]
  Both resource totals are \((7,10)\), and the second-coordinate weighted gain is \((4-a)/6\).

Both gains are strictly positive for \(1<a<4\). An exact enumeration of every resource-preserving nonidentity replacement on all 15 four-machine coalitions for this fixed configuration and equal weights gives the 4-stable parameter interval
\[
(5/2,3).
\]
In particular, \((5/2,3)\subseteq\mathcal A\), which proves
\(a_{\mathrm{opp}}\le5/2\).

### 6.2 Arbitrary-weight exclusion on the 15 core types

For
\[
K_{pq}=((1,p),(1,q),(2,5)),
\qquad 1\le p\le q\le5,
\]
write the three core weights as \((x,y,z)>0\). Two pair swaps under 4-stability imply \(x\le z\) and \(y\le z\). The resource-preserving move
\[
((1,p),(1,q),(2,5))
\longrightarrow
((0,p),(0,q),(4,5))
\]
has weighted gain pair
\[
(5z-a(x+y),0).
\]
It follows that 4-stability requires \(5z\le a(x+y)\), which is impossible for \(a<5/2\), since \(x+y\le2z\). At \(a=5/2\), equality forces \(x=y=z\). Exact triple-replacement enumeration then shows that eight of the 15 core types have a Pareto-positive blocker at the endpoint; for each of the other seven, every resource-preserving triple replacement has zero maximal gain in both coordinates. Therefore none of these 15 types can support a strictly positive one-coordinate triple move in a 4-stable configuration for \(1<a\le5/2\).

This is an arbitrary-positive-weight result for the declared core family. It is not a classification of all six-machine configurations.

### 6.3 Two-core/filler theorem

A separate exact result treats the two cores
\[
K_3=((1,1),(1,3),(2,5)),
\qquad
K_4=((1,1),(1,4),(2,5)).
\]
Four explicit three-machine blocking redistributions per core, with an exact rational disjunctive/vertex check, exclude any positive core weights compatible with 4-stability for \(1<a\le5/2\). Since the moves act only on the core, arbitrary filler states do not affect this restricted exclusion. Together with the upper witness, the infimum is exactly \(5/2\) within the union of these two core/filler families.

## 7. What remains unproved

The missing implication is global: prove that every six-machine 4-stable configuration admitting an opposing pair is excluded for all \(1<a<5/2\), or find an exact counterexample. In particular:

1. The argument for the 15 \(K_{pq}\) cores does not prove that every possible opposing pair contains one of them.
2. The bounded integer-weight search over coordinates in \(\{1,\ldots,10\}\) does not cover arbitrary positive real or rational weight rays.
3. The previous chain-only equal-weight scan does not settle arbitrary weights. A pair swap can imply an ordering inequality such as \(\lambda_i\le\lambda_j\); it does not force equality.
4. The fixed-witness interval \((50/19,20/7)\) is an exact interval for one configuration and one non-equal weight vector. It is a witness interval, not a universal lower-bound proof.

**Current disposition:** the exact model and target statement are frozen. The upper bound and listed restricted core exclusions are established within their stated scopes. The unrestricted lower bound remains **OPEN / ABSTAIN**. No claim that the global conjecture is proved is made.

## 8. Relation to other claims

- The baseline finite theorem for \(H=(0,0,3,4,6,7)\) is a different payoff profile and is not changed by this conjecture.
- The exact 46-record counterexample audit for the alternative single-kink profile \(H=(0,3,4,6,9,13)\) is also a different family; it does not decide this \(H_a\) conjecture.
- The stronger single-reallocation Recovery Lemma is not the same proposition as the disjoint-triple opposing-pair conjecture.
- The old \(8/3\) threshold is withdrawn. The Pareto cone used here is \(\mathcal P\), not a total-gain-only stability condition.

## 9. Reproducibility record

The following exact standard-library scripts are included under `verification/separation/`:

- `core_triple_fourmove_exclusion.py`: checks all 81 disjunctive branch assignments for each of the two cores; 76 are infeasible and five are boundary-only, with no positive strictness margin.
- `equal_weight_cfg19_parametric.py`: enumerates all 25,873 feasible nonidentity four-machine replacements on the 15 four-machine coalitions and verifies the exact equal-weight stable interval ((5/2,3)).
- `verify_separation_witness.py`: checks the non-equal weight vector ((7,3,1,9,10,10)), all 9,613 feasible nonidentity four-machine replacements, and the exact fixed-witness interval ((50/19,20/7)). It verifies (a=53/20=2.65) as a strict sub-(8/3) opposing-pair witness.

The GitHub Actions workflow `.github/workflows/separation-exact-audits.yml` ran as [run #1](https://github.com/Mujshanan/pareto-stability-coupling/actions/runs/53200516531) and passed all three verifiers on Python 3.13. The run confirms these restricted exact results are reproducible from the repository.

**Verification boundary:** this CI run does not test arbitrary six-machine configurations with arbitrary positive real weights, and it does not prove (mathcal A\cap(1,5/2)=\varnothing). It verifies only the three scopes stated above. The global conjecture remains OPEN / ABSTAIN.

## 10. Partial exact product-cell cover at a = 5/2 (2027-01-01)

The exact local arrangement over all 1,771 unordered triple supports identifies 38 candidate supports (22 with locally stable positive coordinate-0 moves and 18 with locally stable positive coordinate-1 moves), yielding 396 ordered support-pair cases.

The currently saved product-cell triangulation shards cover 284 of those 396 indices in the non-contiguous ranges [0,1), [20,21), [36,37), [56,330), and [334,341). Across these shards, 241,153 rational product simplices were processed: 241,108 were assigned a uniform four-machine Pareto blocker and 45 remain unresolved. The unresolved simplex counts are pair 20: 6; pair 36: 14; pair 289: 5; pair 317: 10; pair 335: 10. Missing support-pair ranges are [1,20), [21,36), [37,56), [330,334), and [341,396).

The cover criterion is exact and affine: one move among all 15 four-machine coalitions must have both weighted gain coordinates nonnegative at every simplex vertex and strictly positive total gain at some vertex. This is a sufficient blocker criterion on the simplex relative interior. Unresolved means the search did not find one such uniform blocker; it is not a stable counterexample.

**Inventory audit:** all 69 listed shard files passed byte-size and SHA-256 checks. Their index ranges have no duplicates and cover exactly the declared 284 indices. Every shard's top-level counts satisfy product_simplices = blocked_simplices + unresolved_simplices; its per-pair rows reconcile to the same totals. The totals are 241,153 / 241,108 / 45, with unresolved counts 20:6, 36:14, 289:5, 317:10, 335:10.

**Important normalization correction (2027-01-01):** the current product-cell code normalizes the two triple weight vectors independently and concatenates them. This imposes equal total weight on the two disjoint triples. A general six-machine positive weight vector has an additional relative-mass parameter. Writing normalized triple weights as u and v and setting t = sum(lambda on A)/(sum(lambda on A)+sum(lambda on B)), the global projective weight vector is (t u, (1-t) v), with 0<t<1. The current product-cell triangulation omits t and therefore covers only the equal-mass slice t=1/2, not the full five-dimensional projective weight domain. The 241,108 covered simplices are not a global arbitrary-weight exclusion.

The successful blocker identity is also not stored per simplex in the current shard format; only aggregate covered counts are stored. The generator can recompute the decisions, but the saved JSON shards are not self-contained proof certificates. A certificate-producing revision should persist the selected coalition, replacement, and both gain vectors for every covered simplex, followed by an independent checker.

## 11. Complete local triple-support arrangement at a = 5/2 (2027-01-01)

A separate exact arrangement run covers **all 1,771 unordered triple supports** drawn from the 21-state space. For each support, it constructs the rational arrangement of all local coordinate-gain zero lines in the open positive three-weight simplex and represents every two-dimensional cell, one-dimensional cell, and zero-dimensional face by an exact rational point. Every resource-preserving triple replacement is classified by exact integer gain signs.

Corrected consolidated counts:

| Quantity | Exact count |
| --- | ---: |
| Triple supports in universe | 1,771 |
| Arrangement face representatives | 4,107,859 |
| Locally 3-stable representatives | 2,622 |
| Triple types with at least one locally stable weight face | 264 |
| Supports admitting a locally stable positive coordinate-0 move | 22 |
| Such coordinate-0 representatives | 508 |
| Supports admitting a locally stable positive coordinate-1 move | 18 |
| Such coordinate-1 representatives | 597 |
| Ordered coordinate-0 / coordinate-1 support pairs | 396 |

The arrangement partition manifest has 159 non-overlapping chunks covering the full half-open range [0,1771). Ten overlapping or auxiliary chunks were ignored. An earlier consolidation double-counted the overlap [1110,1115) by selecting both [1105,1115) and [1110,1120); the corrected total is 4,107,859, not 4,124,181. The corrected consolidated JSON has SHA-256 `19ce763abd0321d7e24b55119c2901c39f45b5f14c109f80b7dcfad2a5dfbe83`.

This closes the local support-classification obligation at the fixed parameter a=5/2: no other triple support can carry a locally 3-stable move with positive gain in the designated coordinate. It does not by itself close the six-machine problem, because mixed four-machine blockers couple weights across the two triples.

A representative-point screen pairs 508 coordinate-0 and 597 coordinate-1 rays, giving 303,276 representative pairs across the 396 support pairs. All are eliminated by nine necessary 2+2 coalition tests. This is a representative screen, not a continuous product-cell proof.

The 38-support product-cell cover in Section 10 is only partial and, as noted there, is additionally restricted to equal total weight on the two triples. The missing relative-mass parameter t and the 45 unresolved simplices must be handled before it can support an arbitrary-weight global lower bound. The raw 159 arrangement chunks, full generator, and per-simplex blocker certificates have not yet been imported into this repository branch; this documentation records their exact local audit and hash but is not a clean-clone replay package.

**Current conclusion:** the local triple-support reduction is complete at a=5/2. The global lower bound \(\mathcal A\cap(1,5/2)=\varnothing\) remains **OPEN / ABSTAIN**. The exact upper witness proves \(a_{\mathrm{opp}}\le5/2\), but no unrestricted proof of equality is claimed.

Detailed audit note: [opposing-pair local-arrangement audit](../finite-results/six-machine/opposing-pair-local-arrangement-audit-2027-01-01.md).
