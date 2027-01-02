# Fresh five-machine pairwise/triple reconstruction — 2 January 2027

## Disposition

This is a **new reconstruction**, not a replay of the missing historical strict-interior script or checkpoint. It uses an explicitly declared, exhaustive labelled-triple candidate universe and exact rational tests. The historical candidate counts (332,285; 9,587; 1,937) and blocker counts (29; one additional) remain unreproduced and are not equated with the results below.

## Pairwise filter replay

Source archive SHA-256:

`92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`

For every `UNIV_3` record, enumerate all resource-preserving two-machine replacements on each of the ten machine pairs. Compute forbidden positive weight-ratio intervals exactly with `Fraction`, retaining open/closed endpoints. The admissible ratio intervals become multiplicative difference constraints; a record is feasible precisely when the exact directed-cycle test finds no cycle whose product exceeds one, or equals one while containing a strict edge.

| Stage | Records |
|---|---:|
| `UNIV_3` input | 2,636 |
| Empty pairwise ratio set | 1,523 |
| Nonempty ratio sets | 1,113 |
| Contradictory ratio cycles | 483 |
| Pairwise-feasible | 630 |

The partition reconciles exactly: `1,523 + 483 + 630 = 2,636`.

## Stored triple move replay

For each of the 630 pairwise-feasible records, test its archived `Q,y` triple move against the closed pairwise-feasible weight polytope. The polytope is normalized by `sum(lambda)=1`; vertices are enumerated by exact rational active-set solving. The move is accepted as a blocker only if both gain coordinates are nonnegative at every vertex and the zero-total-gain face contains no strictly positive point.

- Stored triple blockers verified by exact vertex enumeration: **203/630**.
- Exact vertices checked across those records: **385**.
- Active sets solved exactly: **1,129,898**.
- Failed stored-move checks among the 203 reported blockers: **0**.
- Remaining target: **427**.

This reproduces the historical 203/427 partition for the archived stored moves under the stated closed-cone test.

## Fresh alternative-triple search

The fresh candidate universe is deliberately explicit:

1. All ten labelled three-machine supports among the five machines.
2. For each support, every **ordered** replacement triple in `S^3`, where `S={(r,s) in Z^2: 0<=r<=s<=5}`.
3. Both resource totals are preserved exactly.
4. The identity replacement is excluded. Moves changing only two machines are retained in the candidate count; pairwise feasibility already prevents them from being blockers.

This gives **435,206** candidate replacements across the 427-record target.

The search first uses exact-verified feasible rational points to reject a candidate if either gain is negative at one such point, or if a strictly positive zero-total-gain point is already exhibited as a convex combination of those points. Any remaining candidate causes a complete exact active-set vertex enumeration for its record. This keeps floating-point geometry, if used to propose active sets, outside the proof boundary: every proposal is solved and checked over `Fraction`, and every unresolved candidate is checked against the complete exact vertex set.

Results:

- **41** records have at least one verified alternative-triple blocker.
- **286** labelled blocker moves were verified across those records.
- All 41 records received complete exact vertex enumeration: **176** exact vertices and **232,956** active sets checked.
- Candidate replacements on those 41 records: **46,376**.
- Exact-vs-proposal blocker-count mismatches: **0**.
- Record `51822` is among them; its exact pairwise cone and one explicit blocker were independently reconstructed earlier.

These are closed-cone certificates: both coordinate gains are nonnegative on the complete closed polytope, and no strictly positive point lies on the zero-total-gain face. This is a sufficient condition for a blocker. It is conservative where ratio constraints have open endpoints: a zero face that meets the closed cone only at an excluded endpoint can prevent a certificate from being counted.

## Reconciliation and limits

The new candidate universe is not the missing historical `gain-pair` universe. Therefore **435,206 / 41** is not a replacement claim for the historical **332,285 / 29** uniform-sum screen, nor for the historical **9,587 / 1,937 / one-blocker** partial strict-interior run. The historical script and checkpoint remain unrecovered.

The 386 records not eliminated by this fresh sufficient test are **not certified stable**. The result does not cover four-machine moves, exporter completeness, or transfer from the finite archive to the global theorem.

## Replay artifacts

- Pairwise reconstruction report: `pairwise_feasible_reconstruction.json`, SHA-256 `6fd66c16b9bbebd41f77c817a68f4ed0d4a402c83645dd61ab4d3d4f86f2dbec`.
- Fresh labelled-triple candidate report: `fresh_triple_search_630.json`, SHA-256 `6f4ee51d3a00207212f38a7eb0e9e77f3d9de729e7fd55aa9f5faacc1fb5734c`.
- Consolidated report: `fresh_pairwise_triple_reconstruction_report.json`, SHA-256 `3530caacbcb7e4544f9586304e310b9018220ad45e1cd02fd5cdc1c5977adb28`.
- Record-51822 exact pairwise verifier: SHA-256 `2f204c635f205443790ee756b8c97853cdf77bb70cad605d5e19c7295204e77a`.
