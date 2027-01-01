# Threshold encoding and exchange-graph interpretation

**Status: structural interpretation / research hypothesis, not a theorem or replacement proof.**

This note records a proposed explanation for the finite Pareto-stability coupling certificates. The finite theorem remains supported by the exact archive argument and its verifier. The graph interpretation is useful only to the extent that its proposed correspondences can be made explicit and checked.

## 1. Exact threshold encoding

For each machine \(i\) and threshold \(k\in\{1,\ldots,5\}\), define
\[
a_{ik}=\mathbf 1[r_i\ge k],\qquad b_{ik}=\mathbf 1[s_i\ge k].
\]
For
\[
H=(0,0,3,4,6,7),
\]
the first differences are
\[
\Delta H=(0,3,1,2,1),
\]
and hence
\[
H(r_i)=\sum_{k=1}^5\Delta H_k a_{ik},\qquad
H(s_i)=\sum_{k=1}^5\Delta H_k b_{ik}.
\]
The weighted payoff coordinates are therefore linear in the threshold variables:
\[
G^0=\sum_{i,k}\lambda_i\Delta H_k a_{ik},\qquad
G^1=\sum_{i,k}\lambda_i\Delta H_k b_{ik}.
\]

The state constraints become threshold implications:
\[
a_{i,k+1}\le a_{ik},\qquad
b_{i,k+1}\le b_{ik},\qquad
a_{ik}\le b_{ik}.
\]
The first two encode monotonicity in \(k\); the third encodes \(r_i\le s_i\).

For binary variables, an implication \(x\le y\) can be enforced by the violation penalty
\[
P(x,y)=M x(1-y)=Mx-Mxy,\qquad M>0.
\]
Its pairwise coefficient is \(-M\), and it is a submodular binary pair potential. This establishes submodularity of these particular penalty terms. Resource conservation is still a pair of global cardinality equalities,
\[
\sum_{i,k}a_{ik}=\sum_i r_i,\qquad
\sum_{i,k}b_{ik}=\sum_i s_i,
\]
so the complete feasible family is not characterized by pairwise terms alone.

## 2. Submodularity is not yet an \(M^\natural\)-convexity theorem

The threshold penalty representation gives a submodular pseudo-Boolean formulation for the displayed implications. It does **not by itself** prove that the resulting integer-valued feasible set or its indicator function is \(M^\natural\)-convex in the sense of discrete convex analysis.

An \(M^\natural\)-convex claim needs its own exchange-axiom proof for the exact integer domain and resource constraints. In particular, the two aggregate conservation equalities and the cross-coordinate constraints must be included in that proof. Until that is done, the safe statement is:

- **Established algebraically:** the displayed implication penalties are pairwise submodular.
- **Not established by this encoding alone:** \(M^\natural\)-convexity of the coupled feasible set, or an \(M^\natural\)-convex intersection theorem that yields the Pareto-stability result.

This distinction matters because submodularity and \(M^\natural\)-convexity are different structural properties; they should not be written as equivalent without additional hypotheses.

## 3. Proposed exchange-graph reading of the certificate rows

A possible auxiliary graph would have threshold nodes indexed by machine, coordinate, and threshold, with arcs representing elementary resource-preserving exchanges. The arc labels would encode payoff changes and the applicable weight-order premises.

The following correspondences are proposed, not yet formalized:

| Certificate feature | Proposed graph interpretation | Missing proof obligation |
|---|---|---|
| Two-machine premises | Single exchange | Define vertices/arcs and prove the row is the arc inequality |
| Three-machine / depth-three premises | Augmenting path with one intermediate threshold node | Construct the intermediate node and show path composition gives the archived row |
| Strict coordinate-domination premise | Strictly negative cycle or strict cycle obstruction | Show the certificate rows are signed incidence/arc vectors and the combination is a circulation |
| Two-term self-refutation | Length-two cycle | Exhibit the two opposite arcs and their exact labels |
| PAIR_23M certificate absence | Consistent with a restricted cross-coordinate path structure | Absence of a stored PAIR-scope certificate is not itself proof that no longer or repeated-crossing path exists |

A Motzkin certificate is a positive linear dependence among premise-row vectors. Its support is the number of premise rows in that dependence. The reported maximum support 7 therefore bounds certificate support, **not automatically the number of graph edges in a path or cycle**. An incidence representation is needed before translating one quantity into the other.

The reported 65.3% two-term self-refutation statistic should be tied to an explicit numerator, denominator, deduplication convention, and archive file before being treated as a reproducible graph statistic.

## 4. Kink concentration and perturbation hypothesis

The first-difference sequence
\[
(0,3,1,2,1)
\]
has downward slope changes at the reported levels 2 and 4 (using the project threshold-level convention). These are local downward kinks; the sequence also rises from 1 to 2, so the entire payoff profile is **not globally concave**.

The reported archive observation is that the depth-three core is concentrated at levels 2 and 4, while levels 1 and 3 account for less than 1.5% of slots under both endpoint perturbations. The proposed explanation is that near-cancelling short exchanges preferentially use thresholds at downward kinks of the payoff increments.

The reported perturbation observation is that breaking the top step moves core mass from \((5,5)\) toward \((4,4)\), while depth-three sufficiency persists. This is a useful robustness hypothesis: the exchange topology may remain fixed while arc weights change. It is not yet established here; it requires the two perturbed archives, a canonical definition of a core slot, and a comparison of their graph structures.

## 5. Falsifiable length-three prediction

The specific prediction is:

> In the reported 986-configuration core, the longest necessary augmenting paths have length exactly three.

This is not implied by maximum Motzkin support 7. To test it, the project must first freeze:

1. the exact 986-configuration core and its canonical configuration identifiers;
2. the graph vertex and directed-edge construction from threshold exchanges;
3. edge admissibility under the Lemma-1 weak weight-order constraints;
4. the definition of an augmenting path, including whether length counts edges or vertices;
5. the criterion for a path being *necessary*, rather than merely present;
6. the shortest/longest path computation and an independent check of every claimed extremal path.

The test should report the path-length distribution, the number of configurations with no augmenting path, and explicit witnesses for both the length-three maximum and any alleged exclusion of length four or more.

## 6. Evidence and status

This interpretation does not alter the theorem's proof status. The finite theorem continues to rest on exact premise validity, exact Motzkin identities, complete candidate coverage, and the OPT-to-raw-witness reduction.

Current classification:

- Threshold payoff identity: **exact algebraic identity**.
- Pairwise implication penalties: **submodular**.
- Full coupled \(M^\natural\)-convex formulation: **not proved**.
- Exchange-graph correspondence: **proposed interpretation**.
- Kink concentration and perturbation migration: **reported observations; archive replay required**.
- 65.3% two-term cycle statistic: **reported; denominator and graph realization required**.
- 986-core longest necessary path length three: **falsifiable prediction; not yet tested**.

The graph reading is valuable if it explains the short-support certificate phenomenon and produces new testable predictions. It must remain separate from the exact certificate proof until every row-to-arc correspondence is verified.
