# Exhaustive exact triple search over the 427-record target

**Archive SHA-256:** `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`

The exact search covers all 427 pairwise-feasible records not eliminated by the 203 archived stored-move blockers. It regenerates pairwise ratio constraints, enumerates every vertex of each closed normalized pairwise-feasible polytope by exact rational active-set solving, and tests every move in the declared ordered triple replacement universe.

## Declared candidate universe

- All 10 labelled three-machine supports among five machines.
- Every ordered replacement triple from `S^3), where `S={(r,s):0<=r<=s<=5}`.
- Both resource totals preserved exactly.
- Identity replacement excluded.

The exact regenerated candidate count is **435,206**.

## Exact results

| Quantity | Result |
|---|---:|
| Target records | 427 |
| Candidate replacements | 435,206 |
| Exact vertices | 1,276 |
| Active sets solved | 2,008,946 |
| Records with a verified blocker | 41 |
| Labelled blocker moves | 286 |

The 41 records and all 286 moves match the previous fresh-search report exactly: zero record-set mismatches, zero move-set mismatches, and zero candidate-count mismatches on those 41 records. The full exact replay found no additional blocker records or moves in the declared universe.

## Predicate and limitations

A move is counted only if both weighted gain coordinates are nonnegative at every exact vertex of the closed pairwise-feasible polytope and the zero-total-gain face contains no strictly positive weight. This is a sufficient closed-cone certificate. Because it uses the closed polytope, it can be conservative at open endpoints; failure to find such a certificate does not establish stability on the positive domain.

The 386 records without a certified blocker under this test are **not certified stable**. Four-machine moves, exporter completeness, and global theorem transfer remain open.

The replay was run in 29 contiguous batches. The detailed batch JSON hashes and aggregate counts are recorded in the local `exact_full_427_triple_search_report.json` artifact.