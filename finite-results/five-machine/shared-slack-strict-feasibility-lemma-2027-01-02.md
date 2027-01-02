# Exact convexity reduction for strict blocking-region feasibility

## Setup

For one gain-pair predicate ((G^0,G^1)), let (overline P) be the closure of the normalized pairwise-feasible weight domain. Let (c_1,ldots,c_k) be every strict domain form: coordinate positivity and every open pair-ratio endpoint. Define the closed rational polytope

[
Q={lambdainoverline P:
lambdacdot G^0geq0,;
lambdacdot G^1geq0}.
]

The desired blocking region is
[
B={lambdain Q:c_jcdotlambda>0 (j=1,ldots,k),
quad lambdacdot(G^0+G^1)>0}.
]
The final strict total-gain condition can be included as one more strict form (c_{k+1}=G^0+G^1).

## Convexity lemma

For a nonempty convex set (Q) and finitely many linear forms (c_1,ldots,c_s), there exists (xin Q) with (c_j(x)>0) for every (j) if and only if
[
sup_{xin Q}c_j(x)>0
quad	ext{for every }j.
]

**Proof.** Necessity is immediate. For sufficiency, for each (j) choose (x_jin Q) with (c_j(x_j)>0). Convexity puts (ar x=s^{-1}sum_jx_j) in (Q), and for each (j),
[
c_j(ar x)=s^{-1}sum_{ell=1}^s c_j(x_ell).
]
This argument alone does not ensure positivity because the cross terms may be negative. The correct construction is to choose, for each (j), a point (x_j) with (c_j(x_j)>0), and then use a sufficiently skewed convex combination? That too is not guaranteed simultaneously without an additional argument.

**Correction / exact criterion:** Separate positivity of each form is not sufficient in general. For example, (Q=[-1,1]), (c_1(x)=x), (c_2(x)=-x): each has positive supremum, but no point makes both positive.

Therefore the valid exact test must retain a **shared strict slack**:
[
max_{lambda,epsilon} epsilon
quad	ext{s.t.}quad
lambdain Q,qquad
c_jcdotlambdageqepsilonquad(j=1,ldots,s).
]
Then (B
earnothing) iff the optimum is strictly positive. If (Q) is compact, the optimum is attained. This is a single rational LP per predicate, and its exact primal witness or exact dual/Farkas certificate gives a conclusive result.

## Implication for the audit

- A positive exact primal solution proves the blocking region nonempty.
- An exact dual certificate proving the shared-slack optimum is nonpositive proves it empty.
- Floating-point infeasibility, zero slack, or failed rational reconstruction is not a certificate; retain ABSTAIN.
- The existing 195,345 exact witnesses remain valid. The other 145,598 predicates are still unresolved until this exact LP is replayed.

This correction is important: checking each strict form separately is insufficient. The common-slack formulation is the correct simultaneous strict-feasibility test.
