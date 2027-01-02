# Joint coverage of the positive weight domain by triple moves

## Question

For a fixed five-machine record, let (P) be its exact feasible positive-weight domain, normalized by (sum_i\lambda_i=1). Every resource-preserving triple replacement (m) has gain vectors (G_m^0,G_m^1\in\mathbb Q^5). It blocks a weight when

[
\lambda\cdot G_m^0\geq0,\qquad
\lambda\cdot G_m^1\geq0,\qquad
\lambda\cdot(G_m^0+G_m^1)>0.
]

Write this region as (B_m\subseteq P). The record is eliminated by the declared triple universe exactly when

[
P\subseteq\bigcup_{m\in\mathcal M}B_m.
]

The 41 uniform-blocker records are a special case where one (B_m=P). For the other 386 records, failure to find a uniform blocker does not decide this union-coverage question.

## Exact complement formulation

A weight is not blocked by a particular move precisely when

[
(\lambda\cdot G_m^0<0)
\quad\lor\quad
(\lambda\cdot G_m^1<0)
\quad\lor\quad
(\lambda\cdot G_m^0=0\;\land\;\lambda\cdot G_m^1=0).
]

Therefore a weight is unblocked by every candidate move iff it satisfies one of these three alternatives for every move. This is a finite disjunctive linear feasibility problem over the rationals.

An exact branch-and-bound proof can choose one alternative per move:

- branch 0: add the strict inequality (\lambda\cdot G_m^0<0);
- branch 1: add the strict inequality (\lambda\cdot G_m^1<0);
- branch 2: add both equalities (\lambda\cdot G_m^0=\lambda\cdot G_m^1=0).

At each partial node, solve the accumulated rational linear constraints together with the domain constraints. If infeasible, prune the entire subtree. If feasible at a complete leaf, the rational feasible point is an explicit weight unblocked by every triple move: it refutes triple-universe coverage. If every leaf is infeasible, the branch tree plus exact infeasibility certificates proves coverage.

Strict feasibility can be checked with a shared slack variable (\epsilon): replace every strict (a\cdot\lambda<0) by (a\cdot\lambda\leq-\epsilon), every strict domain form (c\cdot\lambda>0) by (c\cdot\lambda\geq\epsilon), and ask whether the maximum feasible (\epsilon) is positive. All coefficients are rational. Equality constraints remain exact.

## Practical reduction before coverage

The raw candidate universe has 435,206 moves per the declared 427-record search. Do not branch over all of them blindly.

1. **Remove empty blocking regions.** For each move, test whether (B_m) is nonempty by exact LP. A move with (B_m=\varnothing) cannot help cover (P).
2. **Detect uniform blockers.** If (B_m=P), the record is already eliminated; this recovers the 41 known records.
3. **Remove dominated regions.** If (B_a\subseteq B_b), discard (a). Prove inclusion by exact LP/Farkas checks, not sampling.
4. **Merge duplicate gain predicates.** Proportional or identical halfspaces can be deduplicated after exact rational normalization.
5. **Solve the residual union problem.** Use exact disjunctive branch-and-bound with rational LP pruning. Store a tree whose leaves carry Farkas infeasibility certificates; a feasible leaf carries an exact rational unblocked weight.

A weaker but useful intermediate output is an exact arrangement-cell cover: partition (P) by the distinct hyperplanes (\lambda\cdot G_m^q=0), then label every relatively open cell with a move that blocks it. The arrangement must include lower-dimensional faces; checking only full-dimensional cells would miss boundary weights.

## Required validation

- Bind every move to the archive record, support, old states, replacement states, and both resource totals.
- Independently regenerate the pairwise domain, including open/closed endpoint flags.
- Keep strict positivity and open ratio endpoints in every LP.
- Verify every Farkas certificate with exact rational arithmetic.
- Verify any uncovered rational witness against **every** candidate move, not just the reduced set.
- Distinguish a coverage proof for the declared three-machine universe from a stability theorem: four-machine moves, archive exporter completeness, and global transfer remain separate.

## Status

**FORMULATION ONLY — NOT RUN.** No joint-coverage result is claimed for the 386 records. The next computational milestone is to count nonempty (B_m) regions per record, then assess the residual exact disjunctive problem size.