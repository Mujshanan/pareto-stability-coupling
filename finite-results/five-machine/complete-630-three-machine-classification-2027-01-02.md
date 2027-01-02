# Complete three- and four-machine classification of the 630 pairwise-feasible records

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 630 pairwise-feasible five-machine records have a disjoint classification under moves involving at most four machines.

| Class | Records | Exact evidence |
|---|---:|---|
| Uniformly blocked by a single triple move | 244 | 203 archived stored moves + 41 fresh alternatives, exact active-set replay |
| Stable at at least one admissible positive weight | 378 | Exact rational weight witnesses; 348 earlier + 30 supplemental |
| Blocked at every admissible positive weight by a family of triple moves | 8 | Exact Farkas certificates |
| **Total** | **630** | Disjoint and exhaustive partition |

## Three-machine evidence

- 203 archived stored moves and 286 fresh alternative moves passed exact active-set replay: 489/489, 561 vertices, 1,362,854 active sets, zero failures.
- Exhaustive search over the remaining 427 records covered 435,206 ordered resource-preserving triple replacements, rebuilt 1,276 exact vertices, solved 2,008,946 active sets, and found exactly 41 uniform blocker records / 286 moves.
- 378 records have supplied positive-weight witnesses with no improving triple move. The original 348 witnesses checked 339,547 moves; the supplemental 30 checked 41,056. Total: 380,603 exact triple-move checks.
- Eight records are blocked at every admissible positive weight by a family of triple moves. Their exact Farkas replay rebuilt 786 unique forced gain vectors and 955 constraint rows, enumerated 8,227 triple replacements, and verified eight identities with zero failures.

## Four-machine extension

The genuine four-machine universe consists of all five labelled four-machine supports and all ordered resource-preserving replacement quadruples from `S^4), with all four participating states changed. The exact candidate count is **4,072,613**.

The exhaustive exact uniform-blocker search gives:
- 630 records.
- 4,072,613 candidates.
- 1,661 exact vertices.
- 3,138,844 active sets solved.
- 148,035 candidates passing both nonnegative-gain vertex tests.
- 11,609 uniform four-machine blocker moves across 213 records.

All 213 four-machine blocker records are already among the 244 records with a uniform three-machine blocker. Thus four-machine uniform blockers eliminate **zero additional records**.

Separately, every one of the 378 supplied stable-weight witnesses was checked against the full genuine four-machine replacement universe. **2,362,386** exact candidate moves were checked, with **zero** Pareto-improving violations. Those 378 supplied weights therefore remain stable against moves involving two, three, or four machines.

## Interpretation and remaining boundary

The 630-record classification is unchanged when extending from three-machine to four-machine moves:

- 244 records have a uniform three-machine blocker.
- 8 records are blocked at every positive weight by a family of three-machine moves.
- 378 records have a supplied positive weight with no improving move of size two, three, or four.

The 378 records are stable at one supplied weight each, not at every admissible weight. The eight family certificates prove that every admissible positive weight is blocked for those records.

Moves involving **all five machines** remain open. Archive exporter completeness and global theorem transfer also remain open. The historical 332,285/29 and 42/398 search counts remain documented but unreplayed.