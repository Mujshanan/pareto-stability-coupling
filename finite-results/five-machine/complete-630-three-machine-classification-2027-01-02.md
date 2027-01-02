# Complete three-machine classification of the 630 pairwise-feasible records

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 630 pairwise-feasible five-machine records now have a disjoint classification under the declared universe of all labelled three-machine supports and all ordered resource-preserving replacement triples.

| Class | Records | Exact evidence |
|---|---:|---|
| Uniformly blocked by a single triple move | 244 | 203 archived stored moves + 41 fresh alternative blockers, exact active-set replay |
| Stable at at least one admissible positive weight | 378 | Exact rational weight witnesses; 348 earlier witnesses plus 30 supplemental witnesses |
| Blocked at every admissible positive weight by a family of moves | 8 | Exact Farkas certificates over forced one-coordinate-zero gain vectors |
| **Total** | **630** | Disjoint and exhaustive partition |

## Supplemental 30 stable-weight witnesses

The 30 additional records are:
`5569, 5586, 6547, 6600, 7354, 7396, 21739, 21756, 22717, 22770, 23566, 28693, 28710, 32074, 32091, 32119, 32172, 32200, 33547, 33600, 34396, 36928, 36981, 37009, 37210, 40837, 40918, 40998, 41001`.

Two exact positive rays suffice:
- `(1,1,1,1,2)` for 25 records.
- `(1,1,1,2,2)` for 5 records.

The independent checker enumerates every resource-preserving triple replacement for each record, verifies strict admissibility against the pair-ratio domain, and checks that no move has both weighted gains nonnegative with positive total gain. Result: **30 records, 41,056 moves checked, zero failures**.

## Eight family-coverage certificates

For each of the eight records, enumerate all triple replacements with one gain coordinate identically zero and the other gain vector nonzero. If a positive weight had no improving move, every such forced gain vector would satisfy `g dot lambda <= 0`. Exact nonnegative Farkas multipliers combine those inequalities and valid pair-domain inequalities to produce either `sum(lambda_i) <= 0`, contradicting normalization, or `lambda_0 <= 0`, contradicting strict positivity.

The independent checker rebuilds all forced gain vectors and constraint rows from the archive and verifies all eight rational Farkas identities:
- 8 records.
- 8 exact identities.
- 786 unique forced gain vectors.
- 955 constraint rows rebuilt.
- 8,227 triple replacements enumerated.
- Zero failures.

## Partition replay

`verify_630_three_machine_partition.py` checks that the four classes are pairwise disjoint, contain exactly 630 records in total, and bind to archived `UNIV_3` records. The mathematical evidence for the classes is provided by the separate exact active-set, stable-weight, and Farkas checkers.

## Interpretation

For these eight records, the certificate proves that **every** admissible positive weight has at least one improving move in the declared triple universe. For the other 378 records in this residual class, a particular admissible weight with no improving triple move is supplied and exactly checked.

Combined with the 244 uniform blockers, this classifies all 630 pairwise-feasible records with respect to three-machine moves. It does not cover four-machine moves, exporter completeness, or global theorem transfer. A record classified as stable at one weight is not claimed stable at every weight.