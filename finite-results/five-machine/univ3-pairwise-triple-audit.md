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

A separate existential search tested whether a four-machine move blocks at **some** strictly-positive admissible weight. For each resource-preserving move, it applies the exact necessary filter:
- max_P g0 >= 0;
- max_P g1 >= 0;
- max_P (g0+g1) > 0,
where maxima are over the vertices of the closed pairwise-feasible weight polytope P.

The search processed all 386 records remaining after the 244 triple blockers and enumerated **1,216,948 distinct four-machine gain-pair vectors**. Exactly **179 records** had a candidate pass the filter; each produced an exact rational positive-weight witness. There were zero rationalization abstentions. A solver-independent replay checked all 179 against the archive, resource preservation, strict positivity and normalization of weights, all ten exact pairwise allowed-ratio intervals including open/closed endpoints, and both weighted gains. All 179 passed.

## Same-weight opposing triple moves

For the reconstructed hypothesis, two distinct resource-preserving triple moves must exist at the **same** strictly-positive admissible weight: one has positive weighted gain in coordinate 0, the other in coordinate 1.

The exact triple-move screen on the 179 four-machine-blocked records found:
- 41 records with a coordinate-0-positive triple move somewhere in P and a coordinate-1-positive triple move somewhere in P;
- **30 records** with a common positive weight where both moves are strictly positive;
- **11 records** where both move families exist separately but no common positive weight exists;
- 138 records with no positive triple move in either coordinate anywhere in P.

For each of the 30 common-weight cases, an exact four-machine blocker was found at that **same weight**. A solver-independent replay checks both triple moves, their strict positive gains, the four-machine move, resource preservation, all ten exact pairwise ratio intervals, and the four-machine weighted gains. All 30 passed.

The 11 remaining records have 3,412 possible cross-coordinate triple-move pairs. Each pair is excluded by an exact rational LP-dual certificate proving that the maximum common positive margin is at most zero. A separate standard-library replay checked all 3,412 dual identities; zero abstentions.

The remaining **207 records** were independently replayed over every resource-preserving move on coalitions of sizes 2, 3, and 4. The explicit model is S={(r,s): 0<=r<=s<=5}, H=(0,0,3,4,6,7), with both coordinate resource sums conserved. Across these 207 records the replay checks **1,141,618 distinct gain-pair vectors**. No move satisfies the necessary condition max(g0)>=0, max(g1)>=0, max(g0+g1)>0. All 207 have a strictly-positive pairwise-domain witness satisfying the true open/closed ratio intervals. They are 4-stable for every positive weight in their pairwise-feasible domain and have no positive triple move in either coordinate anywhere in P.

## Finite-archive implication and partition

The exact archive partition is:

| Disposition | Records |
|---|---:|
| Excluded by pairwise constraints (empty pair interval or contradictory cycle) | 2,006 |
| Exact triple-move blockers (uniform-sum or strict-interior) | 244 |
| Four-machine blocker at some admissible positive weight | 179 |
| 4-stable for every pairwise-feasible positive weight, with no positive triple move in either coordinate | 207 |
| Total | 2,636 |

Therefore, for all 2,636 archived records under the explicit finite model, **no record is both 4-stable and admits same-weight opposing triple moves**:
- records in the first 2,006 are not pairwise stable;
- records in the next 244 have an exact triple blocker;
- among the next 179, every record with same-weight opposing triple moves (30 cases) has a four-machine blocker at that same weight, while the other 149 have no such opposing pair;
- the final 207 are 4-stable but have no positive triple move in either coordinate anywhere in the pairwise-feasible domain.

This verifies the reconstructed implication for the archived finite model. It does not yet prove the intended global theorem: the original UNIV_3 exporter/classifier source and completeness remain unrecovered, and the exact theorem hypothesis must be confirmed against that source.

### Opposing-triple proof artifact identities

- 179-record exact triple-coordinate candidate screen SHA-256: `12d3e3a6ca526c334ded256e5f67cc187e4308478f879c1b2cebec6b1002ed5f`
- 207-record exact triple-coordinate candidate screen SHA-256: `5d24f5374f18236ff935455aa3039c2fbfe6955958f2ccc8a34da1f53b218374`
- 30 same-weight opposing-triple / four-blocker replay SHA-256: `ae1578138a66d3513b5a7e9fa0e5ce5f2ac27fb29cf72b6956c28ea1d413f336`
- 3,412 dual-certificate replay SHA-256: `8650c226436059cf0207d78e307436902f3232d34f1d514be7ae18f089daab85`
- Combined finite-archive theorem-result JSON SHA-256: `c1aae4d1fc342ecec468891fb441857743d55e06d6d7abe2cd6dcb733f17bbad`
- Updated replay bundle SHA-256: `a3836fdef93b651ecdbb73fe5bf732b951bc1a234e100533e45c1ab46402a283`


## Exact uniform blocker on the 30 selected opposing-pair cells

A separate standard-library exact vertex replay constructs, for each of the 30 stored opposing-pair witnesses, the closed pairwise-feasible weight polytope intersected with the two nonnegative triple-gain halfspaces. It enumerates every vertex of that cell and finds a three-machine Pareto blocker that is one of the two selected opposing triple moves themselves. The blocker has both coordinate gains nonnegative at every cell vertex and total gain nonnegative at every vertex, with strictly positive total gain at at least one vertex. Since the averaged-vertex point is strictly positive and lies in the relative interior, the selected move is Pareto-positive throughout the strictly-positive opposing cell.

This strengthens the 30 witness checks to a full-cell statement for those **30 selected pairs only**. It does not cover the other candidate pairs in the same 30 configurations. Across the 41 configurations with both coordinate-move candidate families, there are 37,421 A×B candidate-pair combinations in total; the 3,412 dual certificates exhaust the 11 configurations with no common-positive pair, while the remaining 34,009 combinations in the 30 configurations have not been exhaustively covered.

- Exact selected-cell replay script SHA-256: `e7cc1c2efac9e1a6f5fd5531d79a20663c5cedfa00adac98f35242f651d62dd4`
- Exact selected-cell report SHA-256: `658b79aa3634aaa655c5866ce78e59fd2a6387c52246737ecd20b739757f572b`
- Portable bundle SHA-256: `28b64e9102f77fcfb38aab79238c1c55a479f933757521229364d56f847d6b81`


## Exact reduction of remaining opposing-pair candidates

Across the 41 records whose candidate lists contain both coordinate-move families, the 37,421 raw A×B move pairs depend only on the two coordinate gain vectors. Deduplicating those vectors reduces the search to **1,450 distinct pairwise-feasibility cells**. An exact standard-library replay verifies a strictly-positive normalized rational weight satisfying all ten true open/closed pairwise ratio intervals and both strict triple-gain inequalities for **1,314 cells**.

The remaining 136 cells do not yet have an exact classification. The existing 3,412 dual certificates cover 88 distinct cells from the 11 records with no common-positive pair; the other 48 cells still need exact Farkas certificates or positive witnesses. The numerical LP candidate screen is not treated as a proof for those 48.

- Candidate reduction JSON SHA-256: `1ff26b2b8e820ddb65ad9d6462cf989aee5d9f0ecc828255c9a097e5f074a9eb`
- Exact 1,314-cell positive-witness replay script SHA-256: `19b18c6c9ec809d031a0a58c56f4049799e80ce4aa958415c29162a63a414dbe`
- Exact 1,314-cell replay report SHA-256: `0af3e3a7d5826b17f24bd829a92f3a14985aaea79872c2b2137c53b400d8bcf1`
- Updated portable replay bundle SHA-256: `28b64e9102f77fcfb38aab79238c1c55a479f933757521229364d56f847d6b81`
