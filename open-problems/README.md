# Open problems and claim boundaries

## 1. Pareto Separation Conjecture

The exact six-machine statement for the parameterized payoff
\(H_a=(0,a,a+1,a+3,a+6,a+10)\), the Pareto-positive cone, the opposing disjoint-triple predicate, and the global threshold \(a_{\mathrm{opp}}=5/2\) are frozen in [separation-conjecture.md](separation-conjecture.md).

The upper witness is exact for every \(5/2<a<3\). The arbitrary-weight exclusion for the 15 \(K_{pq}\) core types and the exact two-core/filler result are restricted theorems. The unrestricted global lower bound remains **OPEN / ABSTAIN**: arbitrary non-chain configurations and arbitrary positive real weight vectors are not classified. The prior equal-weight chain scan and bounded integer-weight search do not supply that missing universal proof.

## 2. Four NP cases and combined theorem

**Status: definitions not yet imported.** Recover the authoritative NP-1 through NP-4 statements, their hypotheses, and the intended combined logical form. Do not infer these from the five- or six-machine theorem.

## 3. Single-reallocation Recovery Lemma

Given disjoint triples \(A,B\) with opposing positive coordinate gains, determine whether there is one feasible four-machine reallocation inside \(A\cup B\) achieving the required coordinatewise threshold. Both coordinates must be achieved by the same move.

This is stronger than the finite disjoint-triple stability implication. Convex combinations of move vectors are not sufficient: a winning convex combination need not contain a winning individual move.

## 4. Overlapping triples and larger machine counts

The six-machine exhaustive theorem treats disjoint complementary triples. Overlapping triples and arbitrary \(n\) require separate treatment. A proof for the disjoint finite case cannot be promoted to these settings without a reduction.

## 5. Conceptual proof

Extract a human-readable argument from the finite certificate architecture. The key ingredients to isolate are:

- universal validity of weak and strict premise rows;
- Lemma 1 ordering constraints;
- OPT[M] weak-majorization;
- rearrangement and Abel summation;
- exact Motzkin infeasibility for the remaining finite pairs.

The conceptual proof must retain the same quantifiers and scope as the finite theorem.

## 6. Reproducibility release

Transfer the five- and six-machine archives, manifests, verifiers, raw logs, and hashes into this repository. Then replay the checks from a clean checkout and record commit-specific results.
