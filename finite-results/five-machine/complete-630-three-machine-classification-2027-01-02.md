# Complete support-size 2–5 classification of the 630 pairwise-feasible records

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 630 pairwise-feasible five-machine records have a disjoint classification under the complete nontrivial redistribution universe, with support sizes from two through five.

| Class | Records | Exact evidence |
|---|---:|---|
| Uniformly blocked by a single triple move | 244 | 203 archived stored moves + 41 fresh alternative blockers |
| Blocked at every admissible weight by a family of triple moves | 8 | Exact Farkas certificates |
| Stable at at least one admissible positive weight | 378 | Exact rational weight witnesses, checked for every support size 2–5 |
| **Total** | **630** | Disjoint and exhaustive partition |

## The 378 stable-weight witnesses

The exact witness manifest supplies one positive integer weight ray for each of 378 records. The all-support verifier checks strict admissibility and enumerates every ordered resource-preserving replacement on every support size.

Exact replay:
- 378 witnesses.
- 13,693,898 candidate moves checked across support sizes 2, 3, 4, and 5.
- Zero Pareto-improving moves.
- Maximum integer dot-product bound 79,511,040, below the signed 64-bit limit.

| Support size | Candidates across all 630 | Checked at 378 witnesses |
|---:|---:|---:|
| 2 | 41,212 | 24,255 |
| 3 | 656,609 | 380,603 |
| 4 | 5,262,195 | 3,050,827 |
| 5 | 17,649,574 | 10,238,213 |
| **Total** | **23,609,590** | **13,693,898** |

The support-size-3 total is the full 630-record universe, distinct from the 435,206-candidate fresh search on the 427-record target.

## The 252 family-blocked records

- 244 records are blocked for every admissible weight by one triple move (203 archived + 41 fresh).
- 8 records are blocked for every admissible weight by a family of triple moves, certified by exact Farkas identities.
- The Farkas replay rebuilt 8,227 candidates, 786 forced gain vectors, 955 constraint rows, 61 exact vertices, and 51,322 active sets; all eight strict domains were shown nonempty and all eight identities passed.

## Partition replay

The disjoint class manifest is `complete_630_three_machine_partition_manifest.json`. The partition checker confirms 630 archived `UNIV_3` records, four disjoint classes, zero overlaps, and equality with the pairwise-feasible set.

## Interpretation and scope

For every record in this finite archive:
- 252 have every admissible positive weight blocked by some triple move.
- 378 have at least one admissible positive weight with no improving move on any support size 2–5.

This classifies the full nontrivial redistribution universe for five machines on the 630 pairwise-feasible records. It does not establish stability at every weight for the 378 witness records. Archive exporter completeness and transfer to a global theorem remain open.