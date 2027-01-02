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

Among the 630 records surviving pairwise compatibility, **203** stored triple moves are certified Pareto blockers for every strictly positive admissible weight vector. There are two exact proof forms:

- **165 uniform-sum cases:** dual certificates prove \(g_0\ge0\), \(g_1\ge0\), and \(g_0+g_1\ge\nu>0\) on the closed pairwise-feasible normalized weight polytope.
- **38 strict-interior cases:** dual certificates prove \(g_0,g_1\ge0\) on the closed polytope. A further exact dual proves that on the zero-sum face, the largest possible minimum machine weight is at most zero. An exact positive-weight witness proves the pairwise-feasible domain itself contains strictly positive weights. Thus no strictly positive admissible weight has zero total gain, so \(g_0+g_1>0\) for every admissible weight.

Both cases establish the full Pareto cone, and each rules out 4-stability for that record.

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

For the 165 uniform-sum cases, the report stores three exact rational dual decompositions:
\[
d^c=A^{\mathsf T}\mu_c+\nu_c\mathbf1+s_c,\qquad c\in\{0,1,0+1\},
\]
with \(\mu_c\le0\), \(s_c\ge0\), \(\nu_0,\nu_1\ge0\), and \(\nu_{0+1}>0\). Here \(A\lambda\le0\) are the pairwise ratio inequalities, so \(d^{c\mathsf T}\lambda\ge\nu_c\) on the closed normalized domain.

For each of the 38 strict-interior cases, the report stores two duals for \(d^0,d^1\), an exact zero-sum boundary weight, an exact strictly-positive feasible weight, and a Farkas dual for the auxiliary problem maximizing \(\delta\) subject to \(A\lambda\le0\), \(\mathbf1^{\mathsf T}\lambda=1\), \((d^0+d^1)^{\mathsf T}\lambda=0\), and \(0\le\delta\le\lambda_i\) for every machine. The dual proves \(\delta\le0\); together with \(\delta\ge0\), no strictly-positive point lies on the zero-sum face.

| Disposition | Records |
|---|---:|
| Excluded by empty pairwise ratio set | 1,523 |
| Excluded by contradictory pairwise cycle | 483 |
| Excluded by an exact stored-triple blocker | 203 |
| Not eliminated by these tests | 427 |

The remaining 427 are **not** certified stable; other triple- or four-machine moves may block them. The 2,209 exclusions are exact under the repository's at-most-four-machine stability definition. The full \`UNIV_3\` classifier/exporter semantics and global five-machine theorem remain open.

## Artifact identity and trust boundary

The source archive used for this audit has SHA-256:

\`92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f\`

The exact blocker report has SHA-256:

\`a53e192c2270393f0339dc7a58c05197c90419affb73b2cb0ac3504c8f0a259e\`

The joint pairwise-feasibility report has SHA-256:

\`f9b6336106eb954ee4c851cd5106d8673b81cb244c085e77448dd95457e9790a\`

A replay bundle containing the exact source archive and verifier scripts was run successfully without SciPy. It verifies the archive hash, all 2,636 resource-valid stored moves, the 1,523 empty-pair exclusions, the 483 contradictory-cycle exclusions, the 630 jointly feasible records, and all 203 exact Pareto-blocker certificates, including 38 strict-interior zero-face proofs.

**Repository limitation:** the compressed archive and replay package are not added by this documentation-only change. A fresh clone still needs the exact source archive before it can reproduce these counts. This audit also does not recover the original \`UNIV_3\` exporter or prove completeness of its search.


A strict-interior example is record \`idx=6840\`: the zero-sum face contains the boundary weight \(\lambda=(0,0,0,0,1)\), but the exact dual proves no zero-sum feasible weight can have all components positive. The pairwise-feasible domain contains the strictly positive witness \(\lambda=(1/5,1/5,1/5,1/5,1/5)\); hence the stored triple move has positive total gain at every strictly positive admissible weight.
