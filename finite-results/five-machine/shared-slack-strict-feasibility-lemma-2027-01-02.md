# Correct strict-feasibility test for triple blocking regions

## Setup

For one ordered gain-pair predicate ((G^0,G^1)), let (overline P) be the closure of the normalized pairwise-feasible weight domain. Let (c_1,ldots,c_s) list **all** strict forms required for an admissible blocker:
- (lambda_i>0) for each coordinate;
- each open pair-ratio endpoint;
- (lambdacdot(G^0+G^1)>0), the strict total-gain condition.

Define the closed rational polytope
[
Q={lambdainoverline P:
lambdacdot G^0geq0,quad
lambdacdot G^1geq0}.
]

## Exact shared-slack criterion

Solve the single linear program
[
epsilon^*=max_{lambda,epsilon}epsilon
quad	ext{subject to}quad
lambdain Q,qquad c_jcdotlambdageqepsilon
quad(j=1,ldots,s).
]

Then the blocking region is nonempty if and only if (epsilon^*>0).

**Proof.** If a blocking point exists, the minimum of its finitely many strictly positive form values is positive, so a positive (epsilon) is feasible. Conversely, a feasible point with (epsilon>0) satisfies every strict condition simultaneously. Since (overline P) is a bounded normalized polytope and the strict forms are bounded on it, the optimal value is attained.

This is one shared-slack LP, not separate maximizations of each strict form. Separate positivity tests are insufficient: on (Q=[-1,1]), the forms (c_1(x)=x) and (c_2(x)=-x) each have positive supremum, but there is no point where both are positive.

## Certificate requirements

- A rational feasible ((lambda,epsilon)) with (epsilon>0) is an exact nonempty-region witness.
- To prove emptiness, an exact dual certificate must establish (epsilon^*leq0) (equivalently, a Farkas certificate for infeasibility at any proposed positive slack, with the dual bound handled exactly).
- A floating-point LP status, zero-slack result, or failed rational reconstruction is not a conclusion; mark it ABSTAIN.
- Exact arithmetic must include the full pairwise closure inequalities and every strict form, including open endpoints.

## Audit status

The 195,345 rational witnesses already independently checked remain valid. The other 145,598 distinct gain-pair predicates have not yet received exact shared-slack dual certificates and remain unresolved. This criterion is a method specification, not a completed classification or a union-coverage result.
