# Verification protocol

## Five-machine archive

The committed verifier source is verification/verify_5m_archive_integrity.py. It was executed against the exact five-machine source files retrieved from the Library on 2027-01-01.

Source artifact identities:

| File | Bytes | SHA-256 |
|---|---:|---|
| manifest_5m.csv | 3,131,280 | 3929c09eee54ffc8d6e18864a6f5d3654d47ee3f62f94f2736d5efddbcd50372 |
| certificates_5m.jsonl.gz | 879,232 | 92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f |

Replayed results:

- 53,130 / 53,130 manifest and archive indices matched the canonical multiset universe.
- All five category counts matched exactly.
- 4,465 Motzkin branches were counted by stage.
- 29,403 stored Motzkin proof objects passed exact integer identity checks.
- Maximum support was 6; maximum coefficient was 1,293.

Run once the source files are available locally:

    python verification/verify_5m_archive_integrity.py --manifest path/to/manifest_5m.csv --archive path/to/certificates_5m.jsonl.gz

Trust boundary: this verifier checks the canonical partition, archive/manifest mapping, metadata row-side type classification, and exact linear identities. It does not independently prove that each tagged row is semantically valid for the mathematical model or establish completeness/soundness of the archive generator. The manifest is now committed at finite-results/five-machine/manifest_5m.csv. The compressed certificate archive is still absent, so a fresh clone cannot replay this result until certificates_5m.jsonl.gz is imported.



### Five-machine semantic replay

The semantic verifier source is verification/verify_5m_semantic_archive.py. It was run against the exact source certificate archive (SHA-256 92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f) under Python 3.13.5.

Result: PASS in 4.39 seconds.

- 56 nonincreasing triples checked for OPT[M] weak-majorization exhaustiveness.
- 53,130 canonical configurations checked.
- 4,465 branch records checked.
- 29,403 Motzkin identities checked exactly.
- 100,785 premise rows reconstructed and checked from their metadata.
- Exact resource conservation checked on every stored 2M/3M move row.
- Branch weight-order constraints, Lemma-1 rows, OPT[M] membership, and strict/weak row kinds checked.

The raw replay is preserved in verification/five_machine_semantic_replay.log. The separate archive-integrity replay is preserved in verification/five_machine_integrity_replay.log.

The trust boundary remains: this validates the stored archive's row semantics and proof identities; it does not independently prove the exporter searched every possible branch or establish the OPT-to-raw-feasible-witness reduction. The compressed archive itself is not committed yet, so a clean clone still cannot replay the audit without importing it.

## Six-machine archive

The committed verifier source is verification/verify_6m_archive.py. The full replay package still requires:

- manifest_6m.json
- filter_eliminated_6m.csv.gz
- zero_opt_6m.jsonl.gz
- certificates_6m.jsonl.gz
- a raw stdout/stderr log recording Python version, command, elapsed time, and exit status.

After placing the archive and manifest in the verification directory, run from the repository root:

    python verification/verify_6m_archive.py verification/

Or run from the verification directory:

    cd verification && python verify_6m_archive.py .

The expected checks are hashes and sizes, the full 230,230-configuration partition, all filter witnesses, zero-canonical classifications, OPT[M] weak-majorization exhaustiveness, all 153,263 Motzkin certificates, coverage of all 949,673 expanded pairs, and three deliberate negative controls.

### Hardening implemented in the committed verifier

The committed source now:

1. Rejects repeated or overlapping configuration indices in the filter and certificate records.
2. Checks the configuration-index range.
3. Checks exactly six valid machine states in canonical state order.
4. Tracks zero-OPT record indices separately and rejects duplicate zero-OPT rows.
5. Rejects unknown certificate levels and scopes.
6. Checks the expected 20,948 certificate-bearing configurations and cross-checks all 786 zero-canonical certificate references against the certificate archive.
7. Checks all 3,589 zero-OPT records and the final 230,230-index partition.

### Remaining verification obligations

- Confirm the exact exporter definition of config_idx and, if it is a fixed lexicographic enumeration, independently recompute the index-to-multiset mapping. The current verifier checks index range, uniqueness, partition coverage, and canonical state order; it does not yet reconstruct the exporter's index formula.
- Compare every expected per-class count against manifest fields once the authoritative manifest is imported.
- Execute the committed verifier against the exact archive from a clean checkout.
- Preserve the verifier's raw output, Python version, elapsed time, exit code, and input hashes.

## Exact arithmetic and trust boundary

- Use integer or rational certificate coefficients only.
- Reconstruct every premise row from the configuration and declared move rules; do not trust row labels supplied by the archive.
- Require positive Motzkin multipliers and at least one strict premise row.
- Check the exact vector identity in the appropriate dimension.
- Check certificate coverage independently of certificate validity.
- Run deliberate mutations of coefficients, support vectors, row tags, and configuration identifiers.
- Record the precise command, runtime, interpreter version, hashes, and exit code.

## Status convention

- PASS: all input identities, premise semantics, certificate identities, branch coverage, and configuration partition checks pass.
- FAIL: a valid exact counterexample or malformed certificate demonstrates a claim failure.
- ABSTAIN: missing inputs, incomplete enumeration, an unresolved branch, an unverified map, a timeout, or a verifier limitation.

No solver status or unverified output may upgrade ABSTAIN to PASS.
