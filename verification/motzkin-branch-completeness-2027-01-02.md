# Exact MOTZKIN branch-order completeness audit

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The 4,266 archived `MOTZKIN` records contain 4,465 stored branches. An independent exact enumerator reconstructs the canonical branch orders from the Lemma-1 weight cone:

1. Incomparable payoff vectors ((H(r_i),H(s_i))) force equal weight classes.
2. Strict componentwise dominance orders the corresponding weight classes.
3. Permutations of identical machine states are quotiented by a canonical increasing-index order.
4. Enumerate every linear extension of the resulting precedence constraints.

The generated branch-order set matches the archive exactly on every record:

- 4,266 / 4,266 records match.
- 4,465 / 4,465 stored branch orders match.
- Zero missing branches, extra branches, or duplicate branch orders.
- Branch-count distribution: 4,118 records with one branch; 104 with two; 37 with three; 7 with four.

This closes the branch-order enumeration check for the stored `MOTZKIN` category under the reconstructed canonicalization rule. The separate semantic verifier checks the stored rational proof rows and identities.

## Scope boundary

The original exporter source remains unrecovered. This is an independent reconstruction of its branch-order rule, not proof that every archive category or every upstream classification step is complete. The `UNIV_3` classifier semantics and the OPT-to-raw-feasible-witness bridge remain separate obligations; global theorem transfer remains open.

## Replay

```bash
python verify_motzkin_branch_completeness.py \
  --archive certificates_5m.jsonl.gz \
  --output motzkin_branch_completeness_replay.json
```

Local exact replay: **PASS**. Verifier SHA-256: `acff705fdf5c9ba3b21ab4022827c49d29161ebc7a97f0eb2ba29c3eba6f9891`. Replay SHA-256: `dd5a28f431aee39922d072a1f2a64b5f04434caad259fd7926d55d9c6c18ccf5`.