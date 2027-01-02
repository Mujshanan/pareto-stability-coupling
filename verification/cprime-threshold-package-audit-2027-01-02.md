# C' package replay audit — 2027-01-02

## Disposition

**ABSTAIN on integration with the repository's existing finite-model theorem.** The uploaded package is internally auditable and several checks were independently executed below, but its payoff function is not the payoff function currently declared in the repository's main README. This note records the evidence without merging the two models.

## Artifact identity

- Archive: `cprime_x5f_threshold_x5f_certificate_x5f_package.zip`
- Size: 14,877,343 bytes
- SHA-256 recomputed from the uploaded archive: `0eb6cefd4b4502f536224d8d46b03fe232acc5dd0c62b8806d616b2337e49feb`
- The recomputed digest matches the digest recorded in the archive commit metadata.
- Archive contains 29 entries, including the candidate manifest, 13 nonempty assignment donor files, witness certificate, replay/audit scripts, mutation tests, reports, and SHA256SUMS.

## Model-scope mismatch — blocking issue

The package defines
```
H_a(t) = base[t] + a * ind[t]
base = (0, 0, 1, 3, 6, 10)
ind  = (0, 1, 1, 1, 1, 1)
C'   = ((0,0),(1,1),(1,3),(2,5),(5,5),(5,5))
```

The repository's main README currently declares the finite machine model
```
H = (0, 0, 3, 4, 6, 7)
```

These payoff functions are not identical as written. No equivalence map or theorem transfer is supplied in this package. Therefore the C' threshold certificate must not be cited as a result for the repository's currently declared model until that correspondence is proved or the theorem statement is explicitly scoped to the package's parameterized payoff family.

## Checks executed against the uploaded archive

All commands below were run from the extracted package directory.

| Check | Result |
|---|---|
| `audit_cprime_manifest.py` | PASS — 14 canonical assignments, 4,657 candidate pairs |
| `audit_cprime_verifier_soundness.py` | PASS — 4,657 records, 143,576 leaves; 4,404 VERIFIED_NEW and 253 VERIFIED_TRANSFER |
| `verify_cprime_witness.py` | PASS — witness `lambda=[2,5,5,5,5,5]`, interval `(5/2,3)`; 23,024 four-machine moves enumerated |
| `test_cprime_manifest_mutations.py` | PASS — tested corruptions rejected |
| `test_cprime_verifier_mutations.py` | PASS — tested corruptions rejected |
| `verify_cprime_solver_output.py cprime_solve_donor_013.jsonl` | PASS — 45 records/pairs and 2,929 leaves exactly replayed |

The manifest audit also reports the 14 assignment pair counts:
`012:0, 013:45, 014:120, 023:126, 024:336, 034:624, 045:480, 123:280, 124:520, 134:676, 145:364, 234:624, 245:336, 345:126`.
These sum to 4,657.

## Not yet executed

- Full exact replay: `verify_cprime_complete.py` was not completed.
- Exact replay of the remaining 12 assignment donor files has not been established by this run.
- No CI/workflow result is claimed.
- No model-equivalence proof to `H=(0,0,3,4,6,7)` is claimed.

The verifier-soundness audit checks the declared record/leaf metadata invariants across the archive; it is not a substitute for recording a successful full exact replay of every leaf.

## Mathematical claim as scoped by the package

For the package's own parameterized payoff family and the stated C' configuration, the package claims:
- no 4-stable opposing pair for (1\le a\le5/2);
- an explicit 4-stable opposing-pair witness for (5/2<a<3);
- hence threshold infimum (5/2), with no witness at (a=5/2).

The witness verifier independently passed. The lower-bound exclusion remains pending full exact replay of all assignment files in this audit record.

## Next acceptance gates

1. Complete `verify_cprime_complete.py` and retain its raw output.
2. Verify all packaged file hashes from `SHA256SUMS`.
3. Resolve the payoff-model mismatch: prove an exact transformation, or state a separate theorem for (H_a).
4. Only then promote the C' threshold result into the repository's main theorem index.

**Current status: ABSTAIN on global theorem integration; partial package checks PASS.**
