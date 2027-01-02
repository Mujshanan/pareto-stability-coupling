# Exploratory screen of individual triple-move blocking regions

**Archive SHA-256:** `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`

## Scope and counts

For each of the 427 records left after the 203 archived stored-move blockers, the declared 435,206 nonidentity triple replacements were enumerated. Moves with the same ordered pair of five-coordinate gain vectors ((G^0,G^1)) define the same blocking region, so the LP screen deduplicated these predicates record-by-record.

| Quantity | Count |
|---|---:|
| Target records | 427 |
| Nonidentity candidate moves | 435,206 |
| Distinct nonidentity gain-pair predicates | 340,943 |
| Distinct predicates with a positive LP screen result | 195,345 |
| Distinct predicates with no positive LP screen result | 145,598 |

The positive-screen fraction is 57.30% of distinct predicates. Per-record positive fractions range from 24.32% to 90.60%, with median 60.67%.

The raw loop counter initially included one identity replacement per support (4,270 extra rows); the candidate count above removes those identities. The zero-gain predicate is retained for the 21 records where a nonidentity move also has the same zero gain pair.

## Numerical test

For each distinct gain pair, solve a linear program over normalized weights. The LP imposes the exact pairwise domain inequalities after conversion to floating-point coefficients, a shared slack for all strict domain conditions, and:

[
\lambda\cdot G^0\geq0,\quad
\lambda\cdot G^1\geq0,\quad
\lambda\cdot(G^0+G^1)\geq\epsilon.
]

A positive optimal slack proposes a point in the blocking region. Eighty proposed witnesses (four per each of the first 20 records) were rationalized and checked exactly with `Fraction`: normalization, all weak and strict pairwise domain conditions, both nonnegative gains, and strictly positive total gain all passed.

## Critical trust boundary

**This is an exploratory numerical screen, not an exact classification.**

- The 195,345 positive LP results have not all been converted to and checked as exact rational witnesses.
- The 145,598 nonpositive/failed LP results do not have exact Farkas infeasibility certificates.
- Consequently, do not claim that exactly 195,345 blocking regions are nonempty.
- This only counts individual-region candidates. It does not solve whether the union of these regions covers the feasible weight domain.
- The result is restricted to the declared three-machine candidate universe.

## Next exact work

1. Retain and rationally verify a witness for every positive LP result.
2. Generate exact Farkas certificates for negative/zero-slack results, or mark numerically ambiguous cases ABSTAIN.
3. Only after this classification, remove empty regions and begin exact union-coverage analysis.

Machine-readable exploratory summary: `nonempty_region_screen_summary_2027-01-02.json`.
