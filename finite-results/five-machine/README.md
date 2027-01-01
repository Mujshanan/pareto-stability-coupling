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

## Independently replayed archive and semantic audits

The source files were retrieved from the research Library and audited in the current session. The repository now contains two independent layers:

1. verification/verify_5m_archive_integrity.py — canonical partition, manifest/archive mapping, and exact Motzkin identity checks.
2. verification/verify_5m_semantic_archive.py — reconstruction of all stored premise rows from the finite model, including feasible move/resource checks, branch weight-order checks, OPT[M] targets, and exact Motzkin identities.

The integrity verifier:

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

### Semantic replay

The semantic verifier was executed on the source archive and returned PASS in 4.39 seconds (Python 3.13.5). It reconstructed 100,785 premise rows:

| Premise kind | Side A | Side B |
|---|---:|---:|
| lemma1 | 4,884 | 0 |
| move_coupled_weak | 9,015 | 0 |
| move_equal | 4,297 | 0 |
| move_single | 39,205 | 0 |
| order | 2,117 | 0 |
| move_coupled_strict | 0 | 1,204 |
| move_dom_strict | 0 | 5,612 |
| pos | 0 | 6,144 |
| triple_opt | 0 | 28,307 |

Raw replay output is preserved in verification/five_machine_semantic_replay.log. The trust boundary remains important: the semantic verifier validates every stored row and proof object, but does not by itself establish completeness of exporter search over all branches or the OPT-to-raw-feasible-witness reduction.

### Trust boundary

This replay establishes archive/manifest consistency and the exact arithmetic identities of the stored Motzkin combinations. It does **not** independently establish that every metadata tag is a semantically valid inequality for the underlying model, nor does it reproduce the full generator/search completeness proof. A separate semantic audit is required for those obligations.

## Exact source artifact hashes

These hashes identify the two original source artifacts retrieved and checked. The manifest has now been committed in this repository as an LF-normalized CSV copy; its Git blob SHA is f6bbae7cf73826aa542b81e7363aa5a1d58b8ce3 and its committed text is 3,078,149 bytes. The original Library manifest used CRLF line endings, so its original SHA-256 below is not the hash of the normalized GitHub copy. The compressed proof archive is not yet committed.

| Source file | Bytes | SHA-256 |
|---|---:|---|
| manifest_5m.csv (original CRLF) | 3,131,280 | 3929c09eee54ffc8d6e18864a6f5d3654d47ee3f62f94f2736d5efddbcd50372 |
| manifest_5m.csv (committed LF copy) | 3,078,149 | eca129e3820dfd4253968e2b66cce10749135000b19ddfefcac97125866ad7a7 |
| certificates_5m.jsonl.gz (original source) | 879,232 | 92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f |

The Library archive appeared with a duplicate-safe filename. Its bytes were checked under that filename; the canonical filename above is the intended release name.

## Reproducibility command

Place the exact source files in the same directory and run:

    python verification/verify_5m_archive_integrity.py --manifest path/to/manifest_5m.csv --archive path/to/certificates_5m.jsonl.gz

The archive is not yet committed here, so a fresh clone still requires those source artifacts before it can replay the audit.
