# Overlap-one support pairs in five-machine Motzkin certificates

**Date:** 2 January 2027  
**Scope:** exact structural extraction from the supplied five-machine certificate archive; not a proof of exporter completeness or of the global five-machine theorem.

## Archive and verifier

Source archive SHA-256:

`92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`

The verifier traverses all 53,130 records, including 4,266 MOTZKIN records, 4,465 branches, and 29,403 proof objects. For each proof object it checks the exact integer identity

```
sum(coeff * row for row in A and B) = (0, 0, 0, 0, 0).
```

All 29,403 identities pass.

## Extraction rule

Within each proof object, pair every B-side `triple_opt` row with every B-side `move_dom_strict` or `move_coupled_strict` row, provided both supports have size three and their coordinate labels differ. The `triple_opt` support is `Q_ord`; the strict-move support is `Q`.

The support-intersection counts are:

| Support intersection | Pair occurrences | Distinct configurations |
|---|---:|---:|
| One machine | 803 | 383 |
| Two machines | 1,919 | 634 |
| Three machines (identical support) | 291 | 194 |

For intersection size one, all **30/30** possible ordered pairs of three-subsets of five machine labels occur. There are 665 deduplicated record/support/coordinate/kind keys and 62 distinct support/coordinate/kind patterns.

The 803 overlap-one pair occurrences split as follows:

| Branch stage | Direction | Strict row kind | Occurrences |
|---|---|---|---:|
| S2A | coordinate 0 → coordinate 1 | `move_dom_strict` | 622 |
| S2B | coordinate 1 → coordinate 0 | `move_coupled_strict` | 154 |
| S2B | coordinate 1 → coordinate 0 | `move_dom_strict` | 24 |
| S3 | coordinate 0 → coordinate 1 | `move_dom_strict` | 3 |

## Interpretation

The stored certificates cover the complete ordered overlap-one support-pair family. They do **not** show that opposing triple supports always intersect in exactly one machine: the same extraction finds 1,919 overlap-two and 291 identical-support pair occurrences. These are certificate-row incidences, not counts of distinct theorems or independent counterexamples.

This is an archive-level structural result. It does not recover the original `UNIV_3` classifier, prove the generator's enumeration complete, or reduce the 419 records still uneliminated by the separate exact necessary-stability audit. Those 419 are not certified stable. P2-09 remains PARTIAL / OPEN.

## Replay artifacts

The local replay bundle contains the verifier, report, and source archive:

- Bundle SHA-256: `648a7d296400f03ed36a48f789c8bd07b7c5671578406a72e113617e527b5d47`
- Verifier SHA-256: `e8423e4ae4dba3399c76465ac31547545864d1e056cea0e36c6d430e56e589ad`
- JSON report SHA-256: `2921a4badd4f1683e8be2e5738abaaaca1be261ca70bc4b781f69fb219591efe`

The source archive is not copied into this repository by this documentation-only update. A fresh clone requires the exact archive above before replay.
