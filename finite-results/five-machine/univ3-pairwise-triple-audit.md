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

Among the 630 records surviving pairwise compatibility, **244 feasible three-machine moves** have exact Pareto-blocker certificates:

- **194 uniform-sum blockers:** 165 archived moves plus 29 alternative feasible moves. Exact duals prove g0 >= 0, g1 >= 0, and g0+g1 >= nu > 0 on the closed pairwise-feasible normalized weight polytope.
- **50 strict-interior blockers:** 38 archived moves plus 12 alternative feasible moves. Exact duals prove g0,g1 >= 0 on the closed polytope; a further Farkas dual proves that the zero-total-gain face contains no strictly positive admissible weight. Each certificate also includes a strictly-positive feasible weight witness.

The disposition is:

| Result | Records |
|---|---:|
| Pairwise empty-ratio exclusions | 1,523 |
| Contradictory pairwise-cycle exclusions | 483 |
| Jointly pairwise-feasible | 630 |
| Exact triple-move blockers | 244 |
| Not eliminated by these tests | 386 |
| Total | 2,636 |

Thus 2,250 / 2,636 = **85.36%** of the archive records are ruled out as 4-stable under the repository's at-most-four-machine coalition definition. The remaining 386 are not certified stable.

## Completed three-machine candidate screens

**Uniform-sum screen:** complete over its declared 427-record target. It processed 427/427 records and 332,285 distinct gain-pair candidates, finding 29 alternative uniform-sum blockers.

**Strict-interior screen:** complete over its declared 398-record target. It processed 398/398 records, tested 309,077 distinct gain-pair candidates, examined 23,609 exact zero-face candidates, and found 12 alternative strict-interior blockers. All 12 were independently replayed against the exact archived configurations, resource totals, coordinate duals, zero-face duals, and primal witnesses. No certificate-construction failures occurred.

The 12 alternative strict-interior record indices are: 51822, 7107, 23277, 32283, 34107, 37293, 37983, 39674, 39677, 51650, 51695, and 51703. Their complete rational certificates are in `univ3_strict_interior_twelve_verified.json`.

These screens exhaust only the declared three-machine candidate spaces and the two specified certificate forms. They do not cover four-machine moves. A record with no found move is not thereby stable. The original UNIV_3 exporter/classifier semantics and exporter search completeness remain unresolved; no full five-machine theorem closure is claimed.

## Exact replay and artifacts

The combined verifier uses Python standard-library `Fraction` arithmetic only; it does not use SciPy or an optimization solver. It checks all 2,636 archived moves, resource preservation, pairwise exclusions, and every one of the 244 blocker certificates.

- Source archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`
- Combined report SHA-256: `161cf6f4fb7e96b2d86a7384d8eaf06c743ac0f09d6f832d2d99e96c3f68a32d`
- Standard-library replay script SHA-256: `3e4d87274136739d876eb3a3f1e2d73c9533a9f8651c6891d726a77c09d4074a`
- Strict-interior search checkpoint SHA-256: `414c43766f8112c79c5091dbb85af5999f3976856532434668928fa8292625ea`
- Independent 12-alternative strict-interior report SHA-256: `04513e346f1f49e7be18800511478a5b0d030b394f969403b4299b484f4a732c`
- Replay bundle SHA-256: `a2e5738a24736e5c163896b34fb7a2990b6c36472ef1f65ebbefad941c45b145`

The search script uses SciPy only to propose candidate duals. The exact acceptance replay is rational and solver-independent.


## Four-machine follow-on screen (bounded certificate class)

A separate exact vertex screen enumerated all resource-preserving four-machine replacements on the 386 records not eliminated by the triple audit:
- 386/386 records processed;
- 2,275,524 distinct four-machine gain-pair vectors tested;
- 48,533 candidates had both coordinate gains nonnegative on the full closed pairwise-feasible weight polytope;
- none had a strictly positive lower bound for total gain;
- all 48,533 zero-total-minimum faces admitted a strictly-positive feasible weight (the first 1,539 were independently checked by rational vertex enumeration; the remaining 46,994 by the search vertex-face criterion);
- no boundary-only zero face, no four-machine blocker of either universal-domain certificate form, and no certificate failures.

This is **not** a complete test for a four-machine move that blocks only on a proper subregion or at a particular admissible weight vector. It tests the same strong uniform-domain certificate forms used in the triple audit. The result therefore gives no theorem-level stability conclusion for the 386 records. The original exporter/classifier semantics remain unresolved.

- Four-machine report SHA-256: `b06f360550720675999f6eb437b35d8d4bd9b9135da97058d67a878785ae17a`
- Four-machine script SHA-256: `2e71d632df41e02be2a68826ac733146eaf04392af9652d8b2de6a0d05078d01`
- Independent first-51 exact recheck script SHA-256: `ca00bbe6be14daba4b56e26df4d6c454f094c31a94e7696bffca8ab561ebc7e1`
- Updated replay bundle SHA-256: `7e381a8e0b8b96c9eea2be12e18aba84a678eca56513975e20ac64f5db666511`
