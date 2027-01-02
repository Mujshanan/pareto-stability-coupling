# Parameterized C' payoff model and threshold theorem

**Status:** package-local theorem; exact certificate replay PASS. This document does not identify this payoff family with the fixed payoff in [model.md](model.md).

## 1. Model

The state space is
\[
S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\}.
\]
The package fixes the six-machine configuration
\[
C'=((0,0),(1,1),(1,3),(2,5),(5,5),(5,5)).
\]
Its payoff is the one-parameter family
\[
H_a(t)=b_t+a\,c_t,\qquad
b=(0,0,1,3,6,10),\quad c=(0,1,1,1,1,1),
\]
or equivalently
\[
H_a=(0,a,a+1,a+3,a+6,a+10).
\]

A coalition reallocation is legal when every replacement state belongs to \(S\) and the coalition preserves both aggregate resource totals. For a positive weight vector \(\lambda\), its gain is the pair of weighted payoff changes in the first and second coordinates. A move is Pareto-positive when both gains are nonnegative and at least one is strictly positive. Four-stability means that no legal reallocation supported on at most four machines is Pareto-positive.

## 2. Threshold statement established by the package

For this exact \(C'\), this state space, and the payoff family \(H_a\), the certificate package establishes:

1. For \(1\le a\le 5/2\), there is no 4-stable opposing-triple pair of the package's specified type.
2. For \(5/2<a<3\), there is an explicit 4-stable opposing-triple witness.
3. Consequently, the threshold infimum for this package problem is \(5/2\); the upper witness is strict and does not exist at \(a=5/2\).

The opposing triples in the upper witness are
\[
A=(0,3,4),\qquad B=(1,2,5),
\]
with positive weights
\[
\lambda=(2,5,5,5,5,5).
\]
The two designated triple gains are
\[
G_A^0=-5+2a,\qquad G_B^1=15-5a.
\]
Both are strictly positive exactly when \(5/2<a<3\). At \(a=5/2\), the first gain is zero, so this witness does not establish the strict opposing-pair property at the endpoint.

The full operational definitions of the package's \(G_A^0,G_B^1\), including the exact admissible replacement families, are those implemented in the supplied package verifier and witness certificate. This document records the theorem scope and does not replace those machine-readable definitions.

## 3. Certificate evidence

The uploaded package archive has SHA-256
\[
\texttt{0eb6cefd4b4502f536224d8d46b03fe232acc5dd0c62b8806d616b2337e49feb}.
\]
The independent local audit recorded in [the package replay report](../verification/cprime-threshold-package-audit-2027-01-02.md) checked:

- all 28 entries in SHA256SUMS;
- 14 canonical assignments and 4,657 candidate pairs in the manifest;
- 4,657 exact records and 143,576 branch leaves in the verifier-soundness audit;
- exact replay of all donor records, including 34 disjoint chunks for assignment 134;
- the explicit witness by enumerating 23,024 four-machine moves;
- manifest and verifier mutation tests, both of which rejected the tested corruptions.

The monolithic verify_cprime_complete.py run exceeded the execution time limit. The PASS above refers to complete record-by-record replay through verify_cprime_solver_output.py, together with the independent manifest and verifier audits; it does not claim that the monolithic wrapper completed.

## 4. Non-equivalence to the repository's fixed payoff

The repository's main model is
\[
H=(0,0,3,4,6,7).
\]
It is not the same payoff as \(H_a\). In particular, at \(a=5/2\), the legal two-machine move
\[
((0,5),(2,5))\longrightarrow((1,5),(1,5))
\]
preserves both resource totals. With equal weights, its first-coordinate gain is
\[
2H(1)-H(0)-H(2)=-3
\]
under the fixed repository payoff, while under the package payoff it is
\[
2H_{5/2}(1)-H_{5/2}(0)-H_{5/2}(2)=3/2.
\]
Thus the sign of a legal move changes. This is a direct obstruction to identifying the two payoff models without an additional theorem.

**Conclusion:** the threshold \(5/2\) is established for the package's parameterized \(H_a\) model only. Its status as a theorem about the fixed payoff \(H=(0,0,3,4,6,7)\) is **ABSTAIN**. The fixed-payoff problem requires a separate analysis.
