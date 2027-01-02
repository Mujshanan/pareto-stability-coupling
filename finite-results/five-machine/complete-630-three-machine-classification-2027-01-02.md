# Complete three-machine classification of the 630 pairwise-feasible records

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 630 pairwise-feasible five-machine records now have a disjoint classification under the declared universe of all labelled three-machine supports and all ordered resource-preserving replacement triples.

| Class | Records | Exact evidence |
|---|---:|---|
| Uniformly blocked by a single triple move | 244 | 203 archived stored moves + 41 fresh alternative blockers, exact active-set replay |
| Stable at at least one admissible positive weight | 378 | Exact rational weight witnesses |
| Blocked at every admissible positive weight by a family of moves | 8 | Exact Farkas certificates over forced one-coordinate-zero gain vectors |
| **Total** | **630** | Disjoint and exhaustive partition |

## The 378 stable-weight witnesses

The exact witness manifest supplies one positive integer weight ray for each of 378 records. The verifier checks strict admissibility and enumerates every resource-preserving triple replacement on all ten supports.

Exact replay: **PASS**, 378 witnesses, 380,603 candidate moves checked, zero failures.

## The 8 family-coverage certificates

For each of the eight records, enumerate all triple replacements with one gain coordinate identically zero and the other gain vector nonzero. If a positive weight had no improving move, every such forced gain vector would satisfy (gcdotlambdale0). Exact nonnegative Farkas multipliers combine those inequalities and valid pair-domain inequalities to produce either (sum_ilambda_ile0), contradicting normalization, or (lambda_0le0), contradicting strict positivity.

The independent checker rebuilds all forced gain vectors and constraint rows from the archive and verifies all eight rational identities:
- 8 records; 8 exact identities.
- 8,227 triple replacements enumerated.
- 786 unique forced gain vectors.
- 955 constraint rows rebuilt.
- 61 exact pairwise-polytope vertices and 51,322 active sets reconstructed.
- Strict positive-domain nonemptiness independently witnessed for all eight records.
- Zero failures.

## Partition replay

The disjoint class manifest is `complete_630_three_machine_partition_manifest.json`. The checker confirms four disjoint classes, 630 archived `UNIV_3` records, zero overlaps, and equality with the pairwise-feasible set.

## Interpretation

The triple-move family covers the entire positive-weight domain on **252 records** (244 by a single move, 8 by a family), and does not cover the entire domain on **378 records**. The 378 witnesses prove existence of a non-improving weight; they do not prove stability at every weight.

This classification is complete for the declared three-machine replacement universe on the 630 pairwise-feasible records. It does not cover four-machine moves, establish archive exporter completeness, or transfer the finite result to a global theorem.