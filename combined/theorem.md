# Combined NP theorem — formalization template

**Status: OPEN / NOT YET TRANSCRIBED.** The four source formulations are not yet present in this repository. This file is a proof template, not a theorem claim.

## Definitions to import

Let \(C_k(x)\) denote the exact hypothesis defining NP-\(k\), and let \(Q_k(x)\) denote its exact conclusion, for \(k=1,2,3,4\). These predicates must be defined in the corresponding case records.

## Coverage obligation

Prove the exact case-cover statement intended by the original project. For an exhaustive disjunction, this would be
\[
\forall x\in\mathcal X,\quad C_1(x)\lor C_2(x)\lor C_3(x)\lor C_4(x).
\]
Do not assume this is the intended connective until the source formulations are recovered.

## Branch implications

For each \(k\), prove
\[
\forall x\in\mathcal X,\quad C_k(x)\implies Q_k(x).
\]

## Combined conclusion

State the desired conclusion only after establishing whether the original combined version is a conjunction, disjunction, implication, or an exhaustive case-split theorem. Prove the logical assembly explicitly.

## Exclusions

The five- and six-machine finite stability results in this repository are separate results unless the NP-case definitions explicitly identify them. The single-reallocation Recovery Lemma remains a separate open problem.
