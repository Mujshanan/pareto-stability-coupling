# Mathematical model and notation

## Machine states

The finite machine model uses
\[
S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\},
\qquad H=(0,0,3,4,6,7).
\]
A configuration is a multiset of machine states. A coalition move replaces the states of the machines in a coalition by feasible states while preserving both aggregate resource totals.

For an initial coalition state and a feasible replacement, define
\[
d_i^0=H(r_i')-H(r_i),\qquad d_i^1=H(s_i')-H(s_i).
\]
For positive weights \(\lambda\in\mathbb R_{>0}^n\), the weighted gain is
\[
(\langle d^0,\lambda\rangle,\langle d^1,\lambda\rangle).
\]

## Pareto-positive cone

The prohibited gain region is
\[
\mathcal P=\{(a,b)\in\mathbb R^2:a\ge0,\ b\ge0,\ a+b>0\}.
\]
A move is Pareto-positive when it weakly improves both weighted coordinates and strictly improves at least one.

## Four-stability

A configuration with positive weights is 4-stable if no feasible reallocation supported on a coalition of at most four machines has weighted gain in \(\mathcal P\).

Where the model permits padding a smaller coalition with unchanged machines, checking coalitions of size at most four is equivalent to checking the corresponding padded four-machine moves. Any use of this equivalence in a proof or verifier must state the padding construction.

## Recorded finite theorem target

For the five- and six-machine cases, the recorded target is
\[
\text{4-stability}\implies
\left(\forall |T|=3,\ G_T^0\le0\right)
\lor
\left(\forall |U|=3,\ G_U^1\le0\right).
\]
The complete operational definition of \(G_T^c\), including its admissible replacement family and weight ordering, must be copied into the case-specific proof document before this is presented as a standalone formal theorem.

For six machines, the key obstruction is a pair of disjoint triples with strictly positive gains in opposing coordinates. The archive proof reduces these candidates to OPT[M]-majorant pairs and refutes the resulting weighted inequalities using valid stability/order premises and exact Motzkin certificates.

## Keep three claims distinct

1. **Finite stability implication:** no disjoint opposing positive triple-gain pair can coexist with 4-stability in the declared finite model.
2. **Single-reallocation recovery:** one feasible four-machine reallocation achieves a specified coordinatewise gain threshold. This is stronger and is not implied merely by the finite stability theorem.
3. **Generalization:** statements for arbitrary machine counts, arbitrary state spaces, or arbitrary payoff maps require separate proofs.

## Evidence disposition

- PASS: every premise and certificate required by the stated claim is independently checked.
- FAIL: an exact counter-witness refutes the claim.
- ABSTAIN: the proof, archive, mapping, or verifier obligation is unresolved.

A solver status, timeout, failed rational recovery, or unverified certificate is not a conclusion.
