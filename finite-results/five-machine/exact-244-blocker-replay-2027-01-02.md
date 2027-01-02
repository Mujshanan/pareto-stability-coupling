# Exact replay of the 244 verified UNIV_3 blocker records

**Archive SHA-256:** `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`

The standalone standard-library verifier `verify_244_blockers_exact.py` embeds the exact pairwise ratio-interval enumeration and exact active-set vertex solver. It reconstructs the closed normalized pairwise-feasible polytope for each blocker record and checks the corresponding move(s) with rational arithmetic.

## Exact replay totals

| Check | Result |
|---|---:|
| Stored archived-move records | 203 |
| Fresh alternative-blocker records | 41 |
| Fresh alternative moves | 286 |
| Total blocker records | 244 |
| Total moves checked | 489 |
| Moves passing | 489 |
| Exact polytope vertices | 561 |
| Active sets solved | 1,362,854 |
| Failures | 0 |
| Fresh candidate-universe count regenerated | 435,206 |

All 286 fresh moves also passed the archive old-state binding, two-resource preservation, and exact gain-vector reconstruction checks.

## Running

The verifier accepts a range so a long replay can be divided into batches. Example:

```bash
python verify_244_blockers_exact.py \
  --archive certificates_5m.jsonl.gz \
  --pairwise pairwise_feasible_reconstruction.json \
  --stored-ids stored_blocker_record_ids.json \
  --report fresh_pairwise_triple_reconstruction_report.json \
  --start 0 --end 15 --output replay_0_15.json
```

Run contiguous ranges covering `[0,244)`, then sum the per-batch record, vertex, active-set, and move totals. The local replay used 17 contiguous batches; aggregate totals are shown above.

## Scope limit

This is a complete exact active-set replay of the **203 archived stored moves and 286 fresh alternative moves**. It regenerates the declared 435,206-candidate universe count, but it does **not** rerun all candidates to search for further blockers among the 427 target records. Therefore it verifies the 244-record blocker lower bound, not completeness of the search. The 386 records not eliminated by the current tests are not certified stable. Four-machine moves, archive exporter completeness, and global theorem transfer remain open.
