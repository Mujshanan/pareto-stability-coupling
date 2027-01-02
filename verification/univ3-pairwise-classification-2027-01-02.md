# Exact pairwise classification of all 2,636 UNIV_3 records

Archive SHA-256: `92b0cafc3b7793e2e81de3da7b78817c8b1dc50fb6b2c42c128cefd991480b6f`.

The independent verifier reconstructs all ten pairwise ratio sets for each of the 2,636 `UNIV_3` records using exact rational interval arithmetic, then checks multiplicative cycle consistency.

## Exact partition

| Class | Records | Meaning |
|---|---:|---|
| Empty pairwise ratio set | 1,523 | At least one machine pair has no admissible positive weight ratio; every positive ratio is excluded by some pairwise improving move. |
| Cycle-inconsistent | 483 | Every pair ratio set is nonempty, but a directed multiplicative cycle makes positive weights impossible. |
| Pairwise-feasible | 630 | All ten pair ratio sets are nonempty and the exact cycle system is consistent. |
| **Total** | **2,636** | Complete partition of archived `UNIV_3` rows. |

The 483 cycle witnesses are exact:
- 449 cycles have product (2).
- 32 have product (3/2).
- 2 have product (4/3).
- No equality-with-strict-edge cases occurred.

The regenerated 630 pairwise-feasible IDs match the prior exact reconstruction with zero set differences. These 630 are then completely classified by the separate support-size 2–5 replay:
- 252 are blocked for every admissible positive weight by triple-move families (244 single-move blockers, 8 family Farkas certificates).
- 378 each have an admissible positive weight with no improving move on any support size 2–5.

Thus all 2,636 archived `UNIV_3` rows have a finite pairwise/triple status under the declared state and move universe.

## Replay

```bash
python verify_univ3_pairwise_exact.py \
  --archive certificates_5m.jsonl.gz \
  --output univ3_pairwise_exact_replay.json
```

Local exact replay: **PASS**, 26,360 pair constraints rebuilt, 1,523 empty, 483 cycle-inconsistent, 630 pairwise-feasible.

## Scope boundary

This independently classifies the archived `UNIV_3` category; it does not prove that the original exporter assigned every configuration to the correct category or that the entire 53,130-record archive is complete. The original `UNIV_3` classifier source remains unrecovered. The MOTZKIN branch-order audit is documented separately.