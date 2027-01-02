# Exact reconstruction of strict-interior blocker at UNIV_3 record 51822

**Date:** 2 January 2027  
**Scope:** independent reconstruction of one strict-interior alternative triple blocker from the exact archived record. This does not reproduce the separate 42/398 candidate search.

## Source and record

Source archive SHA-256:

`92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`

Record `idx=51822` has machine states

`((2,2),(3,5),(4,4),(4,5),(5,5))`.

The alternative move uses support `(0,1,3)`:

- old states: `((2,2),(3,5),(4,5))`
- replacement: `((2,4),(3,4),(4,4))`
- old and new resource totals: `(9,12))

For (H=(0,0,3,4,6,7)), its gain vectors are

`d0=(0,0,0)`, `d1=(3,-1,-1)`.

## Exact pairwise-feasible ratio sets

For each pair (i<j), enumerate every feasible resource-preserving two-machine replacement. Let (q=\lambda_i/\lambda_j>0). A move blocks when both weighted coordinate gains are nonnegative and their sum is strictly positive. The exact union of forbidden q-intervals is computed with rational endpoints and open/closed endpoint tracking. The admissible ratio sets are:

| Pair | Admissible q |
|---|---|
| 01 | {1} |
| 02 | [1/3, 1] |
| 03 | [1/3, 1] |
| 04 | (0, 1] |
| 12 | {1} |
| 13 | {1} |
| 14 | (0, 1/2] |
| 23 | [1/2, 1] |
| 24 | (0, 1] |
| 34 | (0, 1] |

The singleton constraints imply

`\lambda_0=\lambda_1=\lambda_2=\lambda_3=t`.

Pair 14 implies `lambda1/lambda4 <= 1/2`, hence `lambda4 >= 2t`. Conversely, the resulting parameterization satisfies all ten listed ratio constraints. Thus the closed pairwise-feasible cone, normalized by sum(lambda)=1, is exactly

`lambda=(t,t,t,t,1-4t), 0 <= t <= 1/6`.

## Strict-interior conclusion

The alternative move has weighted gains

`g0=0`, `g1=3lambda0-lambda1-lambda3=t`.

Every strictly positive feasible weight has (t>0), so (g_1>0). The zero-gain point is attained only on the boundary at `lambda=(0,0,0,0,1)`. The positive witness `(1/6,1/6,1/6,1/6,1/3)` is the endpoint (t=1/6).

This proves that this particular feasible triple move blocks every strictly positive weight in the pairwise-feasible domain. It independently reconstructs the mathematical core of the record-51822 strict-interior blocker.

## Replay boundary

The standalone verifier uses only Python standard-library `Fraction` arithmetic, enumerates all two-machine replacement states for all ten pairs, and checks the exact forbidden-interval unions and gain calculation. Local replay identities:

- Verifier SHA-256: `2f204c635f205443790ee756b8c97853cdf77bb70cad605d5e19c7295204e77a`
- JSON report SHA-256: `85f9cbc2243c6b611a2b158476eae371ec73a92ac03733bf19ed55c251ab9ab9`

The strict-interior alternative search itself remains partial: 42/398 records processed, 9,587 candidate gain pairs and 1,937 zero-face candidates checked, with one additional blocker. This reconstruction verifies that blocker, not the search counts or completeness. The remaining 356 records are unprocessed by that screen; four-machine coverage and exporter completeness remain open.
