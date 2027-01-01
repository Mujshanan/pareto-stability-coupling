# Verification protocol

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

## Hardening implemented in the committed verifier

The committed source now:

1. Rejects repeated or overlapping configuration indices in the filter and certificate records.
2. Checks the configuration-index range.
3. Checks exactly six valid machine states in canonical state order.
4. Tracks zero-OPT record indices separately and rejects duplicate zero-OPT rows.
5. Rejects unknown certificate levels and scopes.
6. Checks the expected 20,948 certificate-bearing configurations and cross-checks all 786 zero-canonical certificate references against the certificate archive.
7. Checks all 3,589 zero-OPT records and the final 230,230-index partition.

## Remaining verification obligations

- Confirm the exact exporter definition of config_idx and, if it is a fixed lexicographic enumeration, independently recompute the index-to-multiset mapping. The current verifier checks index range, uniqueness, partition coverage, and canonical state order; it does not yet reconstruct the exporter’s index formula.
- Compare every expected per-class count against manifest fields once the authoritative manifest is imported.
- Execute the committed verifier against the exact archive from a clean checkout.
- Preserve the verifier's raw output, Python version, elapsed time, exit code, and input hashes.

These remaining items are distinct from the reported prior run. Until the archive and manifest are in this repository and the committed version is replayed, repository-local reproducibility remains ABSTAIN.

## Exact arithmetic and trust boundary

- Use integer or rational certificate coefficients only.
- Reconstruct every premise row from the configuration and declared move rules; do not trust row labels supplied by the archive.
- Require positive Motzkin multipliers and at least one strict premise row.
- Check the exact vector identity in \(\mathbb Q^6\).
- Check certificate coverage independently of certificate validity.
- Run deliberate mutations of coefficients, support vectors, row tags, and configuration identifiers.
- Record the precise command, runtime, interpreter version, hashes, and exit code.

## Status convention

- PASS: all input identities, premise semantics, certificate identities, branch coverage, and configuration partition checks pass.
- FAIL: a valid exact counterexample or malformed certificate demonstrates a claim failure.
- ABSTAIN: missing inputs, incomplete enumeration, an unresolved branch, an unverified map, a timeout, or a verifier limitation.

No solver status or unverified output may upgrade ABSTAIN to PASS.
