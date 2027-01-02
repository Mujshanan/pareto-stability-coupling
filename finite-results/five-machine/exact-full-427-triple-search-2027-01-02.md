# Exact positive-domain triple search over all 427 records

**Archive SHA-256:** `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`

The exhaustive search was upgraded from a closed-cone zero-face test to an exact positive-domain test. It encodes every strict condition: each weight `lambda_i > 0` and every open lower/upper endpoint in the ten pairwise ratio intervals.

## Exact method for the zero-gain face

For a candidate move, first require both coordinate gains to be nonnegative on every vertex of the closed pairwise-feasible polytope. Let `Z` be the vertices where their sum is zero. The zero-gain face is `conv(Z)`. Let `s_k(lambda)>0` range over all strict domain conditions (positive coordinates and open ratio endpoints). A strictly positive admissible zero-gain point exists exactly when, for every `s_k`, at least one vertex in `Z` has `s_k>0): averaging all vertices in `Z` then satisfies every strict inequality simultaneously. Thus a move blocks the entire positive domain exactly when at least one strict form vanishes on every zero-face vertex (or `Z` is empty). All checks are rational.

## Results

| Quantity | Result |
|---|---:|
| Target records | 427 |
| Candidate replacements | 435,206 |
| Exact vertices | 1,276 |
| Active sets solved | 2,008,946 |
| Strict forms checked across records | 2,292 |
| Uniform blocker records | 41 |
| Labelled blocker moves | 286 |

The positive-domain test returns exactly the same 41 records and 286 moves as the previous closed-cone search: zero record/move set differences. No extra blockers arise from open endpoints.

## Remaining logical boundary

This searches for a **single move that blocks every feasible positive weight**. It does not rule out a covering family of different moves that blocks different regions of the weight domain. The 386 records without a uniform blocker are therefore not certified stable. Four-machine moves, archive exporter completeness, and global theorem transfer remain open.

The local run used 29 contiguous batches; per-batch hashes are in `exact_positive_domain_427_report.json`.