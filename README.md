# Pareto-Stability Coupling

Exact and computational analysis of Pareto-stability coupling: four NP cases, their combined formulation, and conditions under which opposing coordinate-wise improvements imply a Pareto-positive joint reallocation. The project records structural lemmas, exhaustive finite-case results, exact certificates, independent verification, and open conjectures.

## Research scope

The repository separates four related but logically distinct layers:

1. The four individual NP cases and their exact combined formulation.
2. Structural lemmas for feasible resource-preserving reallocations and Pareto-positive gains.
3. Finite five- and six-machine stability theorems with exact certificate archives.
4. Stronger recovery and arbitrary-size conjectures that are not implied by the finite theorems.

The exact NP-1 through NP-4 definitions are being recovered into the case register. Until those authoritative statements are committed, their labels are placeholders and the combined theorem is not treated as closed.

## Core finite model

The recorded machine model uses states
\[
S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\},
\qquad H=(0,0,3,4,6,7),
\]
with positive weights and resource-preserving coalition moves. A move is Pareto-positive when its two weighted coordinate gains lie in
\[
\mathcal P=\{(a,b):a\ge0,\ b\ge0,\ a+b>0\}.
\]

The finite theorem records the implication
\[
\text{4-stability}\implies
\left(\forall |T|=3,\ G_T^0\le0\right)
\lor
\left(\forall |U|=3,\ G_U^1\le0\right),
\]
for the declared finite machine model. The exact operational definition of the triple-gain notation must remain attached to its case-specific proof.

## Recorded finite results

- **Five machines:** 53,130 unordered configurations; 29,403 stored Motzkin proof objects; reported independent semantic audit closure.
- **Six machines:** 230,230 unordered configurations; 153,263 integer Motzkin certificates; 949,673 expanded OPT[M] pairs reported fully covered by the exact certificate archive.

These are historical audit results reported in the research record. The five-machine canonical manifest, exact integrity verifier, semantic verifier, and raw semantic replay log are now committed. The five-machine compressed certificate archive is still absent. The six-machine archives and manifest are also absent; only the verifier source and result ledger are committed. The result summaries therefore do not yet make a fresh clone fully reproducible.

## Important non-claim

The finite disjoint-triple stability implication is not the stronger single-reallocation Recovery Lemma. The latter asks for one feasible reallocation that attains the required coordinatewise gain threshold in both coordinates, and remains open.

## Repository map

- [Mathematical model](theory/model.md)
- [Threshold / exchange-graph interpretation](theory/threshold-exchange-graph-interpretation.md) (conjectural structural reading; separate from the proof)
- [Four NP cases](cases/README.md)
- [Combined formulation](combined/README.md)
- [Five-machine result](finite-results/five-machine/README.md) (manifest imported; compressed proof archive pending)
- [Six-machine result](finite-results/six-machine/README.md)
- [Verification protocol](verification/README.md)
- [Open problems](open-problems/README.md)

## Evidence policy

Every result must identify its exact scope, proof object, input hashes, verifier, command, and raw output. A solver status, timeout, failed rational recovery, or unverified certificate is not a conclusion.

Disposition:
- PASS — all required premises and certificates are independently checked.
- FAIL — an exact counter-witness refutes the claim.
- ABSTAIN — an obligation, input, mapping, or verification step remains unresolved.

**Standing rule:** collapse the labels, verify the witness, abstain on doubt.
