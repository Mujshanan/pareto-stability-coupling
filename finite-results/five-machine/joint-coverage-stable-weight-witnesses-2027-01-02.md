# Joint triple-move coverage: exact stable-weight witnesses

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

For each of the 386 pairwise-feasible records with no uniform single-move blocker, an exact rational weight was sought at which **no** move in the full declared three-machine replacement universe is Pareto-improving.

## Result

- 319 records: the exact average of the pairwise-polytope vertices is already a stable weight.
- 29 more records: exact rational convex combinations of vertices found by deterministic search are stable weights.
- **348 records total** have exact stable-weight witnesses.
- **38 records remain unresolved** by this witness search.
- The 41 records with uniform blockers are separate: one move blocks every feasible positive weight on each.

The witness verifier checks strict positivity and every open pairwise-ratio endpoint, then enumerates all ten supports and every ordered resource-preserving replacement triple. It uses integer/rational arithmetic throughout.

## Independent replay

```bash
python verify_joint_coverage_witnesses.py \
  --archive certificates_5m.jsonl.gz \
  --witnesses joint_coverage_stable_weight_witnesses_2027-01-02.json \
  --output joint_coverage_witness_replay.json
```

Local replay: **PASS**; 348 witnesses, 339,547 candidate moves checked, 348 strict-domain checks, zero failures.

Witness manifest SHA-256: `140808dd2d2cf334468dadb2fe9705bb5202c0fb2a4b72c24345c7d7a7a9e38f`.

Verifier SHA-256: `d7756712b0d9d491ee1a31b10af4d3b70a6515fe22a03d9b489322ba5d9f5b43`.

## What this proves—and does not prove

For each of the 348 listed records, there exists at least one strictly admissible positive weight for which no three-machine move in the declared universe is Pareto-improving. This disproves full-domain coverage by the triple moves on those records.

It does **not** show that those records are stable for every weight. It does not classify the 38 remaining records: they may be covered by a family of different moves, or may also have uncovered weights not found by this search. It does not cover four-machine moves, archive exporter completeness, or global theorem transfer.

Current partition of the 630 pairwise-feasible records:
- 203 archived stored-move blockers.
- 41 additional uniform triple blockers.
- 348 records with a stable positive-weight witness.
- 38 records unresolved.

These categories sum to 630.