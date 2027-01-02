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


## Existential four-machine search

A separate existential search tested whether a four-machine move blocks at **some** strictly-positive admissible weight. For each resource-preserving move, it applies the exact necessary filter
- max_P g0 >= 0;
- max_P g1 >= 0;
- max_P (g0+g1) > 0,
where maxima are over the vertices of the closed pairwise-feasible weight polytope P.

The search processed all 386 records remaining after the 244 triple blockers and enumerated **1,216,948 distinct four-machine gain-pair vectors**. Exactly **179 records** had a candidate pass the filter; each produced an exact rational positive-weight witness. There were zero rationalization abstentions. The solver-independent replay checked all 179 against the archive, resource preservation, strict positivity and normalization of weights, all ten exact pairwise allowed-ratio intervals including open/closed endpoints, and both weighted gains. All 179 passed.

## Exact finite-model stability result for 207 records

The remaining **207 records** were independently replayed over every resource-preserving move on coalitions of sizes 2, 3, and 4. The explicit model is S={(r,s): 0<=r<=s<=5}, H=(0,0,3,4,6,7), with both coordinate resource sums conserved.

For each record, the replay constructs the exact pairwise-feasible weight polytope, verifies a strictly-positive weight in the true allowed-ratio intervals, and enumerates every ordered replacement tuple for every coalition of sizes 2, 3, and 4. Across the 207 records it checks **1,141,618 distinct gain-pair vectors**. For each move it computes exact maxima of g0, g1, and g0+g1 over the pairwise-feasible polytope. No move satisfies the necessary condition max(g0)>=0, max(g1)>=0, max(g0+g1)>0.

Thus, within this explicit finite model, these 207 configurations are **4-stable for every positive weight in their pairwise-feasible domain**. A separate exact open/closed endpoint replay checked all 207 positive-domain witnesses and passed. A separate existential triple screen on these 207 records checked 141,320 distinct triple gain-pair vectors and found zero candidates passing the necessary condition.

## Current partition of the 2,636-record archive

| Disposition | Records |
|---|---:|
| Excluded by pairwise constraints (empty pair interval or contradictory cycle) | 2,006 |
| Exact triple-move blockers (uniform-sum or strict-interior) | 244 |
| Exact four-machine blocker at a particular admissible positive weight | 179 |
| Exact 4-stable configurations for every admissible positive weight in the finite model | 207 |
| Total | 2,636 |

This is a finite-model result, not yet a resolution of the intended theorem. The original UNIV_3 exporter/classifier semantics and exact theorem hypotheses remain unrecovered. In particular, if the theorem is specifically about configurations admitting two opposing triple moves, the 207 stable configurations must still be checked against that additional hypothesis before they can be called counterexamples to that theorem. The 179 four-machine witnesses show instability at their stated weights, not at every admissible weight.

### Existential-search and stable-replay identities

- Four-machine existential search report SHA-256: `565243e86373efbe8bffee3185ed7277c8e3445d8e19309856e75e0c6c15c8e2`
- Four-machine existential search script SHA-256: `f9f04da2edf6ca42d544d9a6ea0519f54dd245f5fc80f28f92e7150bfebde298`
- Exact replay of 179 four-machine witnesses SHA-256: `0fd2243be8dc56100d4d86a2e6f97677615883858dd0fd9f71104eb1f3c2c097`
- Triple existential screen report SHA-256: `fa08c50ea75ea07a7f28f3b04d405dea26c3cf99cd8e7ff187a57ca9861339b0`
- Exact 207-record stability replay SHA-256: `3fde5262f58c64eec186dfbaf4b6939c300c9797b1e834b0e409c34e75d67855`
- Positive-domain replay SHA-256: `185eae426f476aecc2649a3d5a01453d138cad412c113f65f0821199b5554901`
- Updated replay bundle SHA-256: `82d98eb13f6fb0a7d57b3064de6c93642ed5379770a6af34384e278506fd7600`
