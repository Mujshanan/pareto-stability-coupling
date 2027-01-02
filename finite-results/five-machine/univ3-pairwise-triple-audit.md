# UNIV_3: exact pairwise and stored-triple audit

**Date:** 1 January 2027  
**Scope:** bounded audit of the 2,636 five-machine archive records tagged \`UNIV_3\`; not a proof of the complete five-machine theorem.

## Model-level premise

The repository model defines 4-stability by forbidding Pareto-positive, resource-preserving reallocations on coalitions of at most four machines. Therefore every feasible two-machine or three-machine move is a necessary stability test.

For a two-machine move on \(i,j\), write the coordinate payoff changes as \((a,c)\) on \(i\) and \((b,d)\) on \(j\). With \(q=\lambda_i/\lambda_j>0\), the move blocks exactly when
\[
aq+b\ge0,\qquad cq+d\ge0,\qquad (a+c)q+(b+d)>0.
\]
All interval endpoints and all subsequent compatibility products were evaluated with exact rational arithmetic.

## Pairwise ratio audit

For each of the 2,636 \`UNIV_3\` records, all resource-preserving moves on each of the ten labelled machine pairs were enumerated.

| Result | Records |
|---|---:|
| At least one pair has no admissible positive weight ratio | 1,523 |
| Every pair is individually feasible, but an exact multiplicative cycle is contradictory | 483 |
| All ten pairwise ratio constraints are jointly feasible | 630 |
| **Total** | **2,636** |

A contradictory-cycle example is record \`idx=672\`. Its pairwise constraints imply
\[
\lambda_4\le\lambda_2,\qquad
\lambda_3\le\lambda_4,\qquad
\lambda_2\le\tfrac12\lambda_3.
\]
The directed cycle \(2\to4\to3\to2\) has multiplier product \(1/2\), impossible for positive weights.

## Stored three-machine moves

All 2,636 stored \`Q,y\` entries were checked to have three distinct valid machine indices, valid replacement states, a nonidentity move, and exact preservation of both aggregate resource totals.

Among the 630 records surviving pairwise compatibility, 165 stored triple moves have exact rational dual certificates proving that their weighted gain is nonnegative in both coordinates throughout the closure of the pairwise-feasible normalized weight polytope, with one coordinate uniformly positive. The closure contains every strictly positive admissible weight vector, so each certificate rules out 4-stability for that record.

For record \`idx=961\`:
- support: \(Q=(2,3,4)\);
- old states: \(((0,5),(0,5),(2,2))\);
- new states: \(((0,4),(0,4),(2,4))\);
- both resource totals remain \((2,12)\);
- gain vectors:
  \[
  d^0=(0,0,0,0,0),\qquad d^1=(0,0,-1,-1,3).
  \]
The pairwise constraints force \(\lambda_2=\lambda_3=\lambda_4\), and \(\lambda_0,\lambda_1\le\lambda_4\). Under \(\sum_i\lambda_i=1\), \(\lambda_4\ge1/5\), so this move has weighted gain
\[
(0,-\lambda_2-\lambda_3+3\lambda_4)=(0,\lambda_4)\succeq(0,1/5).
\]

The report stores, for each of the 165 records, three exact rational dual decompositions for d⁰, d¹, and d⁰+d¹. They satisfy
\[
d=A^{\mathsf T}\mu+\nu\mathbf1+s,\qquad
\mu\le0,\quad \nu\ge0,\quad s\ge0.
\]
The exact checks require ν₀≥0, ν₁≥0, and ν₀₊₁>0, so the move satisfies the full Pareto cone—not merely one positive coordinate.
where \(A\lambda\le0\) are the pairwise ratio inequalities. This gives \(d^{\mathsf T}\lambda\ge\nu\) on the entire normalized domain.

| Disposition | Records |
|---|---:|
| Excluded by empty pairwise ratio set | 1,523 |
| Excluded by contradictory pairwise cycle | 483 |
| Excluded by an exact stored-triple blocker | 165 |
| Not eliminated by these tests | 465 |

The last 465 are **not** certified stable; other triple- or four-machine moves may block them. The 2,171 exclusions are exact under the repository's at-most-four-machine stability definition. The full \`UNIV_3\` classifier/exporter semantics and global five-machine theorem remain open.

## Artifact identity and trust boundary

The source archive used for this audit has SHA-256:

\`92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f\`

The exact blocker report has SHA-256:

\`5783757068a76ea324f3d68beb05574953405057e67ea5585dd0f5a87a611a7f\`

The joint pairwise-feasibility report has SHA-256:

\`f9b6336106eb954ee4c851cd5106d8673b81cb244c085e77448dd95457e9790a\`

A replay bundle containing the exact source archive and verifier scripts was run successfully without SciPy. It verifies the archive hash, all 2,636 resource-valid stored moves, the 1,523 empty-pair exclusions, the 483 contradictory-cycle exclusions, the 630 jointly feasible records, and all 165 exact dual certificates.

**Repository limitation:** the compressed archive and replay package are not added by this documentation-only change. A fresh clone still needs the exact source archive before it can reproduce these counts. This audit also does not recover the original \`UNIV_3\` exporter or prove completeness of its search.
