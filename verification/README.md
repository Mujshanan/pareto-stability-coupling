# Verification protocol

## Six-machine archive

The independently reported six-machine verification package consists of:

- manifest_6m.json
- filter_eliminated_6m.csv.gz
- zero_opt_6m.jsonl.gz
- certificates_6m.jsonl.gz
- verify_6m_archive.py
- a raw stdout/stderr log recording Python version, command, elapsed time, and exit status.

Expected command:

    python verify_6m_archive.py .

The verifier is intended to check hashes and sizes, the full 230,230-configuration partition, all filter witnesses, zero-canonical classifications, OPT[M] weak-majorization exhaustiveness, all 153,263 Motzkin certificates, coverage of all 949,673 expanded pairs, and three deliberate negative controls.

## Verifier hardening required before repository PASS

The supplied verifier draft should be strengthened before it is committed as the authoritative checker:

1. Reject a repeated config_idx while reading filter_eliminated_6m.csv.gz; checking only the final set cardinality is insufficient to rule out a duplicate replacing a missing record.
2. Check 0 <= config_idx < 230230 at every input record.
3. Check that each record contains exactly six valid states and that states are in the declared canonical order.
4. Recompute the canonical multiset index from the complete ordered universe and check the index-to-ms correspondence for filter, certificate, and zero-OPT records.
5. Track zero-OPT record indices separately, so duplicate HAS_EXPANDED_OPT cross-reference rows cannot pass unnoticed.
6. Reject unknown certificate levels explicitly; accept only 2M and 23M.
7. Check that the number of filter, certificate, and zero-OPT records agrees with the manifest's per-class counts, not only the combined partition.

These are verifier-completeness checks. Their absence does not show that the archive is wrong; it means the exact partition claim is not yet fully guarded by the supplied implementation.

## Exact arithmetic and trust boundary

- Use integer or rational certificate coefficients only.
- Reconstruct every premise row from the configuration and the declared move rules; do not trust row labels supplied by the archive.
- Require positive Motzkin multipliers and at least one strict premise row.
- Check the exact vector identity in Q^6.
- Check certificate coverage independently of certificate validity.
- Run deliberate mutations of coefficients, support vectors, row tags, and configuration identifiers.
- Record the precise command, runtime, interpreter version, hashes, and exit code.

## Status convention

- PASS: all input identities, premise semantics, certificate identities, branch coverage, and configuration partition checks pass.
- FAIL: a valid exact counterexample or malformed certificate demonstrates a claim failure.
- ABSTAIN: missing inputs, incomplete enumeration, an unresolved branch, an unverified map, a timeout, or a verifier limitation.

No solver status or unverified output may upgrade ABSTAIN to PASS.
