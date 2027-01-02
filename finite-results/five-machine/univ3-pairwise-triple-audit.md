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

Among the 630 records surviving pairwise compatibility, **233 feasible three-machine moves** have exact Pareto-blocker certificates:

- **165 uniform-sum blockers using the archived move:** exact duals prove g0 >= 0, g1 >= 0, and g0+g1 >= nu > 0 on the closed pairwise-feasible normalized weight polytope.
- **38 archived strict-interior blockers:** exact duals prove g0,g1 >= 0 on the closed polytope and a Farkas dual proves the zero-total-gain face has no strictly positive admissible weight.
- **1 alternative strict-interior blocker:** record 51822 uses a different feasible triple move; its exact coordinate lower bounds are (0,0), the zero-sum face witness is lambda=(0,0,0,0,1), and a positive-domain witness is lambda=(1/6,1/6,1/6,1/6,1/3). The exact Farkas dual rules out a strictly-positive zero-sum weight.
- **29 additional uniform-sum blockers using alternative feasible moves:** these moves differ from the archived Q,y candidate. Each has exact rational lower bounds (nu0,nu1,nuSum) with nu0 >= 0, nu1 >= 0, and nuSum > 0.

Thus 194 uniform-sum certificates plus 39 strict-interior certificates give 233 exact triple-move blockers.

The 29 alternative moves are:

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
| 22146 | (2,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (3/13,0,3/13) |
| 20037 | (2,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (1/4,0,1/4) |
| 32118 | (1,3,4) | ((0,2),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |
| 6627 | (2,3,4) | ((0,3),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |
| 37008 | (1,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |
| 34105 | (1,2,3) | ((0,4),(0,2),(5,5)) | (5,11) | (3/14,0,3/14) |
| 23275 | (1,2,3) | ((0,4),(0,2),(5,5)) | (5,11) | (3/13,0,3/13) |
| 32199 | (1,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |
| 28737 | (2,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |
| 22797 | (2,3,4) | ((0,3),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |
| 21783 | (2,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |

For example, record idx=997 has archived machine states ((0,0),(0,0),(0,5),(1,2),(4,4)). Its alternative replacement on machines (2,3,4) preserves both resource totals (5,11). The gain vectors are d0=(0,0,0,0,1) and d1=(0,0,-1,0,1), with exact lower bounds (1/4,0,1/4) across the entire closed pairwise-feasible weight domain.

## Current disposition

| Disposition | Records |
|---|---:|
| Excluded by empty pairwise ratio set | 1,523 |
| Excluded by contradictory pairwise cycle | 483 |
| Excluded by an exact three-machine blocker | 233 |
| Not eliminated by these tests | 397 |
| Total | 2,636 |

Therefore 2,239 / 2,636 = 84.94% of the archived records are ruled out as 4-stable under the repository's at-most-four-machine coalition definition. The remaining **397 are not certified stable**; other triple- or four-machine moves may block them.

## Follow-on exact all-triple search

A separate checkpointed vertex-screen search has processed 427 of the original 427 pairwise-feasible records that were not eliminated by the first 203 certificates. It tested 332,285 unique gain-pair candidates and found 29 alternative uniform-sum blockers, all independently replayed. This uniform-sum screen is complete over its declared 427-record target and detects only the uniform-sum proof form. A separate strict-interior screen has processed 42/398 currently uneliminated records (9,587 gain pairs, 1,937 exact zero-face candidates) and found the one additional certificate above; that search is incomplete. Neither screen covers four-machine moves, and no-finding records are not stability certificates.

## Replay and artifact identity

The combined replay is standard-library only; it uses Fraction arithmetic and no SciPy or optimization solver. It passed:
- all 2,636 archive records and stored move validity/resource checks;
- 1,523 empty-pair exclusions;
- 483 exact contradictory-cycle exclusions;
- 630 jointly pairwise-feasible records;
- 194 uniform-sum dual certificates;
- 39 strict-interior zero-face certificates (38 archived moves plus the alternative move at idx=51822).

Source archive SHA-256:
92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f

Combined report SHA-256:
f65e33bf8891749cc572d746bccfc1a12a2e4e8570d469ca67f9b309a46833cf

Combined replay SHA-256:
4f80898912e9669c3d46b9980aba7a5e9e2c525e7f5cf15feeaf513add500455

Replay bundle SHA-256:
b308e9f66542d2b7c40a9972bae2a01517886fd14ac176396f20cc3186c0f2cc

The exact archive and replay bundle are not included in this documentation-only PR. A fresh clone needs the archive before it can reproduce the counts. The original UNIV_3 classifier/exporter semantics and search completeness remain unresolved. No full theorem closure is claimed.


The seven most recently verified alternatives complete the current set of 25:

| Record | Support | Replacement states | Resource totals | Lower bounds (g0,g1,g0+g1) |
|---|---|---|---|---|
| 22146 | (2,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (3/13,0,3/13) |
| 20037 | (2,3,4) | ((0,4),(0,2),(5,5)) | (5,11) | (1/4,0,1/4) |
| 32118 | (1,3,4) | ((0,2),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |
| 6627 | (2,3,4) | ((0,3),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |

Independent verification report `univ3_new_triple_blockers_twenty_five_verified.json` has SHA-256 `5cf5d5ef61cc3fda3e165d603ca509fcf763b49b6874dd075b15e72a941debf1`.


The three latest alternative moves were also independently replayed:

| Record | Support | Replacement states | Resource totals | Lower bounds (g0,g1,g0+g1) |
|---|---|---|---|---|
| 37008 | (1,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |
| 34105 | (1,2,3) | ((0,4),(0,2),(5,5)) | (5,11) | (3/14,0,3/14) |
| 23275 | (1,2,3) | ((0,4),(0,2),(5,5)) | (5,11) | (3/13,0,3/13) |


The latest three alternative moves complete the current set of 28:

| Record | Support | Replacement states | Resource totals | Lower bounds (g0,g1,g0+g1) |
|---|---|---|---|---|
| 32199 | (1,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |
| 28737 | (2,3,4) | ((0,2),(5,5),(5,5)) | (10,12) | (1/7,0,1/7) |
| 22797 | (2,3,4) | ((0,3),(5,5),(5,5)) | (10,13) | (1/7,0,1/7) |

Independent verification report `univ3_new_triple_blockers_twenty_nine_verified.json` has SHA-256 `55367ebd4167d40c53b8312d70219c6d9f5b8725b022ef38cd656a172a54b731`.


The final alternative move, record 21783, uses support (2,3,4) and replacement states ((0,2),(5,5),(5,5)); it preserves resource totals (10,12) and has exact lower bounds (1/7,0,1/7) on (g0,g1,g0+g1).


## Strict-interior alternative triple blocker

Record **51822** is a further exact blocker beyond the 38 archived strict-interior certificates. Its support is (0,1,3), old states ((2,2),(3,5),(4,5)), replacement states ((2,4),(3,4),(4,4)), and preserved resource totals (9,12). The two coordinate gain vectors have exact lower bounds (0,0) on the closed pairwise-feasible domain. The zero-total-gain face has boundary witness lambda=(0,0,0,0,1), while the pairwise domain has a strictly positive witness lambda=(1/6,1/6,1/6,1/6,1/3). The exact Farkas dual proves that the zero-total-gain face admits no strictly-positive weight vector, so total gain is strictly positive on the required positive domain.

The strict-interior alternative search is partial: 42/398 records processed, 9,587 candidate gain pairs tested, 1,937 exact zero-face candidates checked, one strict-interior blocker certified. The 356 unprocessed records and all cases with no found move remain unresolved under this screen. The uniform-sum screen is separately complete on its 427-record target.


Strict-interior alternative search artifacts: checkpoint SHA-256 `1286681257f933e5864e2bc815d23b041e6be9a5a2c5091797d5af03e8ccc51f`; search script SHA-256 `128640d6c690b43506218d70863debc9ea3ca1b27a866cbc0c1ff895a7a325b9`. The combined standard-library replay remains the acceptance check; the search script uses SciPy only to propose candidate duals.
