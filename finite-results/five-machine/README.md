# Five-machine finite theorem

## Model and universe

- State set: \(S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\}\), with 21 states.
- Payoff: \(H=(0,0,3,4,6,7)\).
- Unordered configurations: \(\binom{21+5-1}{5}=\binom{25}{5}=53,130\).

## Reported archive partition

| Certificate class | Configurations |
|---|---:|
| UNCOND_2 | 39,371 |
| LEMMA1_2 | 5,421 |
| UNIV_3 | 2,636 |
| NO_OPPOSING_MARGINAL | 1,436 |
| MOTZKIN | 4,266 |
| **Total** | **53,130** |

## Reported certificate audit

- 29,403 stored exact Motzkin proof objects.
- 4,465 branch records across stages S1, S2A, S2B, and S3.
- Maximum support: 6.
- Maximum integer coefficient: 1,293.
- The former 1,103-proof discrepancy was reconciled: these were partial Stage 2A attempts not serialized when 246 branches proceeded to complete Stage 2B refutations.
- The reported standalone verifier and independent semantic audit passed all 53,130 configurations, with all 29,403 stored Motzkin identities checked in exact arithmetic.

## Scope

The finite theorem is the five-machine disjoint-triple local-to-global stability implication for the declared state set and payoff. It does not establish the stronger single-reallocation Recovery Lemma or an arbitrary-n theorem.

## Reproducibility state in this repository

**Summary transferred; source artifacts not yet imported.** This repository does not yet contain the five-machine manifest, archive, verifier source, raw logs, or checksums. A fresh clone cannot reproduce the reported PASS from this directory alone.

Required imports:

- manifest_5m.csv
- certificates_5m.jsonl.gz
- verify_5m_package.py
- independent_semantic_audit.py
- exact SHA-256 manifest and raw verification logs

Until these are committed and replayed from a clean checkout, treat the recorded result as a reported external audit, not a repository-local reproducibility result.
