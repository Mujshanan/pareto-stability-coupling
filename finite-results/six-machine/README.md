# Six-machine finite theorem

## Model and universe

- State set: \(S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\}\), with 21 states.
- Payoff: \(H=(0,0,3,4,6,7)\).
- Unordered configurations:
  \[
  \binom{21+6-1}{6}=\binom{26}{6}=230,230.
  \]

## Reported exhaustive classification

| Class | Count |
|---|---:|
| Filter-eliminated forced-order witnesses | 206,479 |
| Surviving configurations with expanded OPT[M] pairs | 20,948 |
| TRUE_EMPTY zero-canonical-OPT configurations | 979 |
| NONZERO_ALL_NEG_PREFIX configurations | 1,824 |
| HAS_EXPANDED_OPT zero-canonical cross-references | 786 |
| **Total** | **230,230** |

The three zero-canonical categories total 3,589. The 786 HAS_EXPANDED_OPT configurations cross-reference exact certificate records; the other 2,803 are classified without a surviving expanded pair.

## Reported exact certificate totals

- 153,263 integer Motzkin certificates.
- 949,673 expanded Lemma-1-compatible OPT[M] pairs, reported 100% covered.
- Maximum support: 7.
- Maximum integer coefficient: 1,510.
- The independent verifier reportedly uses only the Python standard library and exact fractions.Fraction arithmetic.
- Reported run time: 17.37 seconds, with zero failures.
- Three deliberate corruptions (coefficient, support vector, and row tag) were reportedly rejected.

## Archive hashes

| File | Bytes | SHA-256 |
|---|---:|---|
| filter_eliminated_6m.csv.gz | 961,213 | 6d3cc9c51347908154c54443dafd0014637e5ccc2ee1f2d3cffcae1d8f342a94 |
| zero_opt_6m.jsonl.gz | 50,225 | b251416272e83f796ac4e7836fc8bc7f856eb217a51f7fccddac2055e260bff2 |
| certificates_6m.jsonl.gz | 1,674,131 | a8a11cdc393abfa684c52bb34f60c5b0dbacb5210eaf2276eb26f6c4cf35dfb |

The archive also requires manifest_6m.json, which records file hashes, byte sizes, counts, and the OPT[M] table.

## Proof architecture

1. Derive valid universal weak/strict premise rows from positivity, Lemma 1 ordering, and feasible two- or three-machine moves.
2. Rebuild OPT[M] and check weak-majorization exhaustiveness for \(M=0,\ldots,15\).
3. Use compatible orderings and Abel summation to transfer raw triple gains to OPT[M] majorants.
4. Refute every expanded pair using exact integer Motzkin combinations.
5. Classify zero-canonical cases by exact recomputation of emptiness or nonpositive Abel prefixes.
6. Verify the configuration partition, archive hashes, certificate identities, and negative controls independently.

## Scope and non-claims

The result is for the declared six-machine model, state space, payoff, positive weights, and disjoint complementary triple obstruction. It does not prove an arbitrary-machine-count theorem, the overlapping-triple case, a single four-machine reallocation achieving the original gain threshold, the stronger Recovery Lemma, or a theorem for arbitrary payoff maps or state spaces.

The OPT[M] triples are algebraic majorants used in the weighted inequality argument. They need not themselves be feasible coalition reallocations. The bridge is weak majorization plus rearrangement/Abel summation, followed by certificates built from universally valid stability/order premises.

## Exploratory H-family controls

A separate report records six completed payoff-profile control scans and a baseline depth-3 core inspection. The results are exploratory and have not been independently replayed; the ordinary linear profile timed out and remains ABSTAIN. See [H-family-control-scan.md](H-family-control-scan.md) for the counts, convexity correction, counting ambiguities, and required source artifacts. This note does not upgrade the universal six-machine theorem claim.

## Reproducibility state in this repository

**Summary transferred; source artifacts not yet imported.** The current repository does not yet contain the archive, manifest, verifier script, or raw run log. A fresh clone cannot reproduce the reported PASS yet. The authoritative files to import are listed in the verification directory.
