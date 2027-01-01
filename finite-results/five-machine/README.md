# Five-machine finite theorem

## Model and universe

- State set: \(S=\{(r,s)\in\mathbb Z^2:0\le r\le s\le5\}\), with 21 states.
- Payoff: \(H=(0,0,3,4,6,7)\).
- Unordered configurations: \(\binom{21+5-1}{5}=\binom{25}{5}=53,130\).

## Archive partition

| Certificate class | Configurations |
|---|---:|
| UNCOND_2 | 39,371 |
| LEMMA1_2 | 5,421 |
| UNIV_3 | 2,636 |
| NO_OPPOSING_MARGINAL | 1,436 |
| MOTZKIN | 4,266 |
| **Total** | **53,130** |

## Independently replayed archive-integrity audit

The source files were retrieved from the research Library and audited in the current session. The new repository verifier at verification/verify_5m_archive_integrity.py independently:

- regenerated the full lexicographic universe of 53,130 unordered five-machine multisets;
- checked every manifest index-to-multiset mapping;
- checked every archive index-to-multiset mapping and category against the manifest;
- rejected duplicate or missing indices;
- checked all 29,403 stored Motzkin vector identities exactly over the integers;
- checked 4,465 branch records and their stage counts;
- checked all 29,403 proof-object counts by stage;
- checked positive integer multipliers, row-vector dimensions, weak/strict row-side tags, maximum support 6, and maximum coefficient 1,293.

Reported/replayed counts:

| Stage | Branches | Stored proof objects |
|---|---:|---:|
| S1 | 1,116 | 1,116 |
| S2A | 3,092 | 25,732 |
| S2B | 246 | 2,392 |
| S3 | 11 | 163 |
| **Total** | **4,465** | **29,403** |

The old 1,103-proof discrepancy is reconciled: these were partial Stage 2A attempts not serialized when 246 branches proceeded to complete Stage 2B refutations.

### Trust boundary

This replay establishes archive/manifest consistency and the exact arithmetic identities of the stored Motzkin combinations. It does **not** independently establish that every metadata tag is a semantically valid inequality for the underlying model, nor does it reproduce the full generator/search completeness proof. A separate semantic audit is required for those obligations.

## Exact source artifact hashes

These hashes identify the two source artifacts retrieved and checked. The files are not yet copied into this Git repository; retain the original source files when publishing a fully self-contained release.

| Source file | Bytes | SHA-256 |
|---|---:|---|
| manifest_5m.csv | 3,131,280 | 3929c09eee54ffc8d6e18864a6f5d3654d47ee3f62f94f2736d5efddbcd50372 |
| certificates_5m.jsonl.gz | 879,232 | 92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f |

The Library archive appeared with a duplicate-safe filename. Its bytes were checked under that filename; the canonical filename above is the intended release name.

## Reproducibility command

Place the exact source files in the same directory and run:

    python verification/verify_5m_archive_integrity.py --manifest path/to/manifest_5m.csv --archive path/to/certificates_5m.jsonl.gz

The archive is not yet committed here, so a fresh clone still requires those source artifacts before it can replay the audit.
