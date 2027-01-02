# UNIV_3: exact pairwise and triple-move audit

**Date:** 2 January 2027  
**Scope:** bounded audit of the 2,636 five-machine archive records tagged UNIV_3. This is not a proof of the complete five-machine theorem.

## Model and stability test

The repository model defines 4-stability by forbidding Pareto-positive, resource-preserving reallocations on coalitions of at most four machines. A move with weighted gains g0 and g1 blocks exactly when g0 >= 0, g1 >= 0, and g0+g1 > 0.

For a two-machine move on i,j, write the coordinate payoff changes as (a,c) on i and (b,d) on j. With q=lambda_i/lambda_j > 0, the move blocks exactly when
- a q + b >= 0,
- c q + d >= 0,
- (a+c)q + (b+d) > 0.

All interval endpoints, multiplicative-cycle products, and certificate identities below are checked with exact rational arithmetic.

## Pairwise ratio audit

For each of the 2,636 UNIV_3 records, every resource-preserving move on each of the ten labelled machine pairs was enumerated.

| Result | Records |
|---|---:|
| At least one pair has no admissible positive weight ratio | 1,523 |
| Every pair is individually feasible, but an exact multiplicative cycle is contradictory | 483 |
| All ten pairwise ratio constraints are jointly feasible | 630 |
| Total | 2,636 |

A contradictory-cycle example is record idx=672. Its pairwise constraints imply lambda_4 <= lambda_2, lambda_3 <= lambda_4, and lambda_2 <= (1/2)lambda_3. The directed cycle 2 -> 4 -> 3 -> 2 has product 1/2, impossible for positive weights.

## Triple-move blockers

Among the 630 records surviving pairwise compatibility, **221 feasible three-machine moves** have exact Pareto-blocker certificates:

- **165 uniform-sum blockers using the archived move:** exact duals prove g0 >= 0, g1 >= 0, and g0+g1 >= nu > 0 on the closed pairwise-feasible normalized weight polytope.
- **38 strict-interior blockers using the archived move:** exact duals prove g0,g1 >= 0 on the closed polytope. A further Farkas dual proves that the zero-total-gain face has no strictly positive admissible weight. An exact positive weight witness proves the pairwise-feasible domain itself has strictly positive points.
- **18 additional uniform-sum blockers using alternative feasible moves:** these moves differ from the archived Q,y candidate. Each has exact rational lower bounds (nu0,nu1,nuSum) with nu0 >= 0, nu1 >= 0, and nuSum > 0.

Thus 183 uniform-sum certificates plus 38 strict-interior certificates give 221 exact triple-move blockers.

The 18 alternative moves are:

| Record | Support | Replacement states | Resource totals | Lower bounds (g0,g1,g0+g1) |
|---|---|---|---|---|
| 997 | (2,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (1/4,0,1/4) |
| 3867 | (2,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (1/4,0,1/4) |
| 5613 | (2,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |
| 5976 | (2,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (3/13,0,3/13) |
| 37668 | (0,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (3/14,0,3/14) |
| 37292 | (1,2,3) | ((0,3),(5,5),(5,5)) | (10,13) | (1/9,0,1/9) |
| 33792 | (1,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (3/14,0,3/14) |
| 37289 | (1,3,4) | ((0,3),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |
| 6792 | (1,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (3/13,0,3/13) |
| 32976 | (2,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (3/14,0,3/14) |
| 32279 | (1,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |
| 32282 | (1,2,3) | ((0,2),(5,5),(5,5)) | (10,12) | (1/9,0,1/9) |
| 39672 | (0,1,2) | ((0,4),(0,2),(5,5)) | (5,11) | (3/14,0,3/14) |
| 33627 | (2,3,4) | ((0,3),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |
| 22962 | (1,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (3/13,0,3/13) |
| 37209 | (1,3,4) | ((0,3),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |
| 7105 | (1,2,3) | ((0,4),(0,2),(5,5)) | (5,11) | (3/13,0,3/13) |
| 37981 | (0,2,3) | ((0,4),(0,2),(5,5)) | (5,11) | (3/14,0,3/14) |

For example, record idx=997 has archived machine states ((0,0),(0,0),(0,5),(1,2),(4,4)). Its alternative replacement on machines (2,3,4) preserves both resource totals (5,11). The gain vectors are d0=(0,0,0,0,1) and d1=(0,0,-1,0,1), with exact lower bounds (1/4,0,1/4) across the entire closed pairwise-feasible weight domain.

## Current disposition

| Disposition | Records |
|---|---:|
| Excluded by empty pairwise ratio set | 1,523 |
| Excluded by contradictory pairwise cycle | 483 |
| Excluded by an exact three-machine blocker | 221 |
| Not eliminated by these tests | 409 |
| Total | 2,636 |

Therefore 2,227 / 2,636 = 84.48% of the archived records are ruled out as 4-stable under the repository's at-most-four-machine coalition definition. The remaining **409 are not certified stable**; other triple- or four-machine moves may block them.

## Follow-on exact all-triple search

A separate checkpointed vertex-screen search has processed 300 of the original 427 pairwise-feasible records that were not eliminated by the first 203 certificates. It tested 196,644 unique gain-pair candidates and found 18 alternative uniform-sum blockers, all independently replayed. The screen remains incomplete, currently detects the uniform-sum proof form only, and does not constitute full three-machine or any four-machine coverage. No-finding records are not stability certificates.

## Replay and artifact identity

The combined replay is standard-library only; it uses Fraction arithmetic and no SciPy or optimization solver. It passed:
- all 2,636 archive records and stored move validity/resource checks;
- 1,523 empty-pair exclusions;
- 483 exact contradictory-cycle exclusions;
- 630 jointly pairwise-feasible records;
- 183 uniform-sum dual certificates;
- 38 strict-interior zero-face certificates.

Source archive SHA-256:
92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f

Combined report SHA-256:
10bddea2a44b7976ab957edaa890e7e0b5741c77ad8759c54752d71019d0c840

Combined replay SHA-256:
83f04a1bbfd67eddb7f6b56e76ca9d7f5b95bbc6e98347b3b8491cd47f207e00

Replay bundle SHA-256:
dab8b158e7e3988f136240726b865d493cc146d0d52bbd8b764f891fac66e4c2

The exact archive and replay bundle are not included in this documentation-only PR. A fresh clone needs the archive before it can reproduce the counts. The original UNIV_3 classifier/exporter semantics and search completeness remain unresolved. No full theorem closure is claimed.
