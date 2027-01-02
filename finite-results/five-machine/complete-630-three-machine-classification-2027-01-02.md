# Complete five-machine classification of the 630 pairwise-feasible records

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 630 pairwise-feasible five-machine records have a disjoint classification under the full declared move universe: any nonempty support of one through five machines, with all participating states changed and both resource totals preserved.

| Class | Records | Exact evidence |
|---|---:|---|
| Uniformly blocked by a single triple move | 244 | 203 archived stored moves + 41 fresh alternatives, exact active-set replay |
| Stable at at least one admissible positive weight | 378 | Exact rational weight witnesses; 348 earlier + 30 supplemental |
| Blocked at every admissible positive weight by a family of triple moves | 8 | Exact Farkas certificates |
| **Total** | **630** | Disjoint and exhaustive partition |

## Pairwise and three-machine evidence

- Exact pair-ratio intervals and multiplicative cycle consistency partition all 2,636 `UNIV_3` archive records into 1,523 with an empty pairwise ratio set, 483 with inconsistent ratio cycles, and 630 pairwise-feasible records.
- 203 archived stored moves and 286 fresh alternative moves passed exact active-set replay: 489/489, 561 vertices, 1,362,854 active sets, zero failures.
- Exhaustive search over the remaining 427 records covered 435,206 ordered resource-preserving triple replacements, rebuilt 1,276 exact vertices, solved 2,008,946 active sets, and found exactly 41 uniform blocker records / 286 moves.
- The 378 stable-weight witnesses checked 380,603 triple replacements in total, with zero violations.
- Eight records are blocked at every admissible positive weight by a family of triple moves. Their exact Farkas replay rebuilt 786 unique forced gain vectors and 955 constraint rows, enumerated 8,227 triple replacements, and verified eight identities with zero failures.

## Four-machine evidence

The genuine four-machine universe consists of all five labelled four-machine supports and all ordered resource-preserving replacement quadruples from `S^4), with all four participating states changed. Exact candidate count: **4,072,613**.

Exhaustive exact search:
- 630 records.
- 4,072,613 candidates.
- 1,661 exact vertices.
- 3,138,844 active sets solved.
- 148,035 candidates passed both nonnegative-gain vertex tests.
- 11,609 uniform four-machine blocker moves across 213 records.

All 213 four-machine blocker records are already among the 244 records with a uniform three-machine blocker. Thus four-machine uniform blockers eliminate zero additional records.

Every one of the 378 supplied stable-weight witnesses was checked against all genuine four-machine replacements: **2,362,386** exact candidate checks, zero improving violations.

## Five-machine evidence

The genuine five-machine universe consists of all ordered replacement quintuples from `S^5), with all five states changed and both resource totals preserved. Exact dynamic programming counts **13,002,776** candidates across the 630 records (minimum 3 and maximum 50,530 per record).

Each of the 378 supplied stable-weight witnesses was checked against every all-five-changed replacement for its record:
- **7,543,734** exact candidate checks.
- **378** witness records.
- **Zero** Pareto-improving violations.

Thus each supplied weight remains stable against moves involving two, three, four, or five machines.

## Final interpretation and remaining boundary

For the declared five-machine model:
- 244 records have a uniform triple blocker, so no admissible positive weight is stable.
- 8 records are blocked at every admissible positive weight by a family of triple moves.
- 378 records have a supplied admissible positive weight with no improving move of any support size from two through five.

The 378 records are stable at one supplied weight each, not at every admissible weight. The eight family certificates prove that every admissible positive weight is blocked for those records.

This is a complete classification of the **630 pairwise-feasible archive records** under the declared move model. It does not prove archive exporter completeness or a theorem for configurations outside the finite archive. The historical 332,285/29 and 42/398 search counts remain documented but unreplayed.