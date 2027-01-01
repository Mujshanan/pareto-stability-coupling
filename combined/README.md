# Combined formulation

This directory records the theorem obtained by combining NP-1 through NP-4. The individual definitions are registered in the cases directory, but their authoritative hypotheses and conclusions have not yet been transferred. Consequently, the combined theorem is not yet stated as a closed proposition.

## Required logical form

The combined document must explicitly specify:

- the common configuration and weight domain;
- the four case predicates \(C_1,C_2,C_3,C_4\);
- the four case conclusions \(Q_1,Q_2,Q_3,Q_4\);
- the exact relation between them (conjunction, disjunction, implication, or exhaustive case split);
- the proof that the cases cover every admissible input;
- the proof that each branch's conclusion follows from its premises;
- the treatment of boundary, equality, and degenerate cases.

A valid combined proof may have the structure
\[
\text{admissible input}\implies
(C_1\lor C_2\lor C_3\lor C_4)
\implies\text{combined conclusion},
\]
but only if that is the actual intended case split. If the intended structure differs, write that structure instead.

## Relation to the finite machine theorems

The five- and six-machine disjoint-triple stability results are recorded under finite-results. They are important finite results in this research area, but must not be substituted for NP-1 through NP-4 unless the original case definitions explicitly identify them.

The single-reallocation Recovery Lemma is a separate, stronger target and remains open in the current research ledger.


The formal proof checklist is in [the combined theorem template](theorem.md). That file remains explicitly OPEN until the four source cases are defined and the case-cover relation is established.
