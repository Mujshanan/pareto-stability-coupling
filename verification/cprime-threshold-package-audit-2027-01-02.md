# C' package replay audit — 2027-01-02

## Disposition

**Package exclusion and witness certificates: exact replay PASS. Integration with the repository's existing finite-model theorem: ABSTAIN.** The uploaded package's payoff function differs from the payoff function currently declared in the repository's main README. The package result must remain separately scoped until the model correspondence is resolved.

## Artifact identity

- Archive: `cprime_x5f_threshold_x5f_certificate_x5f_package.zip`
- Size: 14,877,343 bytes
- SHA-256 recomputed from the uploaded archive: `0eb6cefd4b4502f536224d8d46b03fe232acc5dd0c62b8806d616b2337e49feb`
- The digest matches the digest recorded in the archive commit metadata.
- All 28 entries listed in `SHA256SUMS` pass `sha256sum -c SHA256SUMS`.

## Model-scope mismatch — blocking issue

The package defines
```
H_a(t) = base[t] + a * ind[t]
base = (0, 0, 1, 3, 6, 10)
ind  = (0, 1, 1, 1, 1, 1)
C'   = ((0,0),(1,1),(1,3),(2,5),(5,5),(5,5))
```

The repository's main README currently declares
```
H = (0, 0, 3, 4, 6, 7)
```

These payoff functions are not identical as written. No equivalence map or theorem transfer is supplied in this package. Therefore the C' threshold certificate must not be cited as a result for the repository's currently declared model until that correspondence is proved or the theorem statement is explicitly scoped to the package's parameterized payoff family.


### Direct sign-separation witness

The mismatch is not merely a choice of additive or linear normalization. At \(a=5/2\), consider the legal two-machine first-coordinate reallocation
\[
((0,5),(2,5))\longrightarrow((1,5),(1,5)).
\]
Both coordinate totals are conserved and every state satisfies \(0\le r\le s\le5\). For equal machine weights, its first-coordinate gain is
\[
2H(1)-H(0)-H(2)=-3
\]
under the repository's fixed \(H=(0,0,3,4,6,7)\), but
\[
2H_{5/2}(1)-H_{5/2}(0)-H_{5/2}(2)=\tfrac32
\]
under the package payoff. Thus even the sign of a legal resource-preserving move changes. The two payoff models cannot be silently identified for Pareto-stability purposes. (In a four-machine setting this move can be padded by two unchanged machines.)

## Checks executed against the uploaded archive

All commands were run from the extracted package directory.

| Check | Result |
|---|---|
| `sha256sum -c SHA256SUMS` | PASS — all 28 listed files match |
| `audit_cprime_manifest.py` | PASS — 14 canonical assignments, 4,657 candidate pairs |
| `audit_cprime_verifier_soundness.py` | PASS — 4,657 records, 143,576 leaves; 4,404 VERIFIED_NEW and 253 VERIFIED_TRANSFER |
| `verify_cprime_witness.py` | PASS — witness `lambda=[2,5,5,5,5,5]`, interval `(5/2,3)`; 23,024 four-machine moves enumerated |
| `test_cprime_manifest_mutations.py` | PASS — tested corruptions rejected |
| `test_cprime_verifier_mutations.py` | PASS — tested corruptions rejected |
| Exact replay of all 13 donor files | PASS — all 4,657 records and 143,576 leaves independently replayed |

### Exact replay detail

The exact verifier `verify_cprime_solver_output.py` was run on each donor file. The 134 donor, which contains 676 records, was divided into 34 consecutive, disjoint chunks of 20 records (last chunk 16); every chunk passed, and concatenating the chunks reproduces the original donor file byte-for-byte at the line level.

| Assignment | Records | Exact leaves replayed |
|---|---:|---:|
| 013 | 45 | 2,929 |
| 014 | 120 | 5,508 |
| 023 | 126 | 3,062 |
| 024 | 336 | 4,042 |
| 034 | 624 | 23,437 |
| 045 | 480 | 8,704 |
| 123 | 280 | 12,044 |
| 124 | 520 | 7,556 |
| 134 | 676 | 29,542 |
| 145 | 364 | 5,446 |
| 234 | 624 | 22,486 |
| 245 | 336 | 4,354 |
| 345 | 126 | 14,466 |
| **Total** | **4,657** | **143,576** |

The monolithic `verify_cprime_complete.py` invocation exceeded the execution time limit. This is recorded as a runtime limitation, not a failed certificate. Complete exact replay was instead obtained by running the exact record verifier across every donor, splitting only assignment 134 into disjoint verified chunks. The separate manifest audit establishes the expected 4,657-pair coverage, and the verifier audit checks the archive's record/leaf metadata.

## Mathematical claim as scoped by the package

The repository now records this as a separate model and theorem scope in [the parameterized C' model note](../theory/cprime-parameterized-model.md). The fixed-payoff model in `theory/model.md` remains unchanged.

For the package's own parameterized payoff family and the stated C' configuration, the package claims:
- no 4-stable opposing pair for (1\le a\le5/2);
- an explicit 4-stable opposing-pair witness for (5/2<a<3);
- hence threshold infimum (5/2), with no witness at (a=5/2).

The upper witness and all supplied lower-bound exclusion records have now passed exact replay. This establishes the package's finite certificate result under its own encoded model. It does not establish equivalence to the repository's separate fixed payoff model.

## Next acceptance gates

1. **Completed:** state the package's model definition and theorem scope in a separate repository note; do not alter the fixed-payoff model.
2. If a result for the fixed payoff is desired, prove an exact model correspondence or solve that payoff model independently.
3. Keep the C' threshold result indexed as a separate parameterized-model theorem; do not promote it as a theorem about the fixed payoff.

**Current status: C' package certificate PASS; separate H_a theorem recorded; transfer to the fixed-payoff model ABSTAIN.**
